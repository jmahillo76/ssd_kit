---
name: code-quality-check
description: Comprueba de forma automática la calidad del código cambiado contra los umbrales de quality.yml (lista de mantenibilidad de ISO/IEC 5055, CWE-1307). Úsalo antes de entregar código (Implementador) y al revisar la calidad del código (Revisor de código).
---

# Comprobación automática de calidad

Un script mide lo que una herramienta puede medir, para no gastar tokens leyendo código en busca de ello. Lo que el script no mide lo revisa el Revisor de código.

## Cómo se ejecuta

Siempre desde la carpeta del proyecto:

```
python3 .claude/skills/code-quality-check/check.py
```

- Revisa el código de `dev/` cambiado desde el punto donde nace la rama del incremento: todo lo cambiado desde ahí es del incremento. Ejecútalo desde la copia de trabajo de la rama (`.claude/worktrees/inc-NN/`).
- `--base <ref>` compara con otra referencia de git.
- `--all` revisa todo el código, no solo el cambiado.

**La primera vez** crea un entorno de Python en `.quality/`, fuera de git, e instala `lizard` y PyYAML. Si `quality.yml` define un linter, también lo instala la primera vez. Solo necesita Python en la máquina. Si la instalación falla, para y avísalo: no sigas sin la comprobación.

## Qué mide

| CWE | Qué | Umbral en `quality.yml` |
|---|---|---|
| CWE-1121 | Complejidad ciclomática por función | `cyclomatic_complexity` |
| CWE-1064 | Parámetros por función | `parameters` |
| CWE-1048 | Llamadas salientes por función | `fan_out` |
| CWE-1080 | Líneas de código por fichero | `file_lines` |
| CWE-1041 | Bloques duplicados y porcentaje de duplicación | `duplicate_min_tokens`, `duplication_percent` |

Además ejecuta el linter del proyecto, si está configurado, sobre los ficheros cambiados.

El resto de umbrales de `quality.yml` no los mide el script; la salida los lista al final.

## Cómo leer la salida

Una tabla con un defecto por fila: severidad, CWE, fichero y línea, qué es, valor medido y umbral.

- **Alta:** el defecto está en líneas que cambia el incremento. Bloquea. La salida del script ya es la prueba: no hace falta más.
- **Media:** el defecto está en código anterior al incremento. No bloquea; va a la deuda.
- El script sale con código 1 si hay algún defecto alto.

## Qué no hacer

- No cambies `quality.yml` para que pase la comprobación. Los umbrales los cambia el Arquitecto, con aprobación del Humano.
- No marques código para que el script lo ignore.
- Si un defecto alto te parece un falso positivo, no lo descartes por tu cuenta: anótalo en `result.md` con el motivo y avisa al Director.
