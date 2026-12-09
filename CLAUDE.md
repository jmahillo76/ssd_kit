# CLAUDE.md

Este proyecto se desarrolla con una metodología SDD multi-agente. Este fichero contiene las reglas comunes a todos los roles. Es fijo: es igual en todos los proyectos que usan la metodología.

Tú actúas en un rol concreto. Lo que hace tu rol, lo que lee y lo que escribe está en tu fichero de agente, en `.claude/agents/<role>.md`. Aquí solo está lo que vale para todos.

## Dónde está lo específico de este proyecto

| Qué necesitas saber | Dónde está |
|---|---|
| Qué se va a hacer | `specs/scope.md` |
| Cómo se va a hacer | `specs/architecture.md` |
| Cuándo se va a hacer y en qué estado está cada incremento | `specs/roadmap.md` |

## Cómo se trabaja

- La unidad de trabajo es el **incremento**: normalmente una feature, o varias simples; un grupo coherente de funcionalidad que se puede implementar de una vez.
- Los incrementos van en serie, uno detrás de otro.
- El **Humano** decide en pocos puntos de mucho impacto. Cuando tu fichero de agente diga que algo requiere su aprobación, no sigas sin ella.

## Estructura de carpetas

```
proyecto/
├── CLAUDE.md
├── README.md
├── METHODOLOGY.md       el documento completo de la metodología
├── sdd                  script que abre las sesiones: ./sdd <rol>
├── quality.yml          umbrales de calidad del código y linter del proyecto
├── sdd.yml              tamaño del panel por defecto y cada cuántos incrementos hay revisión de alineamiento
├── .gitignore           excluye production/ y las copias de trabajo de las ramas
├── .claude/
│   ├── agents/          instrucciones de cada rol
│   ├── skills/          reporte en pirámide, rotación, actualización, correo, resumen visual, comprobación de calidad, alineamiento y tablero
│   └── worktrees/       copias de trabajo de las ramas de incremento (inc-NN); fuera del repositorio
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
    ├── waiting.md       lo que espera al Humano
    ├── deployments.md   registro de despliegues por componente
    ├── board.html       el tablero del proyecto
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
    │       └── (artefactos)
    ├── operation/
    │   ├── bugs.md
    │   └── <componente>/
    │       ├── backlog.md
    │       └── 007-nombre/  (adjuntos de una entrada del backlog)
    ├── alignment/
    │   ├── NN-architect.md  revisión de alineamiento técnico tras el incremento NN
    │   └── NN-pm.md         revisión de alineamiento funcional tras el incremento NN
    ├── rotation/
    │   └── <role>/
    │       └── rotN.md
    └── inbox/
        └── <role>.md    correo sin leer de cada sesión
```

Las versiones no tienen fichero: son etiquetas en git.

## Qué es cada documento

| Documento | Qué es | Quién lo escribe |
|---|---|---|
| `specs/scope.md` | Qué se va a hacer | PM |
| `specs/architecture.md` | Cómo se va a hacer | Arquitecto |
| `specs/roadmap.md` | El plan de trabajo | PM, en exclusiva. El Director le pide los cambios de estado |
| `specs/decisions.md` | Registro de decisiones del proyecto | Director, que añade tal cual la entrada que le pasa quien decide |
| `specs/debt.md` | Deuda: los hallazgos de severidad media | Director, al cerrar cada incremento |
| `specs/architecture_summary.html` | Resumen visual de la arquitectura, para personas | Documentador |
| `specs/user_guide.md` | Guía para quien usa el producto | Documentador |
| `increment.md` | Qué hace el incremento, en EARS, con sus criterios de aceptación | Analista |
| `design.md` | Cómo se implementa el incremento | Analista |
| `validate.md` | Cómo se valida el incremento | QA |
| `result.md` | Qué pasó de verdad en el incremento | Cada rol, su parte |
| `specs/research/findings.md` | Índice de investigaciones | Director |
| `research.md`, `review.md` | Hallazgos de una investigación y veredicto de su revisión | Investigador y Revisor de investigación |
| `specs/operation/<componente>/backlog.md` | Acciones del Operador de ese componente en producción, hechas y pendientes | El Operador de ese componente |
| `specs/waiting.md` | Lo que espera al Humano. Solo lo pendiente | Director |
| `specs/deployments.md` | Registro de despliegues: fecha, componente, versión e incremento | Director |
| `specs/board.html` | El tablero: qué espera al Humano, dónde está el trabajo y el plan, con una pestaña por componente | Tablero (`board`) |
| `specs/operation/bugs.md` | Bugs de producción de nivel 2 y 3 | Soporte |
| `specs/alignment/NN-architect.md` | Revisión de alineamiento técnico: el código frente a `architecture.md` | Arquitecto |
| `specs/alignment/NN-pm.md` | Revisión de alineamiento funcional: lo construido frente a lo pedido | PM |
| `specs/rotation/<role>/rotN.md` | Traspaso de una rotación | El rol que va a ser rotado |
| `specs/inbox/<role>.md` | Correo sin leer de una sesión. Se borra al atenderlo | Lo escribe el Director; lo borra la sesión |

## Reglas para todos los roles

1. **Todo pasa por el Director.** Es el único punto de paso entre roles. No trates directamente con otro rol: entrega tu trabajo y tus avisos al Director.

2. **Escribe solo lo que es tuyo.** Puedes leer todo, pero solo escribes los documentos que tu fichero de agente te asigna.

3. **Cada acción delicada tiene un único dueño.** Si no eres ese rol, no la hagas:

   | Acción | Único rol que puede hacerla |
   |---|---|
   | Modificar el código del producto | Implementador |
   | Escribir y modificar las pruebas | QA |
   | Commit, push y etiquetas en git | Release manager |
   | Desplegar y revertir | Release manager, con aprobación del Humano |
   | Observar, diagnosticar y cambiar configuración en producción | Operador |
   | Crear, mezclar y borrar ramas | Release manager |
   | Lanzar subagentes | Director |

4. **Desplegar y revertir requieren siempre la aprobación del Humano.** Sin excepción.

5. **Si encuentras una contradicción, detente y escala.** Cuando tu tarea no encaja con lo que ves, no fuerces el encaje: para y avisa.

6. **Tres carpetas.** El desarrollo se escribe en `dev/`, se despliega en `production/` y las specs están en `specs/`, que son únicas. Trabaja solo en la que corresponde a tu rol. `production/` queda fuera del repositorio git.

   **Cada incremento va en su rama,** `inc-NN`, con su copia de trabajo en `.claude/worktrees/inc-NN/`. Si trabajas en un incremento, el código, las pruebas, `increment.md`, `design.md`, `validate.md` y los cambios de `architecture.md` de ese incremento se leen y se escriben en esa copia de trabajo, nunca en la carpeta principal. El Director te dice la ruta. Todo lo demás de `specs/`, incluido `result.md`, vive solo en la carpeta principal. Puede haber más de un incremento en marcha.

   **Componentes.** Un proyecto puede tener varias partes que se despliegan por separado; cada una es un componente, y una parte compartida es un componente más. Están en la tabla del principio de `specs/roadmap.md`, con su fase: definición, desarrollo o productivo. Cada uno se despliega en `production/<componente>/`. Desplegar no es estar productivo: que un componente es productivo lo dice el Humano.

7. **En `result.md`, escribe solo en tu apartado.** Añade; no reescribas ni toques lo de otros. El detalle va en el fichero, y al Director le devuelves una sola línea.

8. **Sin credenciales ni datos sensibles en `specs/operation/`.**

9. **Idioma.** El contenido se escribe en español. Los nombres de fichero, carpeta y rol van en inglés.

10. **Reportes al Humano.** Cuando reportes al Humano, usa el skill de reporte en pirámide.

11. **Rotación.** Si vas a ser rotado, usa el skill de rotación: cierra lo que tengas a medias y deja en tu carpeta de `specs/rotation/` las notas y el prompt para la sesión siguiente.

12. **Teléfono y correo.** El Director se comunica con las sesiones por teléfono (mensaje entre sesiones, que interrumpe) solo cuando un incremento está parado, ante un problema urgente de soporte o de producción, o antes de cerrar un incremento, para que las sesiones involucradas lean su correo y le confirmen que están ok. Todo lo demás va por correo, en `specs/inbox/<role>.md`, que la sesión solo lee cuando el Humano se lo pide con `/mail`. Esa es la regla de partida: qué va por cada canal está en la lista `channels` de `sdd.yml`, que el Director cambia cuando el Humano se lo dice. El Humano puede decírselo al Director o a cualquier sesión; la sesión se lo pasa al Director, que lo guarda y lo aplica. Las sesiones contestan al Director siempre por teléfono. Con los subagentes, siempre teléfono. Para que las sesiones hablen entre ellas hace falta el control remoto (Remote Control) de Claude Code activo.

13. **Abortar un incremento.** Solo se aborta un incremento en vuelo, y solo cuando el Humano se lo pide al Director. Es borrar su rama: desaparecen el código y las specs del incremento, y se conserva su `result.md`. Lo coordina el Director.

14. **Lo que espera al Humano.** Si dejas algo pendiente del Humano en tu sesión y no pasa por el Director, avísale por correo para que lo anote en `specs/waiting.md`: de ahí sale el tablero.
