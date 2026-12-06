---
name: design-alignment
description: Revisión de alineamiento técnico. El Arquitecto comprueba que el código construido está alineado con architecture.md. Úsalo cuando el Director te lo pida por teléfono, cada n incrementos o al final del desarrollo.
---

# Revisión de alineamiento técnico

Comprueba que el código no se ha separado del diseño. No revisas un incremento: revisas lo construido hasta ahora contra `specs/architecture.md`.

## Cuándo

El Director te llama por teléfono cada n incrementos (`alignment_every` en `sdd.yml`) y al final del desarrollo. Bloquea: el incremento siguiente espera a que termines.

## Qué lees

1. `specs/architecture.md`.
2. Las revisiones de alineamiento anteriores en `specs/alignment/*-architect.md`, para no repetir diferencias ya decididas.
3. El código de `dev/`. Empieza por lo que cambió desde la última revisión de alineamiento: los `result.md` de esos incrementos dicen qué se cambió y dónde.

Solo lees el código: no lo ejecutas ni lo modificas.

## Qué comparas

| Aspecto | Pregunta |
|---|---|
| Componentes | ¿Existen los que describe `architecture.md`, y no hay otros que no describe? |
| Dependencias | ¿Cada componente depende solo de lo que dice el diseño? |
| Flujos y datos | ¿Los flujos y el modelo de datos son los descritos? |
| Tecnología | ¿Se usa la tecnología fijada, y no otra? |
| Decisiones | ¿Se respetan las decisiones de arquitectura de `specs/decisions.md`? |

## Qué escribes

`specs/alignment/NN-architect.md`, donde NN es el último incremento cerrado. Solo escribes ese fichero.

```
# Alineamiento técnico tras el incremento NN · AAAA-MM-DD

Revisado: incrementos AA a NN.

## Resultado
Alineado | Con diferencias

## Diferencias
| Id | Qué dice architecture.md | Qué hace el código | Dónde (fichero:línea) |
|---|---|---|---|
| AT-01 | ... | ... | ... |
```

- Cada diferencia lleva dónde está. Si no puedes señalarla en el código, no es una diferencia: no la anotes.
- No propongas qué hacer con cada diferencia: eso se decide con el Humano.

## Cómo terminas

1. Si hay diferencias, díselas al Humano en pirámide, con el skill de reporte.
2. Contesta al Director por teléfono con una línea: "Alineamiento técnico NN: alineado" o "Alineamiento técnico NN: N diferencias, comunicadas al Humano".
