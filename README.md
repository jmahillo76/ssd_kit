# Metodología SDD multi-agente

**Si no conoces la metodología, empieza por `TUTORIAL.html`:** ábrelo con doble clic en el navegador. Es un tutorial interactivo de unos 20 minutos.

Resumen práctico para empezar. El detalle completo está en el documento de metodología incluido en el kit; este README no lo sustituye.

## Qué es

Una forma de desarrollar software con Claude Code repartiendo el trabajo entre 17 roles, cada uno con una función y unos permisos acotados. Primero se escribe qué se va a hacer y cómo; después se implementa por incrementos, y cada incremento pasa por pruebas y por un panel de revisores antes de darse por bueno. Quien hace algo no es quien lo revisa, todo lo que pasa entre roles pasa por un Director, y tú decides en unos pocos puntos de mucho impacto. Cubre también lo que viene después del primer despliegue: operación y mejora.

## Qué hay en el kit

El kit es fijo: es igual en todos los proyectos. No hay que adaptarlo.

| Pieza | Para qué |
|---|---|
| `CLAUDE.md` | Las reglas comunes a todos los roles. Claude Code lo carga solo |
| `.claude/agents/` | Las instrucciones de cada rol, un fichero por rol |
| `.claude/skills/` | Ocho skills: `pyramid-report`, cómo te reportan los roles; `rotate`, cómo se rota una sesión; `update`, cómo el Director rota todas las sesiones al cambiar de versión de la metodología; `mail`, cómo una sesión lee su correo; `architecture-summary`, cómo genera el Documentador el resumen visual; `code-quality-check`, la comprobación automática de la calidad del código; y `design-alignment` y `scope-alignment`, las revisiones de alineamiento del Arquitecto y del PM |
| `quality.yml` | Umbrales de calidad del código y linter del proyecto. El linter lo fija el Arquitecto; los umbrales solo cambian con tu aprobación |
| `sdd.yml` | Tamaño del panel por defecto (`completo` o `rapido`), cada cuántos incrementos hay revisión de alineamiento (`alignment_every`, inicialmente 4) y qué va por teléfono y qué por correo (`channels`) |
| `README.md` | Este fichero |
| `METHODOLOGY.md` | El documento completo de la metodología |
| `TUTORIAL.html` | Tutorial interactivo para quien no conoce la metodología. Se abre en el navegador, sin instalar nada |
| `templates/` | Plantillas de `increment.md`, `validate.md` y `result.md`, que usan el Analista, el QA y el Director |
| `sdd` | Script que abre las sesiones: `./sdd <rol>`. Abre siempre desde `proyecto/` y, si el rol viene de una rotación, le pide leer el último `rotN.md`. `./sdd check` abre el Director para que compruebe que el kit está completo. `./sdd upgrade <zip>` actualiza el kit de un proyecto que ya está en marcha |
| `.gitignore` | Excluye `production/` del repositorio git |
| `dev/`, `production/`, `specs/` | Las tres carpetas del proyecto, vacías |

Lo específico de cada proyecto no viene en el kit: lo escribes con el PM y el Arquitecto al empezar.

## Cómo arrancar un proyecto

1. **Descomprime el kit** en la carpeta del proyecto, desde la terminal, cambiando la ruta y la versión del zip:

   ```
   unzip ~/Downloads/sdd-kit-vX.YY.zip -d ~/ruta/a/tu/proyecto
   cd ~/ruta/a/tu/proyecto
   ```

   Trae ya las carpetas `dev/`, `production/` y `specs/`. **No copies el kit con Finder:** no muestra ni copia `.claude/` ni `.gitignore`, que empiezan por punto. Si faltan, `./sdd` se para al arrancar y te dice cómo arreglarlo.
2. **Inicia el repositorio git** en `proyecto/`. El `.gitignore` del kit deja fuera `production/`.
   Si quieres comprobar que el kit está completo, ejecuta `./sdd check`: abre el Director y te reporta lo que falte.
3. **Abre la sesión del PM** y conversa con él hasta tener `specs/scope.md`: qué se va a hacer.

   ```
   ./sdd pm
   ```

4. **Abre la sesión del Arquitecto** y escribe con él `specs/architecture.md`: cómo se va a hacer.

   ```
   ./sdd architect
   ```

5. **Vuelve al PM** para escribir `specs/roadmap.md`: el plan de trabajo, en incrementos.
6. **Abre la sesión del Director.** A partir de aquí coordina él.

   ```
   ./sdd director
   ```

## Los roles

**Sesiones que abres tú.** Son los roles que conversan contigo.

| Rol | Comando | Cuándo |
|---|---|---|
| PM | `./sdd pm` | Al empezar. La mantienes abierta |
| Arquitecto | `./sdd architect` | Al empezar. La mantienes abierta |
| Director | `./sdd director` | Siempre hay uno. La mantienes abierta |
| Operador | `./sdd operator` | Cuando hay algo en producción. Es independiente de los incrementos. Trabaja en `production/` |
| Analista | `./sdd analyst` | Una por incremento, al empezarlo |
| Investigador | `./sdd researcher` | Cuando haga falta investigar algo |

**Roles que lanza el Director por su cuenta.** No los abras tú: trabajan solos y devuelven su resultado al Director.

| Rol | Qué hace |
|---|---|
| Implementador | Escribe el código y corrige los hallazgos |
| QA | Escribe cómo se valida, y después implementa y ejecuta las pruebas |
| Revisor de spec | Comprueba que se cumple lo pedido y marca lo que sobra |
| Revisor de bugs | Busca errores |
| Revisor de código | Siempre. Revisa la calidad del código con una comprobación automática y la lista de mantenibilidad de ISO/IEC 5055 |
| Revisor de rendimiento | Solo si hay un requisito de rendimiento y algo que medir |
| Revisor de seguridad | Revisa la seguridad |
| Documentador | Mantiene el resumen de la arquitectura y la guía de usuario |
| Revisor de investigación | Revisa una investigación y da su veredicto |
| Soporte | Lleva el registro de bugs de producción |
| Release manager | Commits, push, etiquetas y despliegue |

## Cómo va un incremento

1. El Director abre el incremento.
2. Tú creas un Analista y escribes con él `increment.md` (qué hace el incremento) y `design.md` (cómo se implementa).
3. El PM revisa el primero y el Arquitecto el segundo. Solo te preguntan si proponen cambios.
4. El QA escribe `validate.md`: cómo se valida. Lo revisa el PM.
5. El Implementador implementa.
6. El QA implementa y ejecuta las pruebas.
7. El panel revisa, un revisor detrás de otro: spec, código, bugs, rendimiento y seguridad.
8. El Documentador actualiza sus documentos y el Release manager hace el commit de la implementación. El de las specs lo hizo antes de implementar.
9. El Release manager te propone el despliegue.

Todo lo que pasa en el incremento queda escrito en su `result.md`.

### Tamaño del panel

- **Completo:** los revisores que elija el Director.
- **Rápido:** solo QA, Revisor de código y Revisor de bugs.

El tamaño por defecto está en `sdd.yml`. Para un incremento concreto, lo anotas con el PM en su entrada de `roadmap.md`, o se lo dices al Director al abrirlo, y eso manda sobre lo demás.

### Revisiones de alineamiento

Cada 4 incrementos (`alignment_every` en `sdd.yml`) y al final del desarrollo, el Director pide al Arquitecto que compruebe que el código sigue su diseño y al PM que compruebe que lo construido es lo que se pidió. El siguiente incremento espera. Si hay diferencias, te las cuentan y decides tú. El resultado queda en `specs/alignment/`.

### Abortar un incremento

Si un incremento en vuelo no tiene sentido, pídele al Director que lo aborte. Te confirmará qué se va a perder antes de hacer nada: se descartan el código y las specs del incremento, el PM lo marca como abortado en `roadmap.md` y el Arquitecto ajusta `architecture.md`. Se conserva su `result.md`. Un incremento cerrado o desplegado no se aborta.

## Cuándo se te pide algo

| Momento | Qué haces tú |
|---|---|
| `scope.md`, `architecture.md`, `roadmap.md` | Los escribes con el PM y el Arquitecto |
| `increment.md` y `design.md` | Los escribes con el Analista |
| Revisiones del PM y del Arquitecto | Solo te preguntan si proponen cambios o rechazan |
| Investigación | Das permiso para empezar y decides sobre el veredicto |
| Un cambio de alcance o de arquitectura | Lo apruebas |
| El panel encuentra algo grave y necesita más pasadas de las previstas | Ves lo encontrado y autorizas cada pasada adicional. Puedes autorizar por adelantado, para un incremento, que se repita hasta subsanar todo |
| Una corrección quiere añadir componentes nuevos | Decides tú |
| Commit y push | No apruebas; recibes un aviso breve |
| Trabajar en una rama por incremento | Lo apruebas |
| Priorizar los bugs de producción | Ayudas al Director |
| Diferencias en una revisión de alineamiento | Decides qué hacer |
| Abortar un incremento en vuelo | Lo pides al Director y confirmas qué se pierde |
| **Desplegar y revertir** | **Lo apruebas siempre, sin excepción** |

## Las carpetas: `dev/`, `production/` y `specs/`

Todo está en la misma máquina, dentro de `proyecto/`:

| Carpeta | Qué es | Quién trabaja en ella |
|---|---|---|
| `dev/` | Donde se escribe el desarrollo | Director y los roles que lanza, PM, Arquitecto, Analista |
| `production/` | Donde se despliega. Queda fuera del repositorio git | Operador; el Release manager solo para desplegar |
| `specs/` | Las specs. Son una sola, sin copias | Cada rol escribe ahí sus documentos |

- **Desplegar** es llevar una versión etiquetada a `production/`.
- **Revertir** es volver a la etiqueta anterior en `production/`.
- El repositorio git abarca `proyecto/` excluyendo `production/`.

Se despliega tras cada incremento: un incremento, una versión.

## Teléfono y correo: que no te interrumpan

El Director se comunica con tus sesiones de dos maneras:

- **Teléfono:** un mensaje que entra en la conversación que tengas abierta. Lo usa cuando un incremento está parado esperando a esa sesión, ante un problema urgente de soporte o de producción, y antes de cerrar un incremento: llama a las sesiones que han participado en él para que lean su correo y le confirmen que están ok.
- **Correo:** lo deja escrito en `specs/inbox/<rol>.md` y no interrumpe. La sesión solo lo lee cuando tú se lo pides con `/mail`; lo atiende, contesta al Director y lo borra.

Cuando termines lo que estés hablando con una sesión, escribe `/mail` para que atienda lo pendiente.

Para que las sesiones puedan hablar entre ellas tienen que tener activo el control remoto (Remote Control) de Claude Code.

**Qué va por teléfono y qué por correo lo decides tú.** Está en la lista `channels` de `sdd.yml`, por motivo. Para cambiarlo, díselo al Director ("las desviaciones, por correo"): lo guarda en `sdd.yml` y vale desde ese momento. Cada 4 incrementos, con la revisión de alineamiento, el Director te da un recuento de llamadas y correos por sesión y motivo, para que decidas con datos. Para llevar tus reglas a otro proyecto, copia ese bloque a su `sdd.yml`.

## Cómo rotar una sesión

Cuando una sesión lleva mucho tiempo abierta y rinde peor, se sustituye por otra con el mismo rol.

1. En la sesión que vas a cerrar, escribe:

   ```
   /rotate
   ```

2. El rol cierra lo que tenga a medias y deja en `specs/rotation/<role>/rotN.md` unas notas y un prompt para la sesión siguiente.
3. Abre una sesión nueva con el mismo rol, por ejemplo `./sdd director`. El script encuentra el último `rotN.md` y arranca la sesión pidiéndole que lo lea y siga su prompt; no hay que copiar nada a mano.

Se rota en un punto limpio, y siempre es mejor hacerlo después de un incremento.

## Cómo actualizar a una versión nueva de la metodología

Las sesiones abiertas siguen con las instrucciones con las que arrancaron, así que hay que rotarlas. Hazlo justo después de cerrar un incremento.

1. **Actualiza el kit** desde el zip de la versión nueva. En la terminal, cambiando la ruta del proyecto y la versión del zip:

   ```
   cd ~/ruta/a/tu/proyecto
   unzip -o ~/Downloads/sdd-kit-vX.YY.zip sdd -d .
   ./sdd upgrade ~/Downloads/sdd-kit-vX.YY.zip
   ```

   - La primera línea te coloca en la carpeta del proyecto, la que tiene `CLAUDE.md`.
   - La segunda saca del zip solo el script `sdd` y sustituye el que tienes. `sdd` es el nombre del fichero, no una carpeta de destino.
   - La tercera actualiza el kit.

   `./sdd` sin nada más te recuerda estas tres líneas.

   Sustituye las piezas del kit (`CLAUDE.md`, `README.md`, `METHODOLOGY.md`, `TUTORIAL.html`, `sdd`, `templates/`, los agentes y los skills). No toca `quality.yml`, `sdd.yml`, `.gitignore`, `specs/`, `dev/` ni `production/`. Te avisa si a tu `quality.yml` o a tu `sdd.yml` les falta alguna clave nueva, y de los agentes o skills que ya no están en el kit; no los borra.

   **No descomprimas el zip encima del proyecto ni arrastres sus carpetas con Finder:** pisarías tu configuración y, con Finder, podrías perder `specs/` y `dev/`.

2. **En la sesión del Director, escribe `/update`.** Comprueba que no hay nada a medias, pide a cada sesión abierta que rote y rota él el último.
3. **Vuelve a abrir las sesiones** que te indique, con `./sdd <rol>`. Cada una arranca con la versión nueva y con las notas de su rotación.

Los subagentes no hace falta rotarlos: cogen la versión nueva la próxima vez que el Director los lanza.

## En producción

- El **Operador** vigila el sistema y resuelve lo que no requiere cambiar código. Anota lo que hace en `specs/operation/backlog.md`.
- Lo que requiere cambiar código pasa al Director, que lo lleva al flujo normal de un incremento. No hay vía rápida.
- **Soporte** lleva el registro de los bugs de producción en `specs/operation/bugs.md`.
- Las mejoras entran por el PM, que es quien las añade al roadmap.

## Dónde está cada cosa

Toda la documentación del proyecto vive en `specs/`. La estructura completa y qué es cada documento están en `CLAUDE.md`.
