#!/usr/bin/env python3
"""Comprobación automática de la calidad del código (skill code-quality-check).

Uso, siempre desde la carpeta del proyecto:

    python3 .claude/skills/code-quality-check/check.py            # código cambiado desde que nace la rama
    python3 .claude/skills/code-quality-check/check.py --base REF # código cambiado respecto a REF
    python3 .claude/skills/code-quality-check/check.py --all      # todo el código de dev/

Lee los umbrales de quality.yml. La primera vez crea un entorno de Python en
.quality/ (fuera de git) e instala allí lizard y PyYAML. Si quality.yml define un
linter, también lo instala la primera vez y lo ejecuta sobre los ficheros cambiados.

Severidad de cada defecto:
  Alta  -> está en código que cambia el incremento (líneas añadidas o modificadas).
  Media -> está en código anterior al incremento.

Sale con código 1 si hay algún defecto alto, 2 si hay un error de uso, y 0 si no.
"""

import argparse
import os
import subprocess
import sys
import venv

ROOT = os.getcwd()
QUALITY_DIR = os.path.join(ROOT, ".quality")
VENV_DIR = os.path.join(QUALITY_DIR, "venv")
VENV_PY = os.path.join(VENV_DIR, "Scripts" if os.name == "nt" else "bin", "python")
LINTER_MARK = os.path.join(QUALITY_DIR, "linter-installed")
CONFIG = os.path.join(ROOT, "quality.yml")


def fail(msg, code=2):
    print(f"code-quality-check: {msg}", file=sys.stderr)
    sys.exit(code)


# ---------------------------------------------------------------- arranque

def bootstrap():
    """Se asegura de correr dentro de .quality/venv con lizard y PyYAML."""
    if os.path.abspath(sys.prefix) == os.path.abspath(VENV_DIR):
        return
    if not os.path.exists(CONFIG):
        fail("no encuentro quality.yml. Ejecútalo desde la carpeta del proyecto.")
    if not os.path.exists(VENV_PY):
        print("Primera ejecución: instalando lizard y PyYAML en .quality/ …", file=sys.stderr)
        os.makedirs(QUALITY_DIR, exist_ok=True)
        venv.create(VENV_DIR, with_pip=True)
        r = subprocess.run([VENV_PY, "-m", "pip", "install", "-q", "lizard", "pyyaml"])
        if r.returncode != 0:
            fail("no he podido instalar lizard y PyYAML. ¿Hay conexión y pip?")
    os.execv(VENV_PY, [VENV_PY] + sys.argv)


# ---------------------------------------------------------------- git

def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True, cwd=ROOT)
    return r.returncode, r.stdout


def has_ref(ref):
    return git("rev-parse", "--verify", "--quiet", ref)[0] == 0


def branch_base():
    """Punto donde nace la rama actual respecto a la principal; HEAD si no se puede saber."""
    _, cur = git("rev-parse", "--abbrev-ref", "HEAD")
    cur = cur.strip()
    for main in ("main", "master"):
        if has_ref(main) and cur != main:
            rc, out = git("merge-base", "HEAD", main)
            if rc == 0 and out.strip():
                return out.strip()
    return "HEAD"


def source_files(code_dir):
    """Ficheros de code_dir que no ignora git (o todos, si no hay git)."""
    rc, out = git("ls-files", "--cached", "--others", "--exclude-standard", "--", code_dir)
    if rc == 0:
        files = [f for f in out.splitlines() if f]
    else:
        files = []
        for base, _, names in os.walk(os.path.join(ROOT, code_dir)):
            files += [os.path.relpath(os.path.join(base, n), ROOT) for n in names]
    return [f for f in files if os.path.isfile(os.path.join(ROOT, f))]


def changed_lines(files, base):
    """{fichero: set de líneas cambiadas} o None si el fichero es nuevo entero."""
    result = {}
    tracked = set()
    if base and has_ref(base):
        _, out = git("ls-tree", "-r", "--name-only", base)
        tracked = set(out.splitlines())
    for f in files:
        if f not in tracked:
            result[f] = None  # nuevo: todo es del incremento
            continue
        _, diff = git("diff", "-U0", base, "--", f)
        lines = set()
        for l in diff.splitlines():
            if l.startswith("@@"):
                new = l.split("+", 1)[1].split(" ", 1)[0]
                start, _, count = new.partition(",")
                start, count = int(start), int(count or 1)
                lines.update(range(start, start + count))
        if lines:
            result[f] = lines
    return result


# ---------------------------------------------------------------- análisis

def in_change(changes, f, start, end):
    if f not in changes:
        return False
    lines = changes[f]
    return lines is None or any(start <= l <= end for l in lines)


def analyze(cfg, all_mode, base):
    import lizard

    t = cfg.get("thresholds", {})
    code_dir = cfg.get("code_dir", "dev")
    files = [f for f in source_files(code_dir) if lizard.get_reader_for(f)]
    if not files:
        return [], [], 0

    changes = {f: None for f in files} if all_mode else changed_lines(files, base)
    targets = sorted(changes)

    exts = lizard.get_extensions(["io", "duplicate"])
    infos = {fi.filename: fi for fi in lizard.analyze_files(files, exts=exts)}
    findings = []

    def add(cwe, f, line, what, value, limit, start, end):
        sev = "Alta" if in_change(changes, f, start, end) else "Media"
        findings.append((sev, cwe, f"{f}:{line}", what, value, limit))

    for f in targets:
        fi = infos.get(f)
        if not fi:
            continue
        for fn in fi.function_list:
            s, e = fn.start_line, fn.end_line
            if "cyclomatic_complexity" in t and fn.cyclomatic_complexity > t["cyclomatic_complexity"]:
                add("CWE-1121", f, s, f"Complejidad ciclomática de `{fn.name}`",
                    fn.cyclomatic_complexity, t["cyclomatic_complexity"], s, e)
            if "parameters" in t and fn.parameter_count > t["parameters"]:
                add("CWE-1064", f, s, f"Parámetros de `{fn.name}`",
                    fn.parameter_count, t["parameters"], s, e)
            fan_out = getattr(fn, "fan_out", 0) or 0
            if "fan_out" in t and fan_out > t["fan_out"]:
                add("CWE-1048", f, s, f"Llamadas salientes de `{fn.name}`",
                    fan_out, t["fan_out"], s, e)
        if "file_lines" in t and fi.nloc > t["file_lines"]:
            # Alta solo si el incremento lo ha llevado por encima del umbral.
            old_nloc = 0
            if changes.get(f) is not None and base and has_ref(base):
                _, old = git("show", f"{base}:{f}")
                old_nloc = lizard.analyze_file.analyze_source_code(f, old).nloc
            sev = "Alta" if old_nloc <= t["file_lines"] else "Media"
            findings.append((sev, "CWE-1080", f"{f}:1", "Líneas de código del fichero",
                             fi.nloc, t["file_lines"]))

    # Duplicación: se busca en todo dev/, y se informa de los bloques que tocan ficheros revisados.
    dup_ext = next(x for x in exts if x.__class__.__module__.endswith("lizardduplicate"))
    min_tokens = t.get("duplicate_min_tokens", 70)
    dup_lines = {}
    for block in dup_ext.get_duplicates(min_tokens):
        parts = [(s.file_name, s.start_line, s.end_line) for s in block]
        where = ", ".join(f"{p[0]}:{p[1]}-{p[2]}" for p in parts)
        touched = [p for p in parts if p[0] in changes]
        if not touched:
            continue
        sev = "Alta" if any(in_change(changes, *p) for p in touched) else "Media"
        findings.append((sev, "CWE-1041", f"{touched[0][0]}:{touched[0][1]}",
                         f"Bloque duplicado en {where}", f"{len(parts)} copias", f"{min_tokens} tokens"))
        for name, s, e in touched:
            dup_lines.setdefault(name, set()).update(range(s, e + 1))

    total = sum(infos[f].nloc for f in targets if f in infos)
    dup_total = sum(len(v) for v in dup_lines.values())
    rate = 100.0 * dup_total / total if total else 0.0
    if "duplication_percent" in t and rate > t["duplication_percent"]:
        findings.append(("Alta", "CWE-1041", "(conjunto)", "Porcentaje de código duplicado en lo revisado",
                         f"{rate:.1f} %", f"{t['duplication_percent']} %"))
    return findings, targets, rate


# ---------------------------------------------------------------- linter

def run_linter(cfg, targets):
    lint = cfg.get("linter") or {}
    command, install = (lint.get("command") or "").strip(), (lint.get("install") or "").strip()
    if not command:
        return "No hay linter configurado en quality.yml (lo fija el Arquitecto)."
    if install and not os.path.exists(LINTER_MARK):
        print("Primera ejecución del linter: instalándolo …", file=sys.stderr)
        if subprocess.run(install, shell=True, cwd=ROOT).returncode != 0:
            return f"No he podido instalar el linter con: `{install}`"
        open(LINTER_MARK, "w").close()
    if not targets:
        return "Linter: no hay ficheros que revisar."
    files = " ".join(f"'{f}'" for f in targets)
    cmd = command.replace("{files}", files) if "{files}" in command else f"{command} {files}"
    r = subprocess.run(cmd, shell=True, cwd=ROOT, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    status = "sin avisos" if r.returncode == 0 else "con avisos"
    return f"Linter (`{command}`): {status}.\n\n```\n{out}\n```" if out else f"Linter (`{command}`): {status}."


# ---------------------------------------------------------------- salida

NOT_AUTOMATED = [
    ("CWE-1074", "inheritance_depth", "Niveles de herencia"),
    ("CWE-1086", "child_classes", "Clases hijas por clase"),
    ("CWE-1084", "data_access_operations", "Accesos a ficheros o SQL por función"),
    ("CWE-1085", "commented_code_percent", "Código comentado (%)"),
    ("CWE-561", "dead_code_percent", "Código muerto (%)"),
]


def main():
    bootstrap()
    import yaml

    p = argparse.ArgumentParser(description="Comprobación automática de calidad del código.")
    p.add_argument("--base", default=None, help="referencia de git con la que comparar (por defecto, el punto donde nace la rama)")
    p.add_argument("--all", action="store_true", help="revisar todo el código, no solo el cambiado")
    a = p.parse_args()

    with open(CONFIG, encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh) or {}

    findings, targets, rate = analyze(cfg, a.all, a.base or branch_base())
    findings.sort(key=lambda x: (x[0] != "Alta", x[1], x[2]))
    high = sum(1 for x in findings if x[0] == "Alta")

    print("# Comprobación automática de calidad\n")
    print(f"Ficheros revisados: {len(targets)} · Defectos altos: {high} · "
          f"Medios: {len(findings) - high} · Duplicación en lo revisado: {rate:.1f} %\n")
    if findings:
        print("| Severidad | CWE | Dónde | Qué | Valor | Umbral |")
        print("|---|---|---|---|---|---|")
        for sev, cwe, where, what, value, limit in findings:
            print(f"| {sev} | {cwe} | {where} | {what} | {value} | {limit} |")
    else:
        print("Sin defectos en lo que se mide automáticamente.")
    print("\n" + run_linter(cfg, targets))
    t = cfg.get("thresholds", {})
    pending = [f"{cwe} {name} (umbral {t[key]})" for cwe, key, name in NOT_AUTOMATED if key in t]
    if pending:
        print("\nNo medido por este script (lo cubre el linter o lo revisa el Revisor de código): "
              + "; ".join(pending) + ".")
    sys.exit(1 if high else 0)


if __name__ == "__main__":
    main()
