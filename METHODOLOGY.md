# Metodología SDD multi-agente: roles, flujo y documentos

Versión 0.28 · 29 nov 2026

**Cómo leer este documento:** las secciones 1 a 6 recogen solo lo decidido o confirmado por el Humano. Lo que es propuesta o duda de Claude sin confirmar va en la sección 7. Lo que queda por hacer está en la sección 8.

## 1. Objetivo y alcance

- **Objetivo:** poder arrancar proyectos desde cero con esta metodología.
- **Alcance:** solo proyectos de desarrollo. Incluye la fase posterior al primer despliegue: operación y mejora.
- **Unidad de trabajo: el incremento (sprint).** Normalmente una feature, o varias simples: un grupo coherente de funcionalidad que se puede implementar de una vez. Los incrementos van en serie.
- **Herramienta:** Claude Code.
- **Idioma:** español en el contenido (`CLAUDE.md`, ficheros de agente, documentos y reportes). Nombres de fichero, carpeta y rol, en inglés.
- **Cómo se arranca un proyecto:** se copia el kit (`CLAUDE.md`, `README.md`, una copia de este documento de metodología, `.claude/agents/` y `.claude/skills/`), que es fijo e igual en todos los proyectos, y se abre la sesión del PM. Lo específico del proyecto (`scope.md`, `architecture.md`) se crea con el PM y el Arquitecto al empezar.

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
├── sdd                  script que abre las sesiones
├── .gitignore           excluye production/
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
    └── rotation/
        └── <role>/
            └── rotN.md
```

El historial de versiones no tiene fichero: vive en git, mediante etiquetas.

### 2.2 Fijos, iguales en todos los proyectos

| Fichero | Qué es |
|---|---|
| `CLAUDE.md` | La constitución: solo metodología. Estructura de carpetas y qué es cada documento, reglas generales, y dónde encontrar lo específico del proyecto. Migrarlo a `AGENTS.md` es trivial |
| `.claude/agents/<role>.md` | Las instrucciones de cada rol |
| `.claude/skills/` | Tres skills. **Reporte** (`pyramid-report`): reporte al Humano con el método de la pirámide (Minto); es un skill, y no una regla de `CLAUDE.md`, para poder reutilizarlo. Refuerza además que las contestaciones sean honestas y que el rol intente entender la posición del interlocutor en lugar de justificar la propia. Lo cargan las seis sesiones, que son las que hablan con el Humano: Director, PM, Arquitecto, Operador, Analista e Investigador. **Rotación:** un único skill, común a todos los roles, con el procedimiento de rotación y un apartado por rol que dice qué significa, para ese rol, cerrar lo que tiene a medias. **Resumen visual** (`architecture-summary`): cómo genera el Documentador `architecture_summary.html`; el resultado es visual, en HTML, y sencillo de procesar |
| `README.md` | En `proyecto/`, junto a `CLAUDE.md`. Resumen práctico para cualquiera que vaya a usar la metodología, para que sepa cómo empezar. Contiene: qué es la metodología, en un párrafo; qué copiar para arrancar un proyecto; qué sesiones abrir, en qué orden y con qué comando; qué roles lanza el Director por su cuenta; cómo preparar las carpetas `dev/`, `production/` y `specs/`; en qué momentos se pide aprobación al Humano; y cómo rotar una sesión |
| `sdd` | Script de arranque de las sesiones. `./sdd <rol>` abre la sesión de ese rol, siempre desde `proyecto/`; si el rol viene de una rotación, arranca la sesión pidiéndole que lea el último `rotN.md` y siga su prompt. `./sdd check` abre el Director con un prompt para que compruebe que el kit está completo y lo reporte, sin arreglar nada |
| `METHODOLOGY.md` | Copia de este documento de metodología: el documento completo. El README es su resumen práctico; siempre se puede leer el documento entero |

### 2.3 Del producto (`specs/`)

| Fichero | Qué es | Lo escribe |
|---|---|---|
| `scope.md` | Qué se va a hacer | PM, con el Humano, al empezar el proyecto |
| `architecture.md` | Cómo se va a hacer | Arquitecto, con el Humano, al empezar el proyecto; lo actualiza tras cada iteración con el Analista |
| `roadmap.md` | Cuándo se va a hacer: el plan de trabajo | PM en exclusiva. El Director solo cambia el estado de un incremento |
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
| **Director** | Sesión permanente. Solo coordina: no revisa contenido. Es el punto único de paso: recibe los documentos, coordina las revisiones, elige los roles de cada incremento, conduce las pasadas del panel y enruta las desviaciones y los avisos de operación. Crea `result.md` al abrir el incremento y anota en él cada paso de coordinación. En `roadmap.md` solo cambia el estado de un incremento. Escribe `decisions.md`, `debt.md` y el índice `findings.md`. Prioriza los bugs con ayuda del Humano |
| **PM** | Sesión principal, para conservar el contexto. Empieza conversando con el Humano. Escribe `scope.md` y maneja `roadmap.md` en exclusiva. Revisa `increment.md` y `validate.md` de cada incremento. Es la única puerta de entrada de las mejoras al roadmap. Revisa `debt.md` con el Humano |
| **Arquitecto** | Sesión principal, para conservar el contexto. Escribe y mantiene `architecture.md`. Revisa `design.md` de cada incremento |

### 3.2 Investigación

| Rol | Función |
|---|---|
| **Investigador** | Lo crea el Humano. Investiga en general, en cualquier momento, y valida lo que investiga (por ejemplo, una estrategia de inversión). Escribe `research.md` y guarda los artefactos asociados |
| **Revisor de investigación** | Revisa los hallazgos y la metodología leyéndolos; no vuelve a ejecutar los artefactos. Escribe su veredicto en `review.md`. Decide el Humano |

### 3.3 Desarrollo, por incremento

| Rol | Función |
|---|---|
| **Analista** | Lo crea el Humano manualmente. Escribe `increment.md` y `design.md`, y los entrega al Director |
| **Implementador** | Implementa, corrige los hallazgos altos y avisa de las desviaciones al Director |
| **QA** | Interviene siempre; va antes del panel. Antes de implementar, escribe `validate.md`. Antes de implementar las pruebas, revisa lo construido. Después las ejecuta, y las relanza tras cada corrección del Implementador |
| **Revisor de spec** | Elegible por el Director. Verifica contra la spec; marca también lo que sobra |
| **Revisor de bugs** | Elegible por el Director |
| **Revisor de rendimiento** | Elegible por el Director, solo si hay requisito y medición |
| **Revisor de seguridad** | Elegible por el Director |
| **Documentador** | Mantiene `architecture_summary.html` y `user_guide.md`. No avisa de divergencias entre lo construido y la arquitectura |

El panel revisa de forma secuencial y por tipo, en este orden: spec, bugs, rendimiento, seguridad (sección 6.4).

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
| Resumen visual de la arquitectura | Skill en `.claude/skills/`, que usa el Documentador |
| Rol que conversa con el Humano | Sesión que abre el Humano con el rol cargado: `./sdd <role>`, que ejecuta `claude --agent <role>` desde `proyecto/` |
| Rol que trabaja solo | Subagente lanzado por el Director |
| Comunicación entre sesiones | Mensajería entre sesiones |

### 4.2 Sesiones y subagentes

| Modo | Roles |
|---|---|
| Sesión permanente | Director, PM, Arquitecto, Operador |
| Sesión que crea el Humano cuando hace falta | Analista, Investigador |
| Subagente lanzado por el Director | Implementador, QA, revisores del panel, Documentador, Revisor de investigación, Soporte, Release manager |

- Siempre hay un Director.
- **Las revisiones** se piden a las sesiones de PM y Arquitecto por mensajería entre sesiones.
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

### 4.4 Desarrollo, despliegue y specs

Todo está en la misma máquina, en tres carpetas del proyecto:

| Carpeta | Qué es | Quién trabaja en ella |
|---|---|---|
| `proyecto/dev/` | Donde se escribe el desarrollo | Director y sus subagentes, PM, Arquitecto, Analista |
| `proyecto/production/` | Donde se despliega. Queda fuera del repositorio git | Operador; el Release manager solo para desplegar |
| `proyecto/specs/` | Las specs. Son una sola, sin copias | Cada rol escribe ahí los documentos que le corresponden |

- **Desplegar** es llevar una versión etiquetada a `production/`.
- **Revertir** es volver a la etiqueta anterior en `production/`.
- Los permisos de Claude Code limitan cada sesión a lo que le corresponde y refuerzan que nadie despliegue ni revierta sin aprobación del Humano. Es protección razonable, no absoluta.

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
- Arquitecto y Analista solo leen el código; no lo ejecutan. Si necesitan probar algo, piden una investigación.

**Qué escribe cada rol**

| Rol | Escribe |
|---|---|
| Director | `decisions.md`, `debt.md`, `findings.md`, su parte de `result.md`, el estado en `roadmap.md` |
| PM | `scope.md`, `roadmap.md` |
| Arquitecto | `architecture.md` |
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
| Director | `roadmap.md`, el `result.md` del incremento en curso y lo pendiente de `backlog.md` |
| Analista | `scope.md`, `architecture.md`, su entrada en `roadmap.md`, `decisions.md` y el código |
| Implementador | `increment.md`, `design.md`, `validate.md` y `architecture.md` |
| QA | Antes de implementar: `increment.md`. Después: `validate.md`, `design.md` y el código |
| Revisor de spec | `increment.md` y el código cambiado |
| Revisor de bugs | `design.md` y el código cambiado |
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

## 5. Flujo

### Fase 0. Arranque

1. El **Humano** copia el kit al proyecto (`CLAUDE.md`, `README.md`, la copia de este documento, `.claude/agents/` y `.claude/skills/`) y abre la sesión del PM.

### Fase 1. Definición

2. El **PM**, conversando con el Humano, escribe `scope.md`.
3. El **Arquitecto**, con el Humano, escribe `architecture.md`.
4. El **PM** escribe `roadmap.md`.

### Fase 2. Por cada incremento

**Antes de implementar**

5. El **Director** abre el incremento: crea `result.md` y lo marca en curso en `roadmap.md`.
6. El **Humano** crea el **Analista**, que escribe `increment.md` y `design.md`.
7. El **Analista** los entrega al **Director**, que pide la revisión de `increment.md` al **PM** y la de `design.md` al **Arquitecto**.
8. El **Arquitecto** actualiza `architecture.md` tras la iteración con el Analista.
9. El **QA** escribe `validate.md`; el **Director** pide su revisión al **PM**.
10. Si PM o Arquitecto proponen cambios o rechazan un documento, preguntan al Humano: lo hablan con el Director y con él y se decide qué hacer. No se genera fichero propio; si sale una decisión, se anota en `decisions.md`.
11. Si no proponen cambios, el **Director** elige los roles y lanza al Implementador directamente.

**Implementación y verificación**

12. El **Implementador** implementa y avisa de las desviaciones al **Director**, que avisa al **PM** o al **Arquitecto** según la causa.
13. El **QA** revisa lo construido, implementa las pruebas y las ejecuta.
14. El **panel** elegido revisa en secuencia. Cuando una pasada encuentra algo alto, el Implementador lo corrige, el QA relanza las pruebas y se hace una pasada más de ese tipo (sección 6.4).

**Cierre**

15. El **Documentador** actualiza `architecture_summary.html` y `user_guide.md`.
16. El **Release manager** hace commit y push, sin aprobación previa; el **Director** envía al Humano un aviso breve.
17. El **Director** copia los hallazgos medios a `debt.md` y marca el incremento cerrado en `roadmap.md`.

### Fase 3. Entrega

18. Tras cada incremento, el **Release manager** propone el despliegue. Con la aprobación del Humano, lleva la versión a `production/` y la etiqueta en git. Un incremento, una versión.

### Fase 4. Operación y mejora

19. El **Operador** observa producción y atiende los niveles 1 y 2, anotando en `backlog.md`.
20. La configuración que cambia el Operador en producción la lleva al repositorio el **Release manager**.
21. Los bugs de producción los abre el **Operador** o el **Director**. Los avisos van por el Director hacia **Soporte**, que los registra en `bugs.md`. Los tickets de nivel 2 quedan pendientes en `backlog.md` hasta que el Director los recoge. Si no hay Director disponible, el Operador avisa al Humano.
22. **Soporte** prepara la información para priorizar; el **Director**, con ayuda del Humano, prioriza.
23. Un nivel 3 abre un incremento normal (Fase 2), sin vía rápida.
24. Revertir un despliegue lo hace el **Release manager** con aprobación del Humano.
25. Las mejoras llegan al **PM**, que las añade a `roadmap.md` como incrementos nuevos (sección 6.9).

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

### 6.3 Escritura en `result.md` y elección de roles

- **Secciones fijas.** El Director crea el fichero con un apartado por rol. Cada rol escribe solo bajo el suyo.
- **Añadir, no reescribir.**
- **Respuesta corta al Director.** Cada rol escribe el detalle en el fichero y al Director le devuelve una línea.
- El QA interviene siempre. El Director elige el resto de roles; la elección y su motivo quedan escritos.
- El revisor de rendimiento solo interviene si hay un requisito y algo que medir.

### 6.4 Pasadas del panel y corrección

El bucle rota hasta que Implementador y panel están de acuerdo y no ven errores altos. Las revisiones son secuenciales y por tipo de revisor.

| Orden | Revisor | Pasadas mínimas |
|---|---|---|
| 1 | Spec | 1 |
| 2 | Bugs | 3 |
| 3 | Rendimiento | 1 |
| 4 | Seguridad | 1 |

- **Si una pasada encuentra algo alto,** el Implementador lo corrige, el QA relanza las pruebas y se hace una pasada más de ese tipo.
- **El mínimo se hace siempre,** sin pedir nada al Humano. Dentro del mínimo, la corrección la comprueba la pasada siguiente, ya prevista.
- **Las pasadas que exceden el mínimo las autoriza el Humano:** el Director le escala lo encontrado para que autorice esa pasada adicional.
- **Modo desatendido:** el Humano puede indicar que, en ese incremento, se repita hasta subsanar todo sin esperarle, por si no va a estar disponible.
- Solo la severidad alta bloquea.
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
| Cambios en `roadmap.md` distintos del estado | Director → PM |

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
- El commit se hace al cerrar el incremento.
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

## 7. Propuestas y dudas de Claude sin confirmar por el Humano

No deben darse por decididas.

1. **Nombres y ubicación de dos piezas del kit,** elegidos por Claude al preparar el kit: la copia de este documento es `METHODOLOGY.md`, en `proyecto/`; las plantillas están en `proyecto/templates/`.
2. **Detalles del script `sdd`,** elegidos por Claude: el nombre `sdd`; que dé nombre a cada sesión con el del rol; y la lista de comprobaciones del prompt de `./sdd check` (piezas del kit, carpetas, `.gitignore`, subagentes disponibles, herramienta de mensajería y estado del proyecto).
3. **Carpetas vacías en el kit.** El kit trae `dev/`, `production/` y `specs/` ya creadas, y un `.gitignore` que excluye `production/`.

## 8. Por hacer

Están redactados en borrador `CLAUDE.md`, los 16 agentes, los tres skills, las tres plantillas y `README.md`. Ninguno está revisado por el Humano ni probado.

1. Revisar con el Humano los borradores del kit.
2. Probar la metodología en un proyecto real.
