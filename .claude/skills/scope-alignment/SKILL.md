---
name: scope-alignment
description: Revisión de alineamiento funcional. El PM comprueba que lo construido hace lo que se pidió y está alineado con lo especificado. Úsalo cuando el Director te lo pida por teléfono, cada n incrementos o al final del desarrollo.
---

# Revisión de alineamiento funcional

Comprueba que funcionalmente se hace lo que se pide. No revisas un incremento: revisas lo construido hasta ahora contra `specs/scope.md` y lo especificado en los incrementos.

## Cuándo

El Director te llama por teléfono cada n incrementos (`alignment_every` en `sdd.yml`) y al final del desarrollo. Bloquea: el incremento siguiente espera a que termines.

## Qué lees

1. `specs/scope.md` y `specs/roadmap.md`.
2. Las revisiones de alineamiento anteriores en `specs/alignment/*-pm.md`, para no repetir diferencias ya decididas.
3. De cada incremento cerrado desde la última revisión: `increment.md` (lo pedido) y `result.md` (lo que pasó de verdad: desviaciones y resultado de las pruebas).
4. `specs/user_guide.md`, que describe el producto tal como se usa.

## Qué comparas

| Aspecto | Pregunta |
|---|---|
| Alcance | ¿Lo construido cubre lo que dice `scope.md` para estos incrementos, y nada fuera de él? |
| Requisitos | ¿Cada requisito de `increment.md` quedó cumplido según `result.md`? |
| Desviaciones | ¿Las desviaciones aceptadas cambiaron lo que se pidió sin que se reflejara en `scope.md`? |
| Roadmap | ¿Lo cerrado en `roadmap.md` coincide con lo construido? |

## Qué escribes

`specs/alignment/NN-pm.md`, donde NN es el último incremento cerrado. Solo escribes ese fichero.

```
# Alineamiento funcional tras el incremento NN · AAAA-MM-DD

Revisado: incrementos AA a NN.

## Resultado
Alineado | Con diferencias

## Diferencias
| Id | Qué se pidió (documento) | Qué se construyó (prueba) |
|---|---|---|
| AF-01 | ... | ... |
```

- Cada diferencia lleva de dónde sale lo pedido y qué muestra lo construido. Si no puedes mostrarlo, no la anotes.
- No propongas qué hacer con cada diferencia: eso se decide con el Humano.

## Cómo terminas

1. Si hay diferencias, díselas al Humano en pirámide, con el skill de reporte.
2. Contesta al Director por teléfono con una línea: "Alineamiento funcional NN: alineado" o "Alineamiento funcional NN: N diferencias, comunicadas al Humano".
