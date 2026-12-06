---
name: rotate
description: Procedimiento para rotar una sesión. El rol saliente cierra lo que tiene a medias y deja las notas y el prompt para la sesión siguiente en specs/rotation/. Úsalo cuando el Humano te diga que vas a ser rotado.
---

# Rotación de una sesión

Rotar es cerrar tu sesión y que otra nueva, con tu mismo rol, continúe el trabajo. La sesión nueva empieza sin saber nada de lo que has hablado: solo tendrá los documentos y lo que tú le dejes escrito. Este procedimiento es el mismo para cualquier rol.

## Cuándo se rota

- En un punto limpio.
- Siempre es mejor después de un incremento.
- Si el Humano te pide rotar y estás a mitad de algo que no puedes cerrar, díselo antes de seguir.
- Si el Director te llama por teléfono con `[update]`, rota igual que si te lo pidiera el Humano, y al terminar contéstale por teléfono con la ruta de tu `rotN.md`. Si no puedes cerrar algo, díselo a él en la respuesta.

## Procedimiento

1. **Cierra todo lo que tengas a medias.** Qué significa para tu rol está más abajo.
2. **Averigua tu número de rotación.** Mira tu carpeta, `specs/rotation/<role>/`. N es el número siguiente al último `rotN.md` que haya; si no hay ninguno, es el 1. El nombre va sin ceros: `rot1.md`, `rot2.md`. Cada rol lleva su propia numeración.
3. **Escribe `specs/rotation/<role>/rotN.md`** con las dos partes: las notas para el siguiente y el prompt de arranque. Usa la plantilla de más abajo.
4. **No toques los ficheros anteriores.** Cada rotación crea un fichero nuevo; los anteriores se conservan.
5. **Avisa al Humano** de que has terminado y de dónde está el fichero.

## Qué significa cerrar lo que tienes a medias

| Rol | Antes de rotar |
|---|---|
| `director` | No dejes ninguna revisión pedida sin recoger, ni ningún subagente lanzado sin recoger su resultado. Deja `result.md` al día con el último paso de coordinación. Pasa a Soporte los avisos de operación pendientes. Añade las entradas pendientes de `decisions.md`, `debt.md` y `findings.md`. Comprueba que el estado del incremento en `roadmap.md` es el correcto |
| `pm` | Escribe en `scope.md` y `roadmap.md` todo lo que esté acordado y aún no escrito. Responde las revisiones que el Director te haya pedido. Entrega al Director las entradas de decisión pendientes |
| `architect` | Deja `architecture.md` actualizado con la última iteración con el Analista. Responde las revisiones que el Director te haya pedido. Entrega al Director las entradas de decisión pendientes |
| `operator` | Termina las acciones de producción en curso, o déjalas en un estado estable y anotadas como pendientes en `backlog.md`. Avisa al Director de los tickets de nivel 2 sin avisar, o déjalos pendientes en `backlog.md`. Avisa de los cambios de configuración que falten por llevar al repositorio |
| `analyst` | Guarda `increment.md` y `design.md` en su estado actual. Deja anotadas las dudas que sigan abiertas con el Humano |
| `researcher` | Guarda en `research.md` lo hallado hasta ahora, y los artefactos en la carpeta de la investigación |

Lo que no se pueda cerrar no se deja a medias en silencio: se escribe en las notas como pendiente, con todo lo que la sesión siguiente necesita para retomarlo.

## Plantilla de `rotN.md`

```
# Rotación N de <role>

Fecha: <AAAA-MM-DD>

## Notas para el siguiente

### En qué punto queda el trabajo
<Estado en una o dos frases. Qué incremento está en curso y en qué paso.>

### Qué queda abierto
<Cada cosa pendiente: qué es, de quién se espera respuesta y qué hay que hacer cuando llegue.
Si no queda nada abierto, se indica "Nada".>

### Lo que no está escrito en ningún documento
<Lo acordado con el Humano o entendido en la conversación que la sesión siguiente necesita saber
y que no figura en los documentos del proyecto.>

### Avisos
<Riesgos, cosas a vigilar, o algo que estuvo a punto de salir mal.>

## Prompt para la sesión siguiente

<Texto listo para pegar al arrancar la sesión nueva. Debe decirle qué leer primero,
en qué punto retomar y cuál es el siguiente paso concreto.>
```

## La sesión nueva

Al arrancar, la sesión nueva lee primero el `rotN.md` de número más alto de su carpeta. Esa instrucción está en el fichero de cada agente, no en este skill.
