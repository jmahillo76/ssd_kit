---
name: mail
description: Lee y atiende el correo que el Director ha dejado para esta sesión en specs/inbox/<role>.md. Úsalo solo cuando el Humano escribe /mail o te pide explícitamente que leas el correo.
---

# Leer el correo

El correo es la forma que tiene el Director de pedirte algo sin interrumpir tu conversación con el Humano. Solo lo lees cuando el Humano te lo pide, con `/mail` o diciéndotelo explícitamente. Nunca por tu cuenta.

## Dónde está

`specs/inbox/<role>.md`, donde `<role>` es tu rol (`pm`, `architect`, `analyst` o `researcher`). Si eres un Operador, es el nombre de tu sesión: `specs/inbox/operator-<componente>.md`. Solo contiene correo sin leer. Si el fichero no existe o está vacío, díselo al Humano en una línea y termina.

## Procedimiento

1. **Lee el fichero entero** y dile al Humano, en una línea por entrada, qué te piden.
2. **Atiende las entradas una a una,** en el orden en que llegaron. Si alguna necesita al Humano, pregúntale antes de seguir.
3. **Contesta al Director por teléfono** (mensaje entre sesiones) por cada entrada, con su etiqueta y una línea de respuesta. Siempre contestas, también cuando no puedes hacer lo que se pide: en ese caso la respuesta es el motivo. El detalle va en el documento que corresponda, no en el mensaje.
4. **Borra del fichero cada entrada leída y contestada.** El correo leído no se guarda: lo que se pidió y se respondió ya queda en el `result.md` del incremento, donde el Director anota cada paso de coordinación.

## Formato de una entrada

Así las escribe el Director:

```
## [03 · revisión design.md] 2026-12-04

Qué se pide, en una o dos frases.
Dónde responder: specs/increments/03-nombre/result.md, apartado Arquitecto.
```

La etiqueta entre corchetes lleva el incremento y el paso. Úsala tal cual en tu respuesta por teléfono.
