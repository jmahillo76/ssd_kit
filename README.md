# Metodología SDD multi-agente

Resumen práctico para empezar. El detalle completo está en el documento de metodología incluido en el kit; este README no lo sustituye.

## Qué es

Una forma de desarrollar software con Claude Code repartiendo el trabajo entre 16 roles, cada uno con una función y unos permisos acotados. Primero se escribe qué se va a hacer y cómo; después se implementa por incrementos, y cada incremento pasa por pruebas y por un panel de revisores antes de darse por bueno. Quien hace algo no es quien lo revisa, todo lo que pasa entre roles pasa por un Director, y tú decides en unos pocos puntos de mucho impacto. Cubre también lo que viene después del primer despliegue: operación y mejora.

## Qué hay en el kit

El kit es fijo: es igual en todos los proyectos. No hay que adaptarlo.

| Pieza | Para qué |
|---|---|
| `CLAUDE.md` | Las reglas comunes a todos los roles. Claude Code lo carga solo |
| `.claude/agents/` | Las instrucciones de cada rol, un fichero por rol |
| `.claude/skills/` | Tres skills: `pyramid-report`, cómo te reportan los roles; `rotate`, cómo se rota una sesión; y `architecture-summary`, cómo genera el Documentador el resumen visual |
| `README.md` | Este fichero |
| `METHODOLOGY.md` | El documento completo de la metodología |
| `templates/` | Plantillas de `increment.md`, `validate.md` y `result.md`, que usan el Analista, el QA y el Director |
| `sdd` | Script que abre las sesiones: `./sdd <rol>`. Abre siempre desde `proyecto/` y, si el rol viene de una rotación, le pide leer el último `rotN.md`. `./sdd check` abre el Director para que compruebe que el kit está completo |
| `.gitignore` | Excluye `production/` del repositorio git |
| `dev/`, `production/`, `specs/` | Las tres carpetas del proyecto, vacías |

Lo específico de cada proyecto no viene en el kit: lo escribes con el PM y el Arquitecto al empezar.

## Cómo arrancar un proyecto

1. **Descomprime el kit** en `proyecto/`. Trae ya las carpetas `dev/`, `production/` y `specs/`. Ver más abajo.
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
7. El panel revisa, un revisor detrás de otro: spec, bugs, rendimiento y seguridad.
8. El Documentador actualiza sus documentos y el Release manager hace el commit.
9. El Release manager te propone el despliegue.

Todo lo que pasa en el incremento queda escrito en su `result.md`.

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

## Cómo rotar una sesión

Cuando una sesión lleva mucho tiempo abierta y rinde peor, se sustituye por otra con el mismo rol.

1. En la sesión que vas a cerrar, escribe:

   ```
   /rotate
   ```

2. El rol cierra lo que tenga a medias y deja en `specs/rotation/<role>/rotN.md` unas notas y un prompt para la sesión siguiente.
3. Abre una sesión nueva con el mismo rol, por ejemplo `./sdd director`. El script encuentra el último `rotN.md` y arranca la sesión pidiéndole que lo lea y siga su prompt; no hay que copiar nada a mano.

Se rota en un punto limpio, y siempre es mejor hacerlo después de un incremento.

## En producción

- El **Operador** vigila el sistema y resuelve lo que no requiere cambiar código. Anota lo que hace en `specs/operation/backlog.md`.
- Lo que requiere cambiar código pasa al Director, que lo lleva al flujo normal de un incremento. No hay vía rápida.
- **Soporte** lleva el registro de los bugs de producción en `specs/operation/bugs.md`.
- Las mejoras entran por el PM, que es quien las añade al roadmap.

## Dónde está cada cosa

Toda la documentación del proyecto vive en `specs/`. La estructura completa y qué es cada documento están en `CLAUDE.md`.
