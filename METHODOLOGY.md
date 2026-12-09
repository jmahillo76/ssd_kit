# Metodología SDD multi-agente: roles, flujo y documentos

Versión 0.85 · 8 dic 2026

**Cómo leer este documento:** las secciones 1 a 6 recogen solo lo decidido o confirmado por el Humano. Lo que es propuesta o duda de Claude sin confirmar va en la sección 7. Lo que queda por hacer está en la sección 8.

## 1. Objetivo y alcance

- **Objetivo:** poder arrancar proyectos desde cero con esta metodología.
- **Alcance:** solo proyectos de desarrollo. Incluye la fase posterior al primer despliegue: operación y mejora.
- **Unidad de trabajo: el incremento (sprint).** Normalmente una feature, o varias simples: un grupo coherente de funcionalidad que se puede implementar de una vez. Lo normal es que vayan en serie, pero no siempre: puede haber más de uno en marcha (sección 6.15).
- **Herramienta:** Claude Code.
- **Idioma:** español en el contenido (`CLAUDE.md`, ficheros de agente, documentos y reportes). Nombres de fichero, carpeta y rol, en inglés.
- **Cómo se arranca un proyecto:** se descomprime el kit (`CLAUDE.md`, `README.md`, una copia de este documento de metodología, `.claude/agents/` y `.claude/skills/`), que es fijo e igual en todos los proyectos, y se abren la sesión del Director y la del PM. Lo específico del proyecto (`scope.md`, `architecture.md`) se crea con el PM y el Arquitecto al empezar.

Ideas en las que se apoya:

1. **Quien hace no se evalúa a sí mismo.** Cada documento lo revisa un rol distinto del que lo escribe; quien vigila producción no repara el código.
2. **Todo pasa por el Director.** Es el único punto de paso entre roles, y por tanto el sitio donde se colocan las aprobaciones humanas.
3. **El humano decide en pocos puntos de mucho impacto.**
4. **Cada acción delicada tiene un único dueño,** y cada rol escribe solo lo que es suyo.

## 2. Documentos

### 2.1 Estructura de carpetas

El proyecto tiene tres carpetas: `dev/`, donde se escribe el desarrollo; `production/`, donde se despliega; y `specs/`, donde están las specs. **Las specs son una sola:** viven únicamente en `proyecto/specs/`; no hay copia en `dev/` ni en `production/`. El kit (`CLAUDE.md`, `README.md` y `.claude/`) va en `proyecto/`. El repositorio git abarca `proyecto/` excluyendo `production/`.

```
proyecto/
├── CLAUDE.md
├── README.md
├── METHODOLOGY.md       copia de este documento
├── TUTORIAL.html        tutorial interactivo de uso
├── sdd                  script que abre las sesiones
├── .gitignore           excluye production/, .quality/ y .claude/worktrees/
├── quality.yml          umbrales de calidad del código y linter del proyecto
├── sdd.yml              configuración del proyecto: panel, frecuencia del alineamiento y canales
├── .claude/
│   ├── agents/
│   │   └── <role>.md
│   ├── skills/
│   └── worktrees/       copias de trabajo de las ramas de incremento; fuera de git
├── templates/           plantillas de increment.md, validate.md y result.md
├── dev/                 aquí se escribe el desarrollo
├── production/          aquí se despliega, una carpeta por componente; fuera del repositorio git
└── specs/               las specs, únicas
    ├── scope.md
    ├── architecture.md
    ├── architecture_summary.html
    ├── user_guide.md
    ├── roadmap.md
    ├── decisions.md
    ├── debt.md
    ├── waiting.md           lo que espera al Humano
    ├── deployments.md       registro de despliegues por componente
    ├── board.html           el tablero del proyecto
    ├── increments/
    │   └── 01-nombre/
    │       ├── increment.md
    │       ├── design.md
    │       ├── validate.md
    │       └── result.md
    ├── research/
    │   ├── findings.md
    │   └── 01-nombre/
    │       ├── research.md
    │       ├── review.md
    │       └── (artefactos, por ejemplo un backtest)
    ├── operation/
    │   ├── bugs.md
    │   └── <componente>/
    │       ├── backlog.md
    │       └── 007-nombre/
    │           └── (adjuntos de una entrada del backlog: configuración, logs)
    ├── alignment/
    │   ├── NN-architect.md    revisión de alineamiento técnico tras el incremento NN
    │   └── NN-pm.md           revisión de alineamiento funcional tras el incremento NN
    ├── rotation/
    │   └── <role>/
    │       └── rotN.md
    └── inbox/
        └── <role>.md    correo sin leer de cada sesión
```

El kit trae ya creadas, vacías, las carpetas `dev/`, `production/`, `specs/`, `specs/inbox/` y `specs/alignment/`, y un `.gitignore` que deja fuera de git `production/`, `.quality/` y `.claude/worktrees/`.

El historial de versiones no tiene fichero: vive en git, mediante etiquetas.

### 2.2 Fijos, iguales en todos los proyectos

| Fichero | Qué es |
|---|---|
| `CLAUDE.md` | La constitución: solo metodología. Estructura de carpetas y qué es cada documento, reglas generales, y dónde encontrar lo específico del proyecto. Migrarlo a `AGENTS.md` es trivial |
| `.claude/agents/<role>.md` | Las instrucciones de cada rol |
| `.claude/skills/` | Nueve skills. **Tablero** (`board`): cómo genera el rol Tablero `specs/board.html`, con su plantilla (sección 6.16). **Reporte** (`pyramid-report`): reporte al Humano con el método de la pirámide (Minto); es un skill, y no una regla de `CLAUDE.md`, para poder reutilizarlo. Refuerza además que las contestaciones sean honestas y que el rol intente entender la posición del interlocutor en lugar de justificar la propia. Lo cargan las seis sesiones, que son las que hablan con el Humano: Director, PM, Arquitecto, Operador, Analista e Investigador. **Rotación:** un único skill, común a todos los roles, con el procedimiento de rotación y un apartado por rol que dice qué significa, para ese rol, cerrar lo que tiene a medias. **Actualización** (`update`): lo usa el Director con `/update` para rotar todas las sesiones al cambiar de versión de la metodología (sección 4.3). **Correo** (`mail`): cómo lee una sesión su correo cuando el Humano se lo pide con `/mail` (sección 4.7). **Resumen visual** (`architecture-summary`): cómo genera el Documentador `architecture_summary.html`; el resultado es visual, en HTML, y sencillo de procesar. **Comprobación de calidad** (`code-quality-check`): script que comprueba de forma automática la calidad del código cambiado (sección 6.11). **Alineamiento** (`design-alignment` y `scope-alignment`): las revisiones de alineamiento del Arquitecto y del PM (sección 6.12) |
| `README.md` | En `proyecto/`, junto a `CLAUDE.md`. Resumen práctico para cualquiera que vaya a usar la metodología, para que sepa cómo empezar. Contiene: qué es la metodología, en un párrafo; cómo instalar el kit en un proyecto nuevo y cómo actualizarlo; qué sesiones abrir, en qué orden y con qué comando; qué roles lanza el Director por su cuenta; cómo preparar las carpetas `dev/`, `production/` y `specs/`; en qué momentos se pide aprobación al Humano; y cómo rotar una sesión |
| `sdd` | Script de arranque de las sesiones. `./sdd <rol>` abre la sesión de ese rol, siempre desde `proyecto/`; si el rol viene de una rotación, arranca la sesión pidiéndole que lea el último `rotN.md` y siga su prompt. Cada sesión se abre con el nombre de su rol. Antes de abrir una sesión comprueba que están `.claude/` y `.gitignore`; si faltan, se para y dice cómo arreglarlo. `./sdd check` abre el Director con un prompt para que compruebe y reporte, sin arreglar nada: las piezas del kit (ficheros de la raíz, agentes, skills y plantillas), las carpetas y el `.gitignore`, que ve los subagentes que le toca lanzar, qué herramienta tiene para enviar mensajes a otras sesiones, y en qué estado está el proyecto. `./sdd operator <componente>` abre el Operador de un componente. `./sdd upgrade <zip>` actualiza el kit de un proyecto en marcha desde el zip de una versión nueva (sección 4.3) |
| `quality.yml` | Fichero de configuración de la calidad del código: umbrales y linter del proyecto (sección 6.11) |
| `templates/` | En `proyecto/templates/`. Plantillas de `increment.md`, `validate.md` y `result.md` |
| `sdd.yml` | Configuración del proyecto: tamaño del panel por defecto, cada cuántos incrementos se hacen las revisiones de alineamiento, cuándo interviene el Humano en la revisión de `validate.md` y qué va por teléfono y qué por correo (secciones 6.4, 6.12, 6.14 y 4.7) |
| `TUTORIAL.html` | En la raíz de `proyecto/`. Tutorial de uso interactivo, para que alguien que no conoce el método pueda usarlo. Se abre en el navegador |
| `METHODOLOGY.md` | En la raíz de `proyecto/`. Copia de este documento de metodología: el documento completo. El README es su resumen práctico; siempre se puede leer el documento entero |

### 2.3 Del producto (`specs/`)

| Fichero | Qué es | Lo escribe |
|---|---|---|
| `scope.md` | Qué se va a hacer | PM, con el Humano, al empezar el proyecto |
| `architecture.md` | Cómo se va a hacer | Arquitecto, con el Humano, al empezar el proyecto; lo actualiza tras cada iteración con el Analista |
| `roadmap.md` | Cuándo se va a hacer: los componentes con su fase y el plan de trabajo | PM en exclusiva. El Director no escribe en él: le pide al PM los cambios de estado |
| `decisions.md` | Registro de decisiones del proyecto | Director, que añade tal cual la entrada que le pasa quien decide |
| `debt.md` | Deuda: los hallazgos de severidad media, para revisarlos después | Director, al cerrar cada incremento, copiando tal cual los hallazgos medios de `result.md`. Lo revisa después el PM con el Humano |
| `waiting.md` | Lo que espera al Humano: solo lo pendiente. Es la fuente de "Lo que te espera" del tablero | Director |
| `deployments.md` | Registro de despliegues: fecha, componente, versión e incremento | Director |
| `board.html` | El tablero del proyecto, con una pestaña por componente (sección 6.16) | Tablero |
| `architecture_summary.html` | Resumen visual de `architecture.md`, para que una persona entienda el proyecto rápidamente. Se genera con el skill `architecture-summary`: un solo fichero HTML sin dependencias, que se regenera entero cada vez, con seis secciones fijas (qué es, componentes, flujos, datos, tecnología, estado) y cada diagrama acompañado de su tabla | Documentador, al cerrar cada incremento |
| `user_guide.md` | Guía para quien usa el producto | Documentador, al cerrar cada incremento |

### 2.4 De cada incremento (`specs/increments/NN-nombre/`)

| Fichero | Qué es | Lo escribe | Cuándo | Lo revisa |
|---|---|---|---|---|
| `increment.md` | Qué hace el incremento: especificación en EARS, con los criterios de aceptación | Analista | Antes de implementar | PM |
| `design.md` | Cómo se implementa | Analista | Antes de implementar | Arquitecto |
| `validate.md` | Cómo se valida | QA | Antes de implementar | PM |
| `result.md` | Qué pasó de verdad. Único fichero de registro del incremento: pasos de coordinación del Director, desviaciones, resultado de las pruebas, hallazgos del panel, roles elegidos y pasadas | Lo crea el Director al abrir el incremento; cada rol escribe su parte | Durante todo el incremento | No aplica |

Todas las revisiones las coordina el Director.

### 2.5 De investigación (`specs/research/`)

| Fichero | Qué es | Lo escribe |
|---|---|---|
| `findings.md` | Índice de investigaciones, para no tener que leerlas todas. Cada entrada lleva el resumen del Investigador, el veredicto del Revisor y la decisión del Humano, sin reformular | Director, que añade la entrada tras la decisión del Humano |
| `NN-nombre/research.md` | Hallazgos completos de una investigación | Investigador |
| `NN-nombre/review.md` | Veredicto del revisor | Revisor de investigación |
| `NN-nombre/…` | Artefactos asociados (por ejemplo, un backtest) | Investigador |

### 2.6 De operación (`specs/operation/`)

| Fichero | Qué es | Lo escribe |
|---|---|---|
| `<componente>/backlog.md` | Acciones del Operador de ese componente en producción: las hechas y las pendientes | El Operador de ese componente |
| `<componente>/NNN-nombre/` | Carpeta por cada entrada del backlog que requiera guardar algo, como un fichero de configuración o un log | Operador |
| `bugs.md` | Registro de bugs de producción de nivel 2 y 3. Una entrada por bug: identificador, nivel, descripción, estado, incremento que lo corrige y versión en que salió | Soporte |

- No se guardan credenciales ni datos sensibles en `specs/operation/`.
- Con varios clientes, este control y esta información son los que permiten priorizar.

### 2.7 De rotación (`specs/rotation/<role>/`)

| Fichero | Qué es | Lo escribe |
|---|---|---|
| `rotN.md` | Traspaso de una rotación: las notas para el siguiente y el prompt con el que arrancar la sesión nueva. Un fichero por rotación, numerado | El rol que va a ser rotado |

### 2.8 Formato de `decisions.md`

Una entrada por decisión, numerada y añadida al final:

```
## D-012 · 2026-12-03 · Arquitectura

**Decisión:** Usar una cola de mensajes en lugar de llamadas directas entre servicios.
**Por qué:** El incremento 04 mostró que las llamadas directas bloqueaban bajo carga.
**Descartado:** Reintentos con espera; no resolvían el bloqueo.
**Decide:** Arquitecto · **Aprueba:** Humano
**Afecta a:** architecture.md
```

- Tipos: Alcance, Arquitectura, Coordinación, Operación.
- Las entradas no se editan. Una decisión que cambia se registra como entrada nueva que cita a la anterior.
- No entra lo que ocurre dentro de un incremento (va en `result.md`) ni las acciones del Operador (van en `backlog.md`).

## 3. Roles

### 3.1 Definición y coordinación

| Rol | Función |
|---|---|
| **Director** | Sesión permanente. Solo coordina: no revisa contenido. Es el punto único de paso: recibe los documentos, coordina las revisiones, elige los roles de cada incremento, conduce las pasadas del panel y enruta las desviaciones y los avisos de operación. Crea `result.md` al abrir el incremento y anota en él cada paso de coordinación. No escribe en `roadmap.md`: los cambios de estado se los pide al PM. Escribe `decisions.md`, `debt.md`, el índice `findings.md`, `waiting.md` y `deployments.md`. Lanza al rol Tablero. Es la primera sesión que se abre. Prioriza los bugs con ayuda del Humano |
| **PM** | Sesión principal, para conservar el contexto. Empieza conversando con el Humano. Escribe `scope.md` y maneja `roadmap.md` en exclusiva. Revisa `increment.md` y `validate.md` de cada incremento. Es la única puerta de entrada de las mejoras al roadmap. Revisa `debt.md` con el Humano. Hace la revisión de alineamiento funcional (sección 6.12) |
| **Arquitecto** | Sesión principal, para conservar el contexto. Escribe y mantiene `architecture.md`. Revisa `design.md` de cada incremento. Hace la revisión de alineamiento técnico (sección 6.12) |

### 3.2 Investigación

| Rol | Función |
|---|---|
| **Investigador** | Lo crea el Humano. Investiga en general, en cualquier momento, y valida lo que investiga (por ejemplo, una estrategia de inversión). Escribe `research.md` y guarda los artefactos asociados |
| **Revisor de investigación** | Revisa los hallazgos y la metodología leyéndolos; no vuelve a ejecutar los artefactos. Escribe su veredicto en `review.md`. Decide el Humano |

### 3.3 Desarrollo, por incremento

| Rol | Función |
|---|---|
| **Analista** | Una sola sesión, `analyst`, que se reutiliza de un incremento a otro: el Humano la limpia con `/clear` entre incrementos. Lleva un incremento cada vez. Escribe `increment.md` y `design.md`, y los entrega al Director |
| **Implementador** | Implementa, corrige los hallazgos altos y avisa de las desviaciones al Director. Antes de entregar, pasa la comprobación automática de calidad |
| **QA** | Interviene siempre; va antes del panel. Antes de implementar, escribe `validate.md`. Antes de implementar las pruebas, revisa lo construido. Después las ejecuta, y las relanza tras cada corrección del Implementador |
| **Revisor de spec** | Elegible por el Director. Verifica contra la spec; marca también lo que sobra |
| **Revisor de bugs** | Elegible por el Director |
| **Revisor de código** | Interviene siempre. Revisa la calidad del código que se genera y deja hallazgos; no modifica el código: corrige el Implementador. No mira lo que sobra (es del Revisor de spec). Los defectos que son a la vez de calidad y de bugs los mira él, y así se los quita al Revisor de bugs. Puede ejecutar código, para pasar las comprobaciones automáticas |
| **Revisor de rendimiento** | Elegible por el Director, solo si hay requisito y medición |
| **Revisor de seguridad** | Elegible por el Director |
| **Documentador** | Mantiene `architecture_summary.html` y `user_guide.md`. No avisa de divergencias entre lo construido y la arquitectura |

El panel revisa de forma secuencial y por tipo, en este orden: spec, código, bugs, rendimiento, seguridad (sección 6.4).

### 3.4 Entrega, operación y soporte

| Rol | Función |
|---|---|
| **Release manager** | Se encarga de las ramas (crearlas, mezclarlas y borrarlas), los commits, los push y de desplegar. Desplegar y revertir requieren aprobación del Humano, sin excepciones. Etiqueta en git cada versión que sube a producción. Hace el commit de los cambios de configuración que aplica el Operador |
| **Tablero** | Subagente lanzado por el Director. Mantiene `specs/board.html`: lo regenera entero cada vez, copiando de los documentos, sin interpretar |
| **Operador** | Uno por componente desplegado (`operator-<componente>`). Sesión independiente, que no se crea por incremento. Administrador y soporte de nivel 1 y 2: observa producción, hace troubleshooting y reporta al Director lo que requiere reparación (nivel 3). Si no hay Director disponible, avisa al Humano. Cambia configuración en producción. Mantiene `backlog.md` |
| **Soporte** | Existe en todos los proyectos. Asíncrono: funciona por avisos. Lleva en `bugs.md` el registro de los bugs de producción de nivel 2 y 3. Sobre ese registro: detecta incoherencias, deduplica y enlaza recurrencias, detecta regresiones y persigue el cierre. Prepara la información para priorizar. Propone mejoras al PM. No lee ni concilia otras fuentes por su cuenta, porque da pie a alucinaciones y a arreglar cosas que no están rotas |

## 4. Implementación en Claude Code

### 4.1 Dónde vive cada cosa

| Necesidad | Mecanismo |
|---|---|
| Reglas comunes a todos los roles | `CLAUDE.md` |
| Instrucciones de cada rol | Un fichero por rol en `.claude/agents/` |
| Reporte en pirámide | Skill en `.claude/skills/` |
| Rotación de una sesión | Skill en `.claude/skills/`, común a todos los roles |
| Actualizar las sesiones a una versión nueva de la metodología | Skill en `.claude/skills/`, que usa el Director con `/update` |
| Resumen visual de la arquitectura | Skill en `.claude/skills/`, que usa el Documentador |
| Comprobación automática de la calidad del código | Skill en `.claude/skills/`, con un script; lo usa el Revisor de código |
| Tablero del proyecto | Skill en `.claude/skills/`, con una plantilla; lo usa el rol Tablero |
| Revisiones de alineamiento | Dos skills en `.claude/skills/`: `design-alignment` (Arquitecto) y `scope-alignment` (PM) |
| Rol que conversa con el Humano | Sesión que abre el Humano con el rol cargado: `./sdd <role>`, que ejecuta `claude --agent <role>` desde `proyecto/`. |
| Rol que trabaja solo | Subagente lanzado por el Director |
| Comunicación entre sesiones | Dos canales: teléfono (síncrono) y correo (asíncrono). Sección 4.7 |

### 4.2 Sesiones y subagentes

| Modo | Roles |
|---|---|
| Sesión permanente | Director (la primera), PM, Arquitecto y un Operador por componente desplegado |
| Sesión que se reutiliza, limpiándola entre incrementos | Analista |
| Sesión que crea el Humano cuando hace falta | Investigador |
| Subagente lanzado por el Director | Implementador, QA, revisores del panel, Documentador, Revisor de investigación, Soporte, Release manager, Tablero |

- Siempre hay un Director.
- **Modelo de cada rol.** Más capaz donde un error cuesta caro o hay que juzgar; más barato donde el trabajo es mecánico. Va fijado en el fichero de cada agente con el campo `model`, que vale tanto para las sesiones como para los subagentes. Al lanzar subagentes, el Director no indica modelo, porque el que indique prevalece sobre el del fichero.

| Modelo | Roles |
|---|---|
| Fable | PM, Arquitecto, Analista, Investigador |
| Opus | Director, Operador, Implementador, QA, revisores del panel (spec, bugs, código, rendimiento y seguridad), Revisor de investigación |
| Sonnet | Documentador, Soporte, Release manager, Tablero |

- **Las revisiones** se piden a las sesiones de PM y Arquitecto por los canales de la sección 4.7.
- Se descartan los equipos de agentes como base.

### 4.3 Rotación de sesiones

Aplica a cualquier rol que vaya a ser rotado.

1. Antes de ser rotado, el rol cierra todo lo que tenga a medias.
2. Deja unas notas para el siguiente.
3. Deja un prompt con el que arrancar la sesión nueva.

- Notas y prompt van en `specs/rotation/<role>/rotN.md`, un fichero por rotación. N es el número de rotación de ese rol, sin ceros (`rot1.md`); cada rol lleva su propia numeración y los ficheros anteriores se conservan.
- El procedimiento vive en un único skill de rotación, común a todos los roles. Que la sesión nueva lea primero el último `rotN.md` va en el fichero de cada agente, no en el skill.
- Se rota en un punto limpio. Siempre es mejor rotar después de un incremento.
- **Hay una sola orden, `/rotate`.** La sesión cierra lo que tiene a medias, deja su `rotN.md` y recuerda al Humano los pasos siguientes, que escribe él en esa misma sesión:

| Paso | Alternativas |
|---|---|
| 1. Soltar el contexto | `/clear`, que limpia la sesión entera (lo normal), o `/compact`, que conserva además un resumen de lo hablado |
| 2. Continuar | Pedirle que lea su fichero de rotación, con la línea que la sesión le da ya escrita |

- Es la misma sesión: no se cierra ni se abre nada. Cerrarla y abrir otra con `./sdd <rol>`, que lee el fichero al arrancar, sigue siendo posible.
- No hay órdenes separadas para limpiar y para compactar: como `/clear` y `/compact` los escribe el Humano, no aportarían nada.
- El desgaste de las sesiones de PM y Arquitecto se minimiza por el trabajo de los Analistas.

**Actualizar a una versión nueva de la metodología.** Una sesión abierta sigue con las instrucciones con las que arrancó, así que hay que rotarla, y siempre con sesión nueva. El Director lo coordina con el skill `update`, que el Humano invoca con `/update`:

1. Antes, el Humano actualiza el kit con `./sdd upgrade <zip>`.
2. El Director comprueba que es un punto limpio, sin incremento a medias.
3. Llama por teléfono a cada sesión abierta para que rote y deje su `rotN.md`.
4. Espera a que todas confirmen.
5. Dice al Humano qué sesiones tiene que volver a abrir con `./sdd <rol>`.

El Director coordina la rotación y rota el último. El mensaje que manda por teléfono lleva la etiqueta `[update]`. Si una sesión no está abierta, la anota como "no abierta" y sigue. Los subagentes no se rotan. Las sesiones las vuelve a abrir el Humano (ver sección 7, punto 6).

**`./sdd upgrade <zip>`.** El zip del kit no se descomprime encima de un proyecto en marcha, porque pisaría su configuración. El comando:

- Sustituye solo las piezas del kit: `CLAUDE.md`, `README.md`, `METHODOLOGY.md`, `TUTORIAL.html`, `sdd`, `templates/`, los agentes y los skills.
- No toca `quality.yml`, `sdd.yml`, `.gitignore`, `specs/`, `dev/` ni `production/`.
- Avisa de los agentes y skills que ya no están en el kit nuevo. No los borra.
- Si falta `quality.yml`, `sdd.yml` o `.gitignore`, lo crea con el del kit. Si a `quality.yml` o a `sdd.yml` del proyecto les falta una clave del kit nuevo, avisa y no la añade.
- Crea las carpetas que falten, como `specs/inbox/` o `specs/alignment/`.
- Cada skill del kit se sustituye entero: borra su carpeta y copia la nueva.

Las órdenes, cambiando la ruta del proyecto y la versión del zip:

```
cd ~/ruta/a/tu/proyecto
unzip -o ~/Downloads/sdd-kit-vX.YY.zip sdd -d .
./sdd upgrade ~/Downloads/sdd-kit-vX.YY.zip
```

La segunda línea saca del zip solo el script `sdd`, para que la actualización la haga siempre el script nuevo. Las mismas tres líneas están en el README y en la ayuda de `./sdd`.

### 4.4 Desarrollo, despliegue y specs

Todo está en la misma máquina, en tres carpetas del proyecto:

| Carpeta | Qué es | Quién trabaja en ella |
|---|---|---|
| `proyecto/dev/` | Donde se escribe el desarrollo | Director y sus subagentes, PM, Arquitecto, Analista |
| `proyecto/production/<componente>/` | Donde se despliega cada componente. Queda fuera del repositorio git | El Operador de ese componente; el Release manager solo para desplegar |
| `proyecto/specs/` | Las specs. Son una sola, sin copias | Cada rol escribe ahí los documentos que le corresponden |

- **Desplegar** es llevar una versión etiquetada a `production/<componente>/`.
- **Revertir** es volver a la etiqueta anterior en esa carpeta.
- **Cada incremento tiene su copia de trabajo,** en `.claude/worktrees/inc-NN/`, con su rama. Los roles que trabajan en un incremento leen y escriben ahí el código y las specs del incremento (sección 6.8).
- Cada rol tiene solo las herramientas que necesita, y sus instrucciones limitan el resto (sección 4.5). Es protección razonable, no absoluta.

### 4.5 Permisos

**Acciones con un único dueño**

| Acción | Único rol que puede hacerla | Carpeta |
|---|---|---|
| Modificar el código del producto | Implementador | `dev/` |
| Escribir y modificar las pruebas | QA | `dev/` |
| Ramas (crear, mezclar y borrar), commit, push y etiquetas en git | Release manager | `dev/` |
| Desplegar y revertir, con aprobación del Humano | Release manager | `production/` |
| Observar, diagnosticar y cambiar configuración | El Operador de cada componente | `production/<componente>/` |
| Lanzar subagentes y la sesión del Analista | Director | No aplica |

- El Implementador puede compilar y lanzar las pruebas existentes para comprobar su trabajo, pero no las escribe ni las modifica.
- El Revisor de código puede ejecutar código, para pasar la comprobación automática de calidad.
- El Director puede ejecutar comandos solo para lanzar la sesión del Analista cuando no está abierta (sección 5, paso 5). Lo limita su instrucción, igual que al resto de roles; no hay control adicional.
- Arquitecto y Analista solo leen el código; no lo ejecutan. Si necesitan probar algo, piden una investigación.
- **No se usan reglas de permisos en `settings.json`.** Valen igual para todas las sesiones y subagentes del proyecto y no se pueden poner por rol, que es lo que hace falta. Lo que se limita por rol va en el fichero de cada agente (las herramientas que tiene); el resto lo limitan sus instrucciones.

**Qué escribe cada rol**

| Rol | Escribe |
|---|---|
| Director | `decisions.md`, `debt.md`, `findings.md`, su parte de `result.md`, `waiting.md`, `deployments.md`, el correo de las sesiones (`specs/inbox/`) y la lista de canales de `sdd.yml` |
| PM | `scope.md`, `roadmap.md`, incluido el estado de cada incremento, y `specs/alignment/NN-pm.md` |
| Arquitecto | `architecture.md`, `specs/alignment/NN-architect.md` y el linter en `quality.yml` |
| Analista | `increment.md`, `design.md` |
| Implementador | Código, y su parte de `result.md` |
| QA | `validate.md`, pruebas, y su parte de `result.md` |
| Revisores del panel | Solo su parte de `result.md` |
| Documentador | `architecture_summary.html`, `user_guide.md` |
| Investigador | Su carpeta en `research/`; puede ejecutar código para sus artefactos |
| Revisor de investigación | `review.md` |
| Operador | El `backlog.md` de su componente y sus carpetas de adjuntos |
| Tablero | `board.html` |
| Soporte | `bugs.md` |
| Release manager | Nada en documentos; solo git y despliegue |

Todos pueden leer todo, y todos escriben su `rotN.md` cuando se les rota.

### 4.6 Qué lee cada rol al arrancar

`CLAUDE.md` lo reciben todos. Además:

| Rol | Lee |
|---|---|
| PM | Al inicio, nada: conversa con el Humano. Para revisar: `scope.md` y el documento a revisar |
| Arquitecto | `scope.md`. Para revisar: `architecture.md` y `design.md` |
| Director | `roadmap.md`, el `result.md` de cada incremento en curso, `waiting.md`, `deployments.md`, lo pendiente de los `backlog.md` y `sdd.yml` |
| Tablero | `roadmap.md`, `waiting.md`, `deployments.md`, los `result.md` en curso, `bugs.md` y los `backlog.md` |
| Analista | `scope.md`, `architecture.md`, su entrada en `roadmap.md`, `decisions.md` y el código |
| Implementador | `increment.md`, `design.md`, `validate.md` y `architecture.md` |
| QA | Antes de implementar: `increment.md`. Después: `validate.md`, `design.md` y el código |
| Revisor de spec | `increment.md` y el código cambiado |
| Revisor de bugs | `design.md` y el código cambiado |
| Revisor de código | `architecture.md`, `quality.yml` y el código cambiado |
| Revisor de rendimiento | El requisito de rendimiento, `design.md` y el código cambiado |
| Revisor de seguridad | `architecture.md` y el código cambiado |
| Documentador | `architecture.md`, `increment.md`, `result.md` y sus dos documentos |
| Release manager | `result.md` y `architecture.md` |
| Operador | `architecture.md`, la tabla de componentes de `roadmap.md`, el `backlog.md` de su componente y `bugs.md` |
| Soporte | `bugs.md` y el aviso recibido |
| Investigador | `findings.md` y la pregunta a investigar |
| Revisor de investigación | `research.md` de esa investigación |

- Cualquier rol que arranca tras una rotación lee primero el `rotN.md` que le dejó el anterior.
- `decisions.md` solo lo leen el Analista y, cuando lo necesiten, PM, Arquitecto y Director.
- Los revisores no leen `result.md` antes de revisar, para que cada revisión sea independiente. Como Claude Code obliga a leer un fichero antes de escribir en él, lo leen después de revisar, para anotar sus hallazgos.

### 4.7 Comunicación entre roles

Para evitar interrupciones constantes en las conversaciones del Humano con las sesiones, la comunicación tiene dos canales. Regula la comunicación con todos los roles que hablan con el Humano (Director, PM, Arquitecto, Operador, Analista e Investigador), no solo con PM y Arquitecto. Con el resto de roles, los subagentes, la comunicación es siempre por teléfono. Para que las sesiones puedan hablar entre ellas tienen que tener activo el control remoto (Remote Control) de Claude Code; con él, funciona. El Director tiene dos maneras de comunicarse:

| Canal | Qué es | Efecto |
|---|---|---|
| **Teléfono** (síncrono) | Mensaje entre sesiones | Llega a la conversación en curso: interrumpe |
| **Correo** (asíncrono) | Lo que el Director deja escrito para un rol | No interrumpe. La sesión solo lo lee cuando el Humano se lo pide explícitamente |

- **El Director usa el teléfono** cuando un incremento está parado esperando a esa sesión, ante problemas urgentes de soporte o de producción, y antes de cerrar un incremento. Todo lo demás va por correo.
- **Antes de cerrar un incremento,** el Director mira qué sesiones están vivas y llama a las que están involucradas en él para que lean su correo y le confirmen que están ok. Hay roles, como el Operador, que no están necesariamente involucrados en el incremento: a esos no los llama. Involucradas son las sesiones que han participado: normalmente PM y Arquitecto; el Analista, solo si sigue en ese incremento y no se ha limpiado para otro; el Operador y el Investigador, solo si han participado. La llamada va al principio del cierre, antes del Documentador y del commit. El Director no sigue hasta que contesten todas las que están vivas; a las que no lo están no las espera. Si alguna no está ok, se trata antes de cerrar.
- **Qué va por cada canal lo decide el Humano, y queda guardado.** La regla anterior es el punto de partida. Está escrita como una lista por motivo en `sdd.yml` (`channels`). El Humano le dice al Director un cambio ("las desviaciones, por correo"), el Director lo guarda en `sdd.yml` y vale desde ese momento, también en las sesiones siguientes. Para reutilizarlo en otro proyecto se copia esa lista.
- **Con el Investigador, el Director habla por teléfono por defecto,** sea cual sea el motivo. Está en `sdd.yml`, en una segunda lista por sesión (`session_channels`), que manda sobre la lista por motivo. El Humano puede cambiarla igual, diciéndoselo al Director.
- **El Humano puede dar el cambio de canal a cualquier sesión,** no solo al Director. La sesión se lo pasa al Director por teléfono, tal cual, y el Director hace caso: lo guarda en `sdd.yml` para esa sesión y lo aplica desde ese momento, sin pedir confirmación al Humano. Las sesiones no escriben en `sdd.yml`.
- **Para aprender con el uso,** el Director anota en `result.md` el canal y el motivo de cada comunicación con una sesión, y en cada revisión de alineamiento da al Humano un recuento de llamadas y correos por sesión y motivo. El Director no cambia ningún canal por su cuenta.
- **Formato de una entrada de correo:** etiqueta con el incremento y el paso, fecha, qué se pide y dónde responder. Al leer el correo, la sesión dice primero al Humano qué le piden y después lo atiende.
- **El correo sin leer** de cada rol está en `specs/inbox/<role>.md`. Solo contiene lo pendiente, para no cargar el contexto de la sesión.
- **El correo leído no se guarda,** para no almacenar demasiado: la sesión borra cada entrada al atenderla. Lo que se pidió y se respondió queda en el `result.md` del incremento, donde el Director anota cada paso de coordinación.
- **Las llamadas por teléfono no se guardan** en ningún fichero.
- **Para que una sesión lea su correo,** el Humano se lo pide con la orden `/mail`.
- **Las sesiones contestan al Director siempre por teléfono.** Lo normal es leer el correo y contestar; no hay excepción para lo que no se puede atender: la sesión contesta igualmente, con el motivo, y borra la entrada.

## 5. Flujo

### Fase 0. Arranque

1. El **Humano** descomprime el kit en la carpeta del proyecto y abre primero la sesión del Director, y después la del PM. El Director está abierto desde el principio. Se hace desde la terminal, cambiando la ruta y la versión del zip:

   ```
   unzip ~/Downloads/sdd-kit-vX.YY.zip -d ~/ruta/a/tu/proyecto
   cd ~/ruta/a/tu/proyecto
   ```

   No se copia con Finder, porque no muestra ni copia `.claude/` ni `.gitignore`, que empiezan por punto. La misma orden está en el README.

### Fase 1. Definición

2. El **PM**, conversando con el Humano, escribe `scope.md`.
3. El **Arquitecto**, con el Humano, escribe `architecture.md`.
4. El **PM** escribe `roadmap.md`. Con la definición escrita, el **Release manager** hace el commit de las specs.

### Fase 2. Por cada incremento

**Antes de implementar**

5. El **Humano** pide al **Director** que abra el incremento. El Director crea `result.md`, pide al **Release manager** la rama del incremento con su copia de trabajo y prepara al **Analista**: da al Humano las dos líneas que tiene que escribir en su sesión, `/clear` para limpiarla del incremento anterior y el incremento que le toca. Si la sesión no está abierta, el Director intenta lanzarla; si no puede, la abre el Humano con `./sdd analyst`.
6. El **Humano** limpia la sesión del **Analista** y le da el incremento. El Analista escribe con él `increment.md` y `design.md`.
7. El **Analista** los entrega al **Director**, que pide la revisión de `increment.md` al **PM**, junto con marcar el incremento en curso en `roadmap.md`, y la de `design.md` al **Arquitecto**.
8. El **Arquitecto** actualiza `architecture.md` tras la iteración con el Analista.
9. El **QA** escribe `validate.md`; el **Director** pide su revisión al **PM**. Cuándo interviene el Humano es configurable (sección 6.14).
10. Si PM o Arquitecto proponen cambios o rechazan `increment.md` o `design.md`, preguntan al Humano: lo hablan con el Director y con él y se decide qué hacer. No se genera fichero propio; si sale una decisión, se anota en `decisions.md`.
11. Si no proponen cambios, el **Release manager** hace el **commit de las specs** del incremento, en su rama, y el **Director** elige los roles y lanza al Implementador directamente.

**Implementación y verificación**

12. El **Implementador** implementa y avisa de las desviaciones al **Director**, que avisa al **PM** o al **Arquitecto** según la causa.
13. El **QA** revisa lo construido, implementa las pruebas y las ejecuta.
14. El **panel** elegido revisa en secuencia. Cuando una pasada encuentra algo alto, el Implementador lo corrige, el QA relanza las pruebas y se hace una pasada más de ese tipo (sección 6.4).

**Cierre**

15. Antes de cerrar, el **Director** mira qué sesiones están vivas y llama por teléfono a las involucradas en el incremento para que lean su correo y le confirmen que están ok. El **PM** marca el incremento como cerrado en `roadmap.md`.
16. El **Release manager** hace el **commit de la implementación** en la rama y el **merge**. Si hay choques, el código lo resuelve el **Implementador** y `architecture.md` el **Arquitecto**. Si la rama principal había cambiado, el **QA** vuelve a pasar las pruebas sobre lo mezclado. Después la rama se lleva a la principal y se borra.
17. El **Documentador** actualiza `architecture_summary.html` y `user_guide.md`, ya sobre la rama principal.
18. El **Release manager** hace el **commit de cierre** y el push, sin aprobación previa; el **Director** envía al Humano un aviso breve y copia los hallazgos medios a `debt.md`.

### Fase 3. Entrega

19. Tras cada incremento, el **Release manager** propone el despliegue de cada componente que el incremento toca. Con la aprobación del Humano, una por componente, lleva la versión a `production/<componente>/` y la etiqueta en git. El **Director** lo anota en `deployments.md`. Un incremento, una versión.

### Fase 4. Operación y mejora

20. El **Operador** de cada componente observa producción y atiende los niveles 1 y 2, anotando en `backlog.md`.
21. La configuración que cambia el Operador en producción la lleva al repositorio el **Release manager**.
22. Los bugs de producción los abre el **Operador** o el **Director**. Los avisos van por el Director hacia **Soporte**, que los registra en `bugs.md`. Los tickets de nivel 2 quedan pendientes en `backlog.md` hasta que el Director los recoge. Si no hay Director disponible, el Operador avisa al Humano.
23. **Soporte** prepara la información para priorizar; el **Director**, con ayuda del Humano, prioriza.
24. Un nivel 3 abre un incremento normal (Fase 2), sin vía rápida.
25. Revertir un despliegue lo hace el **Release manager** con aprobación del Humano.
26. Las mejoras llegan al **PM**, que las añade a `roadmap.md` como incrementos nuevos (sección 6.9).

### Investigación (en cualquier momento)

1. La pide el Humano o un rol (PM, Arquitecto, Analista, Director). Si la pide un rol, necesita el permiso del Humano, que es quien crea el Investigador.
2. El **Investigador** investiga, escribe `research.md` y guarda los artefactos.
3. El **Revisor de investigación** escribe su veredicto en `review.md`.
4. Decide el Humano.
5. El **Director** añade la entrada al índice `findings.md`.

## 6. Reglas

### 6.1 El Director como punto único de paso

- **Enruta documentos; no los resume.** Reenvía cada revisión o desviación tal cual. Las entradas de `decisions.md` las redacta quien decide y el Director las añade sin cambios.
- **Se mantiene ligero.** No lee a fondo lo que pasa por él.
- **Si la causa de una desviación no está clara,** la envía a PM y Arquitecto, o pregunta al Humano; no elige por su cuenta.
- **Human-in-the-loop:** al pasar todo por el Director, se puede meter al Humano donde se vea necesario.

### 6.2 Aprobaciones del Humano

| Momento | Papel del Humano |
|---|---|
| `scope.md`, `architecture.md`, `roadmap.md` | Se escriben con él |
| `increment.md` y `design.md` | El Analista los escribe con él |
| Revisiones de PM y Arquitecto de `increment.md` y `design.md` | Le preguntan solo si proponen cambios o rechazan |
| Revisión de `validate.md` | Configurable: nunca, solo si hay cambios, o su ok explícito siempre (sección 6.14) |
| Investigación | Da permiso para empezar y decide sobre el veredicto |
| Desviación que cambia alcance o arquitectura | Aprueba |
| Pasadas del panel que exceden el mínimo | Ve lo encontrado y autoriza cada pasada adicional. Puede autorizar por adelantado, para un incremento, que se repita hasta subsanar todo |
| Corrección que añade componentes o abstracciones nuevas | Se le escala |
| Commit y push | No aprueba; recibe un aviso breve |
| Priorización de bugs | Ayuda al Director |
| Desplegar y revertir | Aprueba siempre, sin excepción |
| Revisión de `debt.md` | La hace con el PM |
| Tamaño del panel de un incremento | Puede fijarlo al abrirlo; manda sobre lo demás |
| Diferencias de las revisiones de alineamiento | Decide qué hacer |
| Abortar un incremento | Lo pide él y confirma qué se pierde |
| Que un componente pasa a productivo | Lo dice él; lo anota el PM |

### 6.3 Escritura en `result.md` y elección de roles

- **Secciones fijas.** El Director crea el fichero con un apartado por rol. Cada rol escribe solo bajo el suyo.
- **Añadir, no reescribir.**
- **Respuesta corta al Director.** Cada rol escribe el detalle en el fichero y al Director le devuelve una línea.
- El QA y el Revisor de código intervienen siempre. El Director elige el resto de roles; la elección y su motivo quedan escritos.
- El revisor de rendimiento solo interviene si hay un requisito y algo que medir.

### 6.4 Pasadas del panel y corrección

El bucle rota hasta que Implementador y panel están de acuerdo y no ven errores altos. Las revisiones son secuenciales y por tipo de revisor.

| Orden | Revisor | Pasadas mínimas |
|---|---|---|
| 1 | Spec | 1 |
| 2 | Código | 1 |
| 3 | Bugs | 3 |
| 4 | Rendimiento | 1 |
| 5 | Seguridad | 1 |

- **Si una pasada encuentra algo alto,** el Implementador lo corrige, el QA relanza las pruebas y se hace una pasada más de ese tipo.
- **El mínimo se hace siempre,** sin pedir nada al Humano. Dentro del mínimo, la corrección la comprueba la pasada siguiente, ya prevista.
- **Las pasadas que exceden el mínimo las autoriza el Humano:** el Director le escala lo encontrado para que autorice esa pasada adicional.
- **Modo desatendido:** el Humano puede indicar que, en ese incremento, se repita hasta subsanar todo sin esperarle, por si no va a estar disponible.
- Solo la severidad alta bloquea.
- **Tamaño del panel.** Se puede definir para todo el proyecto o para un incremento concreto. Hay dos tamaños:

| Tamaño | Quién interviene | Pasadas mínimas |
|---|---|---|
| **Completo** | El QA y los revisores que elija el Director, según la tabla anterior | Las de la tabla anterior |
| **Rápido** | Solo el QA, el Revisor de código y el Revisor de bugs | Bugs 1, código 1 |

- **Cómo se fija el tamaño:** por defecto del proyecto, en `sdd.yml`, con la clave `panel`, que vale `completo` o `rapido` (por defecto, `completo`). Para un incremento concreto, el PM lo anota con el Humano en la entrada de ese incremento en `roadmap.md`, como `panel: rapido`. El Humano también puede decírselo al Director al abrir el incremento, y eso manda sobre lo anterior. El Director anota en `result.md` el tamaño usado.
- Se escala al Humano cualquier corrección que añada componentes o abstracciones nuevas, porque el bucle tiende a sobrearquitecturar en soluciones ineficientes.

### 6.5 Severidad de los hallazgos

| Severidad | Qué es | Efecto |
|---|---|---|
| **Alta** | Incumple un requisito de `increment.md`, hace fallar una prueba de `validate.md`, da resultados incorrectos, pierde o corrompe datos, rompe algo que antes funcionaba, o abre un fallo de seguridad aprovechable. También lo que sobra: código o funcionalidad que la especificación no pide | Bloquea: vuelve al Implementador |
| **Media** | Funciona según lo pedido, pero deja un riesgo: un caso límite sin tratar fuera de la especificación, se aparta de `architecture.md` sin efecto funcional, o es difícil de mantener | No bloquea. Va a `debt.md` |
| **Baja** | Estilo, nombres, mejoras menores | No bloquea. Se queda en `result.md` |

- **Todo hallazgo alto lleva su prueba:** el requisito que incumple o un caso concreto que falla, con fichero y línea. Si el revisor no puede mostrarlo, es medio.
- Si el Implementador cree que algo añadido es necesario, lo avisa como desviación para que se incorpore al diseño o a la especificación.

### 6.6 Desviaciones

| Tipo | Circuito |
|---|---|
| Del Implementador respecto al plan | Implementador → Director → PM o Arquitecto, según la causa |
| Cambia alcance o arquitectura | Además, lo aprueba el Humano |
| El QA cree que hay que cambiar `validate.md` tras ver lo construido | QA → Director → PM. El QA no lo modifica por su cuenta |
| Cualquier cambio en `roadmap.md`, incluido el estado de un incremento | Director → PM |

Las pruebas deben cubrir todos los casos de `validate.md` ya aprobado.

### 6.7 Niveles de soporte

| Nivel | Quién lo atiende | Registro |
|---|---|---|
| N1 | Operador | `backlog.md` |
| N2 | Operador | `bugs.md`, que lleva Soporte |
| N3 | Pasa por el Director, que abre un incremento | `bugs.md`, que lleva Soporte |

Los niveles se aplican a los componentes productivos. En un componente desplegado que aún no lo es, lo que detecta su Operador va al Director y entra por el flujo normal (sección 6.15).

### 6.8 Git y despliegue

- **Repositorio:** abarca `proyecto/` excluyendo `production/`, mediante `.gitignore`.
- **Ramas:** cada incremento se desarrolla en su propia rama y, al terminar, se hace merge. Si llega otra cosa urgente, se abre otra rama. Así puede haber más de un incremento en marcha.
- **Qué va en la rama y qué en la principal.** Lo que describe el incremento viaja en su rama; lo que es registro del proyecto vive solo en la rama principal, donde lo ven todos y nunca choca.

| Va en la rama del incremento | Vive solo en la rama principal |
|---|---|
| `increment.md`, `design.md`, `validate.md` | `roadmap.md` |
| El código y las pruebas | `decisions.md`, `debt.md`, `findings.md` |
| Los cambios de `architecture.md` que trae ese incremento | `result.md` de cada incremento |
| | `scope.md`, operación, correo, rotaciones y alineamiento |

- **Si dos incrementos cambian la misma parte de `architecture.md`,** el choque salta en el merge y lo resuelve el Arquitecto, antes de que el QA vuelva a probar.
- **El merge lo hace el Release manager.** Después del merge, el QA vuelve a pasar las pruebas, porque el código que se despliega es el mezclado, no el de la rama.
- **Dos commits por incremento, en su rama:** uno al especificar, cuando `increment.md`, `design.md` y `validate.md` están aprobados y antes de implementar; y otro al implementar, al cerrar el incremento.
- **En la rama principal:** el commit de las specs de la definición (`scope.md`, `architecture.md` y `roadmap.md`) al terminar la fase 1; el commit de cierre de cada incremento, tras el merge; y el commit de un aborto.
- **Estado en `roadmap.md`:** el Director pide al PM "en curso" en la misma llamada en la que le pide revisar `increment.md`, y "cerrado" en la llamada de confirmación antes de cerrar. Así no hay llamadas nuevas y el estado entra en el commit siguiente.
- Se despliega tras cada incremento, cada componente en `production/<componente>/`, siempre desde la rama principal, y toda versión que se sube a producción se etiqueta en git.
- Desplegar y revertir requieren siempre la aprobación del Humano, sin excepción.

### 6.9 Orígenes de las mejoras

El PM es la única puerta de entrada al roadmap, y el Humano decide con él qué entra.

| Origen | Cómo llega al PM |
|---|---|
| El Humano | Directamente, en su sesión |
| Soporte | Propuesta a partir de `bugs.md` |
| Deuda | De la revisión de `debt.md` que hacen PM y Humano |
| Investigación | De una investigación con veredicto favorable, a través de `findings.md` |

El Operador y el resto de roles no proponen mejoras directamente: lo que ven llega como bug, como entrada del backlog, como hallazgo medio en `debt.md` o como desviación por el Director.

### 6.10 Reglas generales

- Un agente que encuentra una contradicción entre su tarea y lo que ve se detiene y escala; no fuerza el encaje.
- No se guardan credenciales ni datos sensibles en `specs/operation/`.

### 6.11 Calidad del código

- **Comprobación automática.** La calidad del código cambiado se comprueba con un script, dentro del skill `code-quality-check`, para no gastar tokens en lo que una herramienta puede medir. El Revisor de código solo lee código para lo que ninguna herramienta cubre.
- **Herramienta:** `lizard`, que es de Python y mide complejidad, parámetros, tamaño, acoplamiento y duplicación. No se usa Node.
- **Instalación:** la hace el propio script la primera vez, en `proyecto/.quality/`, fuera de git. Solo necesita Python en la máquina.
- **Configuración:** los umbrales están en `quality.yml`. El linter del proyecto, que depende del lenguaje, y su comando de instalación también van ahí, y los fija el Arquitecto.
- **Estilo:** lo aplica el Implementador, con la guía de estilo y el formateador del proyecto. El Revisor de código no lo mira.
- **Solape con bugs:** los defectos que son a la vez de calidad y de bugs los mira el Revisor de código, y así se los quita al Revisor de bugs. Por eso va antes que él en el panel.
- **Estándar:** la lista de mantenibilidad de ISO/IEC 5055 (CISQ), publicada por MITRE como CWE-1307 (29 defectos). Un defecto en código del incremento, con fichero y línea, es alto; en código anterior, medio. Lo que detecta el script es alto sin más prueba.
- **Umbrales de `quality.yml`:** los valores por defecto de CISQ. Complejidad ciclomática 20 por función; 7 parámetros; 5 llamadas salientes; 1000 líneas por fichero; 7 niveles de herencia; 10 clases hijas; 7 accesos a ficheros o SQL por función; 2 % de código comentado; código muerto, 5 % del lógicamente muerto y 0 % del estructuralmente muerto; 10 % de código duplicado. Los cambia el Arquitecto con aprobación del Humano.
- **El Implementador pasa el mismo script antes de entregar,** para que casi todo se corrija antes del panel.
- **El script:** compara con el punto donde nace la rama del incremento: todo el código cambiado desde ahí es del incremento. Un bloque cuenta como duplicado a partir de 70 tokens (`duplicate_min_tokens`). El Revisor de código numera sus hallazgos C-01, C-02…

### 6.12 Revisiones de alineamiento

Para que el código no se separe de lo especificado, PM y Arquitecto revisan periódicamente lo construido, cada uno desde su lado:

| Revisión | Quién | Qué comprueba |
|---|---|---|
| **Técnica** | Arquitecto | Que el código está alineado con su diseño (`architecture.md`) |
| **Funcional** | PM | Que funcionalmente se hace lo que se pide y está alineado con lo especificado |

- **Cuándo:** cada n incrementos, inicialmente cada 4, y como mínimo una vez al final del desarrollo, que es cuando `roadmap.md` no tiene incrementos pendientes. n se fija en `sdd.yml`, con la clave `alignment_every`. Se cuentan los incrementos cerrados desde la última revisión; los abortados no cuentan.
- **Bloquea:** el incremento siguiente espera a que terminen las dos revisiones.
- **Quién avisa:** el Director, por teléfono, porque bloquea.
- **Cómo:** cada revisión tiene su skill: `design-alignment` (Arquitecto) y `scope-alignment` (PM).
- **Dónde queda el resultado:** `specs/alignment/NN-architect.md` y `specs/alignment/NN-pm.md`, donde NN es el último incremento revisado.
- **Formato del resultado:** dice "Alineado" o "Con diferencias" y lleva una tabla de diferencias, numeradas AT-01 (técnicas) y AF-01 (funcionales).
- **Cada diferencia indica dónde está.** Si no se puede señalar, no se anota.
- **Si hay diferencias,** se comunican al Humano para decidir qué hacer. PM y Arquitecto no proponen qué hacer con cada una.

### 6.13 Abortar un incremento

Hay una sola manera de abortar un incremento: echar atrás la implementación, lo que incluye la funcionalidad.

- **Solo incrementos en vuelo,** es decir, en curso y sin cerrar. Un incremento ya cerrado o desplegado no se aborta.
- **Lo pide el Humano al Director.**
- **Abortar es borrar la rama del incremento.** Con ella desaparecen el código, `increment.md`, `design.md`, `validate.md` y los cambios de `architecture.md` de ese incremento.
- **Antes de borrar nada,** el Director confirma con el Humano qué se va a perder.

| Paso | Quién |
|---|---|
| Borrar la rama del incremento y su copia de trabajo | Release manager |
| Marcar el incremento como abortado en `roadmap.md` | PM |
| Anotar el aborto en `result.md` | Director |
| Commit del aborto en la rama principal: `roadmap.md` y `result.md` | Release manager |

- **`result.md` se conserva,** como registro del aborto: está en la rama principal.

### 6.14 Revisión de `validate.md`

`validate.md` puede no necesitar al Humano. El PM lo revisa siempre; cuándo interviene el Humano es configurable.

| Modo | Qué pasa |
|---|---|
| `nunca` | El PM no pregunta al Humano. Si propone cambios, van al QA por el Director, el QA corrige y el PM vuelve a revisar. Queda anotado en `result.md` |
| `si_hay_cambios` | El PM pregunta al Humano solo si propone cambios o lo rechaza |
| `siempre` | `validate.md` necesita el ok explícito del Humano antes de implementar. El PM lo revisa, se lo enseña y no contesta al Director hasta tenerlo |

- **Cómo se fija:** para todo el proyecto, en `sdd.yml`, con la clave `validate_humano`. Para un incremento concreto, el Humano se lo dice al Director al abrirlo, y eso manda.
- El Director dice el modo al PM en la petición de revisión y anota en `result.md` el modo usado.

### 6.15 Componentes

Un proyecto puede tener varias partes que se ponen en producción por separado. Por ejemplo, en un bot de trading: un banco para analizar y descubrir estrategias, y el bot que ejecuta en vivo. Primero se hace una parte y se pone en producción, y después la otra.

- **Cada parte es un componente.** Si hay una parte conjunta, compartida por otras, se considera un componente más.
- **La definición es global.** Hay un solo `scope.md`, un solo `architecture.md` y un solo `roadmap.md` por proyecto, con los componentes dentro: una sección por componente en `scope.md` y en `architecture.md`, y cada incremento de `roadmap.md` dice a qué componente pertenece. No hay ficheros por componente.
- **La fase de cada componente** (definición, desarrollo o producción) la declara el PM, con el Humano, en una tabla al principio de `roadmap.md`.
- **Desplegar y estar productivo son cosas distintas.** Un componente puede tener versiones desplegadas y no estar todavía productivo, es decir, en uso real.

| | Desplegar | Estar productivo |
|---|---|---|
| Qué es | Llevar una versión a `production/` | Que el componente está en uso real |
| Cuándo ocurre | Tras cada incremento | Cuando el Humano lo dice |
| Quién decide | El Humano aprueba cada despliegue, siempre | El Humano; el PM lo anota en `roadmap.md` |

- **Las fases de un componente son tres:** definición, desarrollo y productivo. "Desplegado" no es una fase: es un dato que puede darse en las dos últimas.
- **Antes de ser productivo,** un fallo visto en lo desplegado no es un bug de producción: vuelve al flujo normal, como incremento nuevo o como mejora por el PM.
- **Desde que es productivo,** sus fallos son bugs de producción, con nivel, y los registra Soporte en `bugs.md`.
- **Hay un Operador por cada componente desplegado.** Existe desde el primer despliegue del componente, aunque no sea productivo; mientras no lo sea, lo que detecta lo pasa al Director y entra por el flujo normal.
  - Cada uno es una sesión con el nombre del componente: `operator-<componente>`, abierta con `./sdd operator <componente>`, con su correo y sus rotaciones propios, igual que los Analistas.
  - Cada componente se despliega en `production/<componente>/`, y su Operador trabaja solo ahí.
  - Cada Operador lleva su propio backlog, `specs/operation/<componente>/backlog.md`. `bugs.md` sigue siendo uno, porque lo escribe solo Soporte.
  - Un componente común no tiene Operador propio, porque no se despliega solo: va dentro de los que lo usan.
- **El Director se abre desde el principio,** antes que el PM, y sigue abierto cuando se define un componente nuevo. Durante la definición mantiene el tablero y lanza el commit de la definición.
- **La numeración de incrementos es una sola** para todo el proyecto.
- **Los incrementos no van siempre en serie:** no es realista. Puede haber más de un incremento en marcha a la vez, porque cada uno va en su rama (sección 6.8). 
- **La deuda se queda en `debt.md`,** como está; no se reparte por componente ni cambia de formato.

### 6.16 Tablero del proyecto

`specs/board.html` es la página donde el Humano ve tres cosas: lo que le espera, dónde está el trabajo en marcha y el plan.

- **Una pestaña por componente.** Cada pestaña muestra el tablero de la fase de ese componente:

| Fase del componente | Secciones del tablero |
|---|---|
| Definición | Lo que te espera · Definición (alcance, arquitectura, roadmap, commit). Sin plan |
| Desarrollo | Lo que te espera · Incremento actual, con sus fases y el detalle del panel · El plan, por estado |
| Productivo | Lo que te espera · Producción (versión desplegada, versión anterior, bugs abiertos, acciones del Operador) · Incremento actual · El plan |

- **Cada tarjeta del plan es un incremento.**
- **Lo mantiene el rol Tablero** (`board`): un subagente que lanza el Director, con modelo Sonnet, que escribe solo ese fichero. Lo regenera entero cada vez, a partir de una plantilla fija, copiando de los documentos sin interpretar.
- **Lo que espera al Humano lo declara el Director,** en `specs/waiting.md`: añade una entrada cuando algo queda esperándole y la quita cuando se resuelve. Cada entrada dice qué es, de qué componente e incremento, si bloquea y en qué sesión actúa el Humano.
- **Cuándo se regenera:** cuando cambia `waiting.md`, cuando un incremento cambia de fase, cuando un componente cambia de fase o se despliega, y cuando cambia el plan. El Director agrupa: si hace varios cambios seguidos, lanza al Tablero una vez al final.
- **Riesgo aceptado:** lo que espere al Humano en una sesión y no pase por el Director no sale en el tablero. Se corrige con el uso: las sesiones avisan al Director por correo cuando dejan algo pendiente del Humano.
- **La deuda no tiene sección propia:** se queda en `debt.md`.

## 7. Propuestas y dudas de Claude sin confirmar por el Humano

No deben darse por decididas.

1. **Revisor de código: lo que está sin comprobar.**
   - Los umbrales salen de un resumen de un PDF de CISQ de 2019; la norma ISO no se ha leído.
   - Que el detector de duplicados de `lizard` dé un porcentaje comparable al umbral de CISQ.
   - El script está probado solo con un proyecto de ejemplo en Python: detecta parámetros de más y bloques duplicados, y distingue código nuevo de código anterior. No está probado con el linter ni con otros lenguajes.
2. **`./sdd upgrade`: lo que está sin probar.** Probado solo en Linux, actualizando un proyecto con el kit v0.42; sin probar en macOS.
3. **`/update`: lo que está sin verificar.** Que los subagentes carguen la versión nueva la próxima vez que se lanzan (por eso no se rotan), y que una llamada por teléfono baste para que otra sesión ejecute su rotación.
4. **Modelos: lo que está sin verificar.** A qué versión concreta apunta cada alias (`fable`, `opus`, `sonnet`), y si las salvaguardas de ciberseguridad de Fable frenarían revisiones de seguridad (por eso el Revisor de seguridad usa Opus).
5. **Analista reutilizado: detalles elegidos por Claude y cosas sin probar.**
   - **Las dos líneas** que el Director da al Humano para el Analista: `/clear` y "Incremento NN-nombre. Trabaja en la copia de trabajo .claude/worktrees/inc-NN/".
   - **Si la sesión no está abierta,** el Director intenta lanzarla en segundo plano (`claude --agent analyst --bg --name analyst "…"`), como estaba decidido; si falla, la abre el Humano. Sin probar.
   - **Un incremento cada vez:** con dos incrementos en marcha, el segundo espera a que el Analista entregue los documentos del primero.
   - **Confirmación antes de cerrar:** el Director solo llama al Analista si sigue en ese incremento. Una vez limpiado para otro, no lo recuerda.
   - **Rotaciones:** el Analista ignora un fichero de rotación que sea de otro incremento.
   - **Sin comprobar:** que tras `/clear` la sesión conserve su rol y su nombre.
6. **Que el Director arranque al resto de roles.** El Humano quiere que el Director, al arrancar, lance las demás sesiones y que se puedan buscar desde VS Code. Según la documentación de Claude Code, una sesión se puede lanzar en segundo plano con su rol y su nombre (`claude --agent pm --bg --name pm "…"`), y el Director ya puede ejecutar comandos. Sin comprobar: que funcione lanzado por el Director, y que esas sesiones se puedan abrir y usar desde VS Code y no solo desde el terminal (`claude agents`). Hay una prueba pendiente, que el Humano ha dejado para después.
7. **Sin comprobar, de la v0.65:** cómo mira el Director qué sesiones están vivas; y cómo se activa el control remoto al abrir una sesión, que el script `sdd` no hace.
8. **Canales en `sdd.yml`: detalles elegidos por Claude.** Que la lista vaya en `sdd.yml` y se llame `channels`; los doce motivos con los que viene y el canal de cada uno (`revision_documento`, `estado_roadmap`, `desviacion`, `confirmacion_cierre`, `alineamiento`, `aborto`, `actualizacion` y `urgente_produccion`, por teléfono; `aviso`, `mejora`, `investigacion` y `deuda`, por correo); que un motivo que no esté en la lista vaya por correo salvo que un incremento esté parado; y que el recuento se dé con cada revisión de alineamiento. También que el canal por sesión sea una segunda lista, `session_channels`, que manda sobre la de motivos. Que una sesión pueda llevar ahí un canal por motivo, y que mande lo más concreto: sesión y motivo, después sesión, después motivo. Que lo que el Humano dice en una sesión se guarde solo para esa sesión.
9. **`TUTORIAL.html`: lo que ha elegido Claude.**
   - **Nombre y sitio:** `TUTORIAL.html`, en la raíz del kit; `./sdd upgrade` lo sustituye como al resto de piezas.
   - **Formato:** un solo fichero sin dependencias ni conexión, en español, con modo claro y oscuro. Recuerda en el navegador por dónde vas.
   - **Contenido, en nueve capítulos:** la idea, instalar (genera las órdenes con tus rutas), definir el proyecto, un incremento en 12 pasos (quién actúa y qué te toca), los roles, cuándo decides, "¿qué hago si…?" (14 situaciones con buscador), chuleta y cinco preguntas de comprobación.
   - **Frase que no está decidida:** la duración ("20 minutos"), que es una estimación.
   - **Mantenimiento:** su contenido está escrito a mano a partir de este documento; no se genera solo, así que hay que actualizarlo cuando cambie la metodología.
   - **Probado:** en Chrome, sin errores; sin probar en Safari.
10. **Revisión de `validate.md`: detalles elegidos por Claude.**
   - El nombre de la clave (`validate_humano`) y de sus valores.
   - El valor con el que viene el kit: `si_hay_cambios`, que es lo que había hasta ahora.
   - En modo `nunca`, si tras dos vueltas entre PM y QA no hay acuerdo, el Director para y escala al Humano.
   - En modo `nunca`, el PM dice al Humano en una línea que ha revisado `validate.md`, sin esperar respuesta.
   - Para un incremento concreto solo se fija diciéndoselo al Director; no se anota en `roadmap.md`, a diferencia del tamaño del panel.
11. **Rotación: detalles elegidos por Claude y cosas sin comprobar.**
   - **Quién limpia o compacta:** el Humano, escribiendo `/clear` o `/compact`. Según la documentación de Claude Code son órdenes del propio programa; no he encontrado que una sesión pueda lanzarlas sola.
   - **Quién pide leer el fichero:** el Humano, con una segunda línea que la sesión le da ya escrita.
   - **Sin comprobar:** que tras `/clear` la sesión conserve su rol y su nombre, que es lo que supone esta forma de rotar.
   - **El texto que acompaña a `/compact`** orienta el resumen, según la documentación. Sin probar que lo deje tan corto como se pide.
   - **Al actualizar el kit se usa siempre sesión nueva.** Supuesto de Claude, sin comprobar: una sesión limpiada o compactada sigue con las instrucciones del rol con las que arrancó.
   - **Se quita la clave `rotation` de `sdd.yml`,** que ya no hace falta al haber una orden por cada forma.
   - **El texto exacto** con el que la sesión recuerda los pasos siguientes.
12. **Ramas, componentes y tablero: detalles elegidos por Claude al llevarlos al kit.** Nada de esto está probado en Claude Code.
   - **Copia de trabajo:** una por incremento, fija, en `.claude/worktrees/inc-NN/`, con la rama `inc-NN`. La crea el Release manager con `git worktree add`. No se usa `isolation: worktree` de Claude Code, porque da una copia temporal a cada subagente y aquí Implementador, QA y revisores tienen que compartir la del incremento.
   - **Sin comprobar:** que las sesiones y los subagentes, lanzados desde la carpeta principal, trabajen sin problema dentro de esa ruta; y que las instrucciones de cada rol basten para que no escriban en la carpeta principal.
   - **Orden del merge:** primero se trae la rama principal a la rama del incremento, ahí se resuelven los choques y el QA vuelve a probar, y solo entonces se lleva a la principal. Así la principal nunca queda rota.
   - **El QA vuelve a pasar las pruebas solo si la rama principal había cambiado** desde que nació la rama. Si no cambió, lo mezclado es idéntico a lo ya probado.
   - **Commit de cierre:** además de los dos commits en la rama, uno en la principal tras el merge, con los documentos del Documentador y los registros. El Documentador pasa a actuar después del merge.
   - **Aborto:** al borrar la rama desaparecen las specs del incremento y los cambios de arquitectura. Por eso el Director ya no elimina ficheros y el Arquitecto ya no deshace nada, que eran pasos decididos antes de haber ramas.
   - **`specs/deployments.md`:** fichero nuevo donde el Director anota cada despliegue. Hace falta porque el tablero necesita saber qué versión tiene cada componente y ningún documento lo decía.
   - **Formato de `waiting.md`** y numeración W-001; formato de la tabla de componentes de `roadmap.md` (componente, fase, usa) y del campo `componentes:` de cada incremento.
   - **Un componente común** no se despliega solo: al tocarlo se propone desplegar los componentes que lo usan.
   - **`.gitignore`:** gana la línea `/.claude/worktrees/`. `./sdd upgrade` no toca el `.gitignore` de un proyecto en marcha: avisa de que falta.
   - **Comprobación de calidad:** se ejecuta desde la copia de trabajo, y crea ahí su propio entorno la primera vez. Probado solo que calcula bien el punto donde nace la rama.
   - **Plantilla del tablero:** probada en Chrome con datos de ejemplo; sin probar generada por el rol.
13. **Punto débil que sigue abierto.** El Director añade entradas al correo de una sesión (`specs/inbox/<role>.md`) mientras esa sesión las borra: si coinciden, una escritura puede pisar a la otra.

## 8. Por hacer

Están redactados en borrador `CLAUDE.md`, los 18 agentes, los nueve skills, `quality.yml`, `sdd.yml`, las tres plantillas, `README.md` y `TUTORIAL.html` (kit v0.85). Ninguno está revisado por el Humano ni probado en Claude Code.

1. Revisar con el Humano los borradores del kit.
2. Hacer la prueba de lanzar una sesión en segundo plano y abrirla desde VS Code (sección 7, puntos 5 y 6).
3. Probar la metodología en un proyecto real.
4. Decidir tres cosas que siguen abiertas:
   - `decisions.md`: quién lo escribe y qué se registra, para que PM y Arquitecto no llamen al Director tras cada decisión.
   - Si el Director tiene buzón de correo, para que el sentido sesión → Director también sea configurable.
   - Si se añade un gancho para no tener que escribir la segunda línea al rotar compactando.
