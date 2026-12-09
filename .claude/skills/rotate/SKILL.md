---
name: rotate
description: Rota una sesión. El rol cierra lo que tiene a medias, deja las notas y el prompt en specs/rotation/ y recuerda al Humano los pasos siguientes: limpiar o compactar la sesión y hacerle leer el fichero.
---

# Rotación de una sesión

Rotar es soltar el contexto acumulado y continuar el trabajo solo con los documentos y con lo que dejes escrito. Al terminar, el Humano limpia la sesión con `/clear` o la compacta con `/compact`, y te pide leer el fichero. En los dos casos, escribe tu `rotN.md` como si quien lo va a leer no supiera nada de lo que has hablado. Este procedimiento es el mismo para cualquier rol.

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
5. **Recuerda al Humano los pasos siguientes** (ver "Después de escribir `rotN.md`"). Si eres un Operador, tu carpeta lleva el nombre de tu sesión: `specs/rotation/operator-<componente>/`.

## Después de escribir `rotN.md`

Tú no puedes limpiar ni compactar la sesión: lo hace el Humano. Así que termina **recordándole los pasos siguientes**, siempre con este texto y con tu ruta real:

> He terminado de rotar. Mis notas están en `specs/rotation/<role>/rotN.md`. Ahora escribe en esta sesión una de estas dos órdenes:
>
> - `/clear` — limpia la sesión entera. Continúo solo con el fichero. Es lo normal.
> - `/compact` — la compacta. Conservo además un resumen de lo hablado.
>
> Y después, esta línea:
>
> `Lee specs/rotation/<role>/rotN.md y sigue su prompt`
>
> Si prefieres una sesión nueva, cierra esta y abre otra con `./sdd <rol>`: lee el fichero sola.

- Cuando te llegue esa línea, lee el fichero y sigue su prompt. No te fíes de lo que recuerdes de antes: manda lo que dice el fichero.
- **Si te ha llamado el Director con `[update]`,** no vale ni limpiar ni compactar, porque la sesión seguiría con las instrucciones antiguas: dile al Humano solo la última opción, cerrar esta sesión y abrir otra con `./sdd <rol>`.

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

Si se abre una sesión nueva, al arrancar lee primero el `rotN.md` de número más alto de su carpeta. Esa instrucción está en el fichero de cada agente, no en este skill.
