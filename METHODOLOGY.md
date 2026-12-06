# Metodología SDD multi-agente: roles, flujo y documentos

Versión 0.67 · 6 dic 2026

**Cómo leer este documento:** las secciones 1 a 6 recogen solo lo decidido o confirmado por el Humano. Lo que es propuesta o duda de Claude sin confirmar va en la sección 7. Lo que queda por hacer está en la sección 8.

## 1. Objetivo y alcance

- **Objetivo:** poder arrancar proyectos desde cero con esta metodología.
- **Alcance:** solo proyectos de desarrollo. Incluye la fase posterior al primer despliegue: operación y mejora.
- **Unidad de trabajo: el incremento (sprint).** Normalmente una feature, o varias simples: un grupo coherente de funcionalidad que se puede implementar de una vez. Los incrementos van en serie.
- **Herramienta:** Claude Code.
- **Idioma:** español en el contenido (`CLAUDE.md`, ficheros de agente, documentos y reportes). Nombres de fichero, carpeta y rol, en inglés.
- **Cómo se arranca un proyecto:** se descomprime el kit (`CLAUDE.md`, `README.md`, una copia de este documento de metodología, `.claude/agents/` y `.claude/skills/`), que es fijo e igual en todos los proyectos, y se abre la sesión del PM. Lo específico del proyecto (`scope.md`, `architecture.md`) se crea con el PM y el Arquitecto al empezar.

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
├── .gitignore           excluye production/ y .quality/
├── quality.yml          umbrales de calidad del código y linter del proyecto
├── sdd.yml              configuración del proyecto: panel, frecuencia del alineamiento y canales
├── .claude/
│   ├── agents/
│   │   └── <role>.md
│   └── skills/
├── templates/           plantillas de increment.md, validate.md y result.md
├── dev/                 aquí se escribe el desarrollo
├── production/          aquí se despliega; fuera del repositorio git
└── specs/               las specs, únicas
    ├── scope.md
    ├── architecture.md
    ├── architecture_summary.html
    ├── user_guide.md
    ├── roadmap.md
    ├── decisions.md
    ├── debt.md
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
    │   ├── backlog.md
    │   ├── bugs.md
    │   └── 007-nombre/
    │       └── (adjuntos de una entrada del backlog: configuración, logs)
    ├── alignment/
    │   ├── NN-architect.md    revisión de alineamiento técnico tras el incremento NN
    │   └── NN-pm.md           revisión de alineamiento funcional tras el incremento NN
    ├── rotation/
    │   └── <role>/
    │       └── rotN.md
    └── inbox/
        └── <role>.md    correo sin leer de cada sesión
```

El kit trae ya creadas, vacías, las carpetas `dev/`, `production/`, `specs/`, `specs/inbox/` y `specs/alignment/`, y un `.gitignore` que deja fuera de git `production/` y `.quality/`.

El historial de versiones no tiene fichero: vive en git, mediante etiquetas.

### 2.2 Fijos, iguales en todos los proyectos

| Fichero | Qué es |
|---|---|
| `CLAUDE.md` | La constitución: solo metodología. Estructura de carpetas y qué es cada documento, reglas generales, y dónde encontrar lo específico del proyecto. Migrarlo a `AGENTS.md` es trivial |
| `.claude/agents/<role>.md` | Las instrucciones de cada rol |
| `.claude/skills/` | Ocho skills. **Reporte** (`pyramid-report`): reporte al Humano con el método de la pirámide (Minto); es un skill, y no una regla de `CLAUDE.md`, para poder reutilizarlo. Refuerza además que las contestaciones sean honestas y que el rol intente entender la posición del interlocutor en lugar de justificar la propia. Lo cargan las seis sesiones, que son las que hablan con el Humano: Director, PM, Arquitecto, Operador, Analista e Investigador. **Rotación:** un único skill, común a todos los roles, con el procedimiento de rotación y un apartado por rol que dice qué significa, para ese rol, cerrar lo que tiene a medias. **Actualización** (`update`): lo usa el Director con `/update` para rotar todas las sesiones al cambiar de versión de la metodología (sección 4.3). **Correo** (`mail`): cómo lee una sesión su correo cuando el Humano se lo pide con `/mail` (sección 4.7). **Resumen visual** (`architecture-summary`): cómo genera el Documentador `architecture_summary.html`; el resultado es visual, en HTML, y sencillo de procesar. **Comprobación de calidad** (`code-quality-check`): script que comprueba de forma automática la calidad del código cambiado (sección 6.11). **Alineamiento** (`design-alignment` y `scope-alignment`): las revisiones de alineamiento del Arquitecto y del PM (sección 6.12) |
| `README.md` | En `proyecto/`, junto a `CLAUDE.md`. Resumen práctico para cualquiera que vaya a usar la metodología, para que sepa cómo empezar. Contiene: qué es la metodología, en un párrafo; cómo instalar el kit en un proyecto nuevo y cómo actualizarlo; qué sesiones abrir, en qué orden y con qué comando; qué roles lanza el Director por su cuenta; cómo preparar las carpetas `dev/`, `production/` y `specs/`; en qué momentos se pide aprobación al Humano; y cómo rotar una sesión |
| `sdd` | Script de arranque de las sesiones. `./sdd <rol>` abre la sesión de ese rol, siempre desde `proyecto/`; si el rol viene de una rotación, arranca la sesión pidiéndole que lea el último `rotN.md` y siga su prompt. Cada sesión se abre con el nombre de su rol. Antes de abrir una sesión comprueba que están `.claude/` y `.gitignore`; si faltan, se para y dice cómo arreglarlo. `./sdd check` abre el Director con un prompt para que compruebe y reporte, sin arreglar nada: las piezas del kit (ficheros de la raíz, agentes, skills y plantillas), las carpetas y el `.gitignore`, que ve los subagentes que le toca lanzar, qué herramienta tiene para enviar mensajes a otras sesiones, y en qué estado está el proyecto. `./sdd upgrade <zip>` actualiza el kit de un proyecto en marcha desde el zip de una versión nueva (sección 4.3) |
| `quality.yml` | Fichero de configuración de la calidad del código: umbrales y linter del proyecto (sección 6.11) |
| `templates/` | En `proyecto/templates/`. Plantillas de `increment.md`, `validate.md` y `result.md` |
| `sdd.yml` | Configuración del proyecto: tamaño del panel por defecto, cada cuántos incrementos se hacen las revisiones de alineamiento y qué va por teléfono y qué por correo (secciones 6.4, 6.12 y 4.7) |
| `TUTORIAL.html` | En la raíz de `proyecto/`. Tutorial de uso interactivo, para que alguien que no conoce el método pueda usarlo. Se abre en el navegador |
| `METHODOLOGY.md` | En la raíz de `proyecto/`. Copia de este documento de metodología: el documento completo. El README es su resumen práctico; siempre se puede leer el documento entero |

### 2.3 Del producto (`specs/`)

| Fichero | Qué es | Lo escribe |
|---|---|---|
| `scope.md` | Qué se va a hacer | PM, con el Humano, al empezar el proyecto |
| `architecture.md` | Cómo se va a hacer | Arquitecto, con el Humano, al empezar el proyecto; lo actualiza tras cada iteración con el Analista |
| `roadmap.md` | Cuándo se va a hacer: el plan de trabajo | PM en exclusiva. El Director no escribe en él: le pide al PM los cambios de estado |
| `decisions.md` | Registro de decisiones del proyecto | Director, que añade tal cual la entrada que le pasa quien decide |
| `debt.md` | Deuda: los hallazgos de severidad media, para revisarlos después | Director, al cerrar cada incremento, copiando tal cual los hallazgos medios de `result.md`. Lo revisa después el PM con el Humano |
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
| `backlog.md` | Acciones del Operador en producción: las hechas y las pendientes | Operador |
| `NNN-nombre/` | Carpeta por cada entrada del backlog que requiera guardar algo, como un fichero de configuración o un log | Operador |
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
| **Director** | Sesión permanente. Solo coordina: no revisa contenido. Es el punto único de paso: recibe los documentos, coordina las revisiones, elige los roles de cada incremento, conduce las pasadas del panel y enruta las desviaciones y los avisos de operación. Crea `result.md` al abrir el incremento y anota en él cada paso de coordinación. No escribe en `roadmap.md`: los cambios de estado se los pide al PM. Escribe `decisions.md`, `debt.md` y el índice `findings.md`. Prioriza los bugs con ayuda del Humano |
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
| **Analista** | Lo crea el Humano manualmente. Escribe `increment.md` y `design.md`, y los entrega al Director |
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
| **Release manager** | Se encarga de los commits, los push, en qué rama se hace y de desplegar. Desplegar y revertir requieren aprobación del Humano, sin excepciones. Etiqueta en git cada versión que sube a producción. Hace el commit de los cambios de configuración que aplica el Operador |
| **Operador** | Sesión independiente, que no se crea por incremento. Administrador y soporte de nivel 1 y 2: observa producción, hace troubleshooting y reporta al Director lo que requiere reparación (nivel 3). Si no hay Director disponible, avisa al Humano. Cambia configuración en producción. Mantiene `backlog.md` |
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
| Revisiones de alineamiento | Dos skills en `.claude/skills/`: `design-alignment` (Arquitecto) y `scope-alignment` (PM) |
| Rol que conversa con el Humano | Sesión que abre el Humano con el rol cargado: `./sdd <role>`, que ejecuta `claude --agent <role>` desde `proyecto/` |
| Rol que trabaja solo | Subagente lanzado por el Director |
| Comunicación entre sesiones | Dos canales: teléfono (síncrono) y correo (asíncrono). Sección 4.7 |

### 4.2 Sesiones y subagentes

| Modo | Roles |
|---|---|
| Sesión permanente | Director, PM, Arquitecto, Operador |
| Sesión que crea el Humano cuando hace falta | Analista, Investigador |
| Subagente lanzado por el Director | Implementador, QA, revisores del panel, Documentador, Revisor de investigación, Soporte, Release manager |

- Siempre hay un Director.
- **Modelo de cada rol.** Más capaz donde un error cuesta caro o hay que juzgar; más barato donde el trabajo es mecánico. Va fijado en el fichero de cada agente con el campo `model`, que vale tanto para las sesiones como para los subagentes. Al lanzar subagentes, el Director no indica modelo, porque el que indique prevalece sobre el del fichero.

| Modelo | Roles |
|---|---|
| Fable | PM, Arquitecto, Analista, Investigador |
| Opus | Director, Operador, Implementador, QA, revisores del panel (spec, bugs, código, rendimiento y seguridad), Revisor de investigación |
| Sonnet | Documentador, Soporte, Release manager |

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
- El desgaste de las sesiones de PM y Arquitecto se minimiza por el trabajo de los Analistas.

**Actualizar a una versión nueva de la metodología.** Una sesión abierta sigue con las instrucciones con las que arrancó, así que hay que rotarla. El Director lo coordina con el skill `update`, que el Humano invoca con `/update`:

1. Antes, el Humano actualiza el kit con `./sdd upgrade <zip>`.
2. El Director comprueba que es un punto limpio, sin incremento a medias.
3. Llama por teléfono a cada sesión abierta para que rote y deje su `rotN.md`.
4. Espera a que todas confirmen.
5. Dice al Humano qué sesiones tiene que volver a abrir con `./sdd <rol>`.

El Director coordina la rotación y rota el último. El mensaje que manda por teléfono lleva la etiqueta `[update]`. Si una sesión no está abierta, la anota como "no abierta" y sigue. Los subagentes no se rotan. Las sesiones las vuelve a abrir el Humano (ver sección 7, punto 5).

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
| `proyecto/production/` | Donde se despliega. Queda fuera del repositorio git | Operador; el Release manager solo para desplegar |
| `proyecto/specs/` | Las specs. Son una sola, sin copias | Cada rol escribe ahí los documentos que le corresponden |

- **Desplegar** es llevar una versión etiquetada a `production/`.
- **Revertir** es volver a la etiqueta anterior en `production/`.
- Cada rol tiene solo las herramientas que necesita, y sus instrucciones limitan el resto (sección 4.5). Es protección razonable, no absoluta.

### 4.5 Permisos

**Acciones con un único dueño**

| Acción | Único rol que puede hacerla | Carpeta |
|---|---|---|
| Modificar el código del producto | Implementador | `dev/` |
| Escribir y modificar las pruebas | QA | `dev/` |
| Commit, push y etiquetas en git | Release manager | `dev/` |
| Desplegar y revertir, con aprobación del Humano | Release manager | `production/` |
| Observar, diagnosticar y cambiar configuración | Operador | `production/` |
| Lanzar subagentes | Director | No aplica |

- El Implementador puede compilar y lanzar las pruebas existentes para comprobar su trabajo, pero no las escribe ni las modifica.
- El Revisor de código puede ejecutar código, para pasar la comprobación automática de calidad.
- El Director puede ejecutar comandos solo para eliminar las specs de un incremento abortado (sección 6.13). Lo limita su instrucción, igual que al resto de roles; no hay control adicional.
- Arquitecto y Analista solo leen el código; no lo ejecutan. Si necesitan probar algo, piden una investigación.
- **No se usan reglas de permisos en `settings.json`.** Valen igual para todas las sesiones y subagentes del proyecto y no se pueden poner por rol, que es lo que hace falta. Lo que se limita por rol va en el fichero de cada agente (las herramientas que tiene); el resto lo limitan sus instrucciones.

**Qué escribe cada rol**

| Rol | Escribe |
|---|---|
| Director | `decisions.md`, `debt.md`, `findings.md`, su parte de `result.md`, el correo de las sesiones (`specs/inbox/`) y la lista de canales de `sdd.yml`. Elimina las specs de un incremento abortado |
| PM | `scope.md`, `roadmap.md`, incluido el estado de cada incremento, y `specs/alignment/NN-pm.md` |
| Arquitecto | `architecture.md`, `specs/alignment/NN-architect.md` y el linter en `quality.yml` |
| Analista | `increment.md`, `design.md` |
| Implementador | Código, y su parte de `result.md` |
| QA | `validate.md`, pruebas, y su parte de `result.md` |
| Revisores del panel | Solo su parte de `result.md` |
| Documentador | `architecture_summary.html`, `user_guide.md` |
| Investigador | Su carpeta en `research/`; puede ejecutar código para sus artefactos |
| Revisor de investigación | `review.md` |
| Operador | `backlog.md` y sus carpetas de adjuntos |
| Soporte | `bugs.md` |
| Release manager | Nada en documentos; solo git y despliegue |

Todos pueden leer todo, y todos escriben su `rotN.md` cuando se les rota.

### 4.6 Qué lee cada rol al arrancar

`CLAUDE.md` lo reciben todos. Además:

| Rol | Lee |
|---|---|
| PM | Al inicio, nada: conversa con el Humano. Para revisar: `scope.md` y el documento a revisar |
| Arquitecto | `scope.md`. Para revisar: `architecture.md` y `design.md` |
| Director | `roadmap.md`, el `result.md` del incremento en curso, lo pendiente de `backlog.md` y `sdd.yml` |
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
| Operador | `architecture.md`, `backlog.md` y `bugs.md` |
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
- **Antes de cerrar un incremento,** el Director mira qué sesiones están vivas y llama a las que están involucradas en él para que lean su correo y le confirmen que están ok. Hay roles, como el Operador, que no están necesariamente involucrados en el incremento: a esos no los llama. Involucradas son las sesiones que han participado: normalmente PM, Arquitecto y Analista; el Operador y el Investigador, solo si han participado. La llamada va al principio del cierre, antes del Documentador y del commit. El Director no sigue hasta que contesten todas las que están vivas; a las que no lo están no las espera. Si alguna no está ok, se trata antes de cerrar.
- **Qué va por cada canal lo decide el Humano, y queda guardado.** La regla anterior es el punto de partida. Está escrita como una lista por motivo en `sdd.yml` (`channels`). El Humano le dice al Director un cambio ("las desviaciones, por correo"), el Director lo guarda en `sdd.yml` y vale desde ese momento, también en las sesiones siguientes. Para reutilizarlo en otro proyecto se copia esa lista.
- **Para aprender con el uso,** el Director anota en `result.md` el canal y el motivo de cada comunicación con una sesión, y en cada revisión de alineamiento da al Humano un recuento de llamadas y correos por sesión y motivo. El Director no cambia ningún canal por su cuenta.
- **Formato de una entrada de correo:** etiqueta con el incremento y el paso, fecha, qué se pide y dónde responder. Al leer el correo, la sesión dice primero al Humano qué le piden y después lo atiende.
- **El correo sin leer** de cada rol está en `specs/inbox/<role>.md`. Solo contiene lo pendiente, para no cargar el contexto de la sesión.
- **El correo leído no se guarda,** para no almacenar demasiado: la sesión borra cada entrada al atenderla. Lo que se pidió y se respondió queda en el `result.md` del incremento, donde el Director anota cada paso de coordinación.
- **Las llamadas por teléfono no se guardan** en ningún fichero.
- **Para que una sesión lea su correo,** el Humano se lo pide con la orden `/mail`.
- **Las sesiones contestan al Director siempre por teléfono.** Lo normal es leer el correo y contestar; no hay excepción para lo que no se puede atender: la sesión contesta igualmente, con el motivo, y borra la entrada.

## 5. Flujo

### Fase 0. Arranque

1. El **Humano** descomprime el kit en la carpeta del proyecto y abre la sesión del PM. Se hace desde la terminal, cambiando la ruta y la versión del zip:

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

5. El **Director** abre el incremento: crea `result.md` y pide al **PM** que lo marque en curso en `roadmap.md`.
6. El **Humano** crea el **Analista**, que escribe `increment.md` y `design.md`.
7. El **Analista** los entrega al **Director**, que pide la revisión de `increment.md` al **PM** y la de `design.md` al **Arquitecto**.
8. El **Arquitecto** actualiza `architecture.md` tras la iteración con el Analista.
9. El **QA** escribe `validate.md`; el **Director** pide su revisión al **PM**.
10. Si PM o Arquitecto proponen cambios o rechazan un documento, preguntan al Humano: lo hablan con el Director y con él y se decide qué hacer. No se genera fichero propio; si sale una decisión, se anota en `decisions.md`.
11. Si no proponen cambios, el **Release manager** hace el **commit de las specs** del incremento, y el **Director** elige los roles y lanza al Implementador directamente.

**Implementación y verificación**

12. El **Implementador** implementa y avisa de las desviaciones al **Director**, que avisa al **PM** o al **Arquitecto** según la causa.
13. El **QA** revisa lo construido, implementa las pruebas y las ejecuta.
14. El **panel** elegido revisa en secuencia. Cuando una pasada encuentra algo alto, el Implementador lo corrige, el QA relanza las pruebas y se hace una pasada más de ese tipo (sección 6.4).

**Cierre**

15. Antes de cerrar, el **Director** mira qué sesiones están vivas y llama por teléfono a las involucradas en el incremento para que lean su correo y le confirmen que están ok. El **PM** marca el incremento como cerrado en `roadmap.md`.
16. El **Documentador** actualiza `architecture_summary.html` y `user_guide.md`.
17. El **Release manager** hace el **commit de la implementación** y el push, sin aprobación previa; el **Director** envía al Humano un aviso breve.
18. El **Director** copia los hallazgos medios a `debt.md`.

### Fase 3. Entrega

19. Tras cada incremento, el **Release manager** propone el despliegue. Con la aprobación del Humano, lleva la versión a `production/` y la etiqueta en git. Un incremento, una versión.

### Fase 4. Operación y mejora

20. El **Operador** observa producción y atiende los niveles 1 y 2, anotando en `backlog.md`.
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
| Revisiones de PM y Arquitecto | Le preguntan solo si proponen cambios o rechazan |
| Investigación | Da permiso para empezar y decide sobre el veredicto |
| Desviación que cambia alcance o arquitectura | Aprueba |
| Pasadas del panel que exceden el mínimo | Ve lo encontrado y autoriza cada pasada adicional. Puede autorizar por adelantado, para un incremento, que se repita hasta subsanar todo |
| Corrección que añade componentes o abstracciones nuevas | Se le escala |
| Commit y push | No aprueba; recibe un aviso breve |
| Trabajar en una rama por incremento | Aprueba |
| Priorización de bugs | Ayuda al Director |
| Desplegar y revertir | Aprueba siempre, sin excepción |
| Revisión de `debt.md` | La hace con el PM |
| Tamaño del panel de un incremento | Puede fijarlo al abrirlo; manda sobre lo demás |
| Diferencias de las revisiones de alineamiento | Decide qué hacer |
| Abortar un incremento | Lo pide él y confirma qué se pierde |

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

### 6.8 Git y despliegue

- **Repositorio:** abarca `proyecto/` excluyendo `production/`, mediante `.gitignore`.
- **Ramas:** una sola rama habitualmente. Una rama por incremento solo si se ve necesario, con aprobación del Humano.
- **Dos commits por incremento:** uno al especificar, cuando `increment.md`, `design.md` y `validate.md` están aprobados y antes de implementar; y otro al implementar, al cerrar el incremento.
- **Dos commits más:** uno de las specs de la definición (`scope.md`, `architecture.md` y `roadmap.md`) al terminar la fase 1, que lanza el Director la primera vez que arranca; y uno al final de un aborto, porque las specs del incremento ya tienen commit y hay que registrar que se eliminan.
- **Estado en `roadmap.md`:** el Director pide al PM "en curso" en la misma llamada en la que le pide revisar `increment.md`, y "cerrado" en la llamada de confirmación antes de cerrar. Así no hay llamadas nuevas y el estado entra en el commit siguiente.
- Se despliega tras cada incremento, y toda versión que se sube a producción se etiqueta en git.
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
- **El script:** compara con el último commit, que es el de las specs del incremento: todo el código cambiado desde ahí es del incremento. Un bloque cuenta como duplicado a partir de 70 tokens (`duplicate_min_tokens`). El Revisor de código numera sus hallazgos C-01, C-02…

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
- **No es un rollback:** el código del incremento en vuelo aún no tiene commit, así que lo que se hace es descartar los cambios.
- **Antes de descartar nada,** el Director confirma con el Humano qué se va a perder, porque descartar cambios sin commit no se puede deshacer.

| Paso | Quién |
|---|---|
| Descartar el código del incremento en `dev/` | Release manager |
| Eliminar las specs del incremento (`increment.md`, `design.md` y `validate.md`) | Director |
| Marcar el incremento como abortado en `roadmap.md` | PM |
| Modificar `architecture.md` | Arquitecto |
| Anotar el aborto en `result.md` | Director |
| Commit del aborto: las specs eliminadas y los cambios de `roadmap.md` y `architecture.md` | Release manager |

- **`result.md` se conserva,** como registro del aborto; la carpeta del incremento queda solo con él.

## 7. Propuestas y dudas de Claude sin confirmar por el Humano

No deben darse por decididas.

1. **Revisor de código: lo que está sin comprobar.**
   - Los umbrales salen de un resumen de un PDF de CISQ de 2019; la norma ISO no se ha leído.
   - Que el detector de duplicados de `lizard` dé un porcentaje comparable al umbral de CISQ.
   - El script está probado solo con un proyecto de ejemplo en Python: detecta parámetros de más y bloques duplicados, y distingue código nuevo de código anterior. No está probado con el linter ni con otros lenguajes.
2. **`./sdd upgrade`: lo que está sin probar.** Probado solo en Linux, actualizando un proyecto con el kit v0.42; sin probar en macOS.
3. **`/update`: lo que está sin verificar.** Que los subagentes carguen la versión nueva la próxima vez que se lanzan (por eso no se rotan), y que una llamada por teléfono baste para que otra sesión ejecute su rotación.
4. **Modelos: lo que está sin verificar.** A qué versión concreta apunta cada alias (`fable`, `opus`, `sonnet`), y si las salvaguardas de ciberseguridad de Fable frenarían revisiones de seguridad (por eso el Revisor de seguridad usa Opus).
5. **Que el Director arranque al resto de roles.** El Humano quiere que el Director, al arrancar, lance las demás sesiones y que se puedan buscar desde VS Code. Según la documentación de Claude Code, una sesión se puede lanzar en segundo plano con su rol y su nombre (`claude --agent pm --bg --name pm "…"`), y el Director ya puede ejecutar comandos. Sin comprobar: que funcione lanzado por el Director, y que esas sesiones se puedan abrir y usar desde VS Code y no solo desde el terminal (`claude agents`). Hay una prueba pendiente, que el Humano ha dejado para después.
6. **Sin comprobar, de la v0.65:** cómo mira el Director qué sesiones están vivas; y cómo se activa el control remoto al abrir una sesión, que el script `sdd` no hace.
7. **Canales en `sdd.yml`: detalles elegidos por Claude.** Que la lista vaya en `sdd.yml` y se llame `channels`; los doce motivos con los que viene y el canal de cada uno (`revision_documento`, `estado_roadmap`, `desviacion`, `confirmacion_cierre`, `alineamiento`, `aborto`, `actualizacion` y `urgente_produccion`, por teléfono; `aviso`, `mejora`, `investigacion` y `deuda`, por correo); que un motivo que no esté en la lista vaya por correo salvo que un incremento esté parado; y que el recuento se dé con cada revisión de alineamiento.
8. **`TUTORIAL.html`: lo que ha elegido Claude.**
   - **Nombre y sitio:** `TUTORIAL.html`, en la raíz del kit; `./sdd upgrade` lo sustituye como al resto de piezas.
   - **Formato:** un solo fichero sin dependencias ni conexión, en español, con modo claro y oscuro. Recuerda en el navegador por dónde vas.
   - **Contenido, en nueve capítulos:** la idea, instalar (genera las órdenes con tus rutas), definir el proyecto, un incremento en 12 pasos (quién actúa y qué te toca), los roles, cuándo decides, "¿qué hago si…?" (14 situaciones con buscador), chuleta y cinco preguntas de comprobación.
   - **Frases que no están decididas:** que el incremento se abre diciéndoselo al Director, y la duración ("20 minutos"), que es una estimación.
   - **Mantenimiento:** su contenido está escrito a mano a partir de este documento; no se genera solo, así que hay que actualizarlo cuando cambie la metodología.
   - **Probado:** en Chrome, sin errores; sin probar en Safari.
9. **Punto débil que sigue abierto.** El Director añade entradas al correo de una sesión (`specs/inbox/<role>.md`) mientras esa sesión las borra: si coinciden, una escritura puede pisar a la otra.

## 8. Por hacer

Están redactados en borrador `CLAUDE.md`, los 17 agentes, los ocho skills, `quality.yml`, `sdd.yml`, las tres plantillas, `README.md` y `TUTORIAL.html` (kit v0.67). Ninguno está revisado por el Humano ni probado en Claude Code.

1. Revisar con el Humano los borradores del kit.
2. Hacer la prueba de lanzar una sesión en segundo plano y abrirla desde VS Code (sección 7, punto 5).
3. Probar la metodología en un proyecto real.
