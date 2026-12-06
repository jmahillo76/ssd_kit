# Resultado del incremento <NN-nombre>

<!--
Plantilla de result.md. Lo crea el Director al abrir el incremento, con un apartado por rol.
Responde a: qué pasó de verdad. Es el único fichero de registro del incremento.

Reglas de escritura:
- Cada rol escribe solo en su apartado.
- Se añade; no se reescribe ni se toca lo de otros.
- El detalle va aquí. Al Director se le devuelve una sola línea.
- El Director elimina, al crear el fichero, los apartados de los revisores que no ha elegido.
-->

## Director

### Tamaño del panel

Tamaño: <Completo / Rápido>
De dónde sale: <sdd.yml / entrada en roadmap.md / lo indicó el Humano al abrir el incremento>

### Roles elegidos

<!-- El QA y el Revisor de código intervienen siempre. El revisor de rendimiento, solo si hay un requisito de rendimiento y algo que medir.
Con panel rápido solo intervienen el QA, el Revisor de código y el Revisor de bugs. -->

| Rol | Interviene | Motivo |
|---|---|---|
| QA | Sí | Interviene siempre |
| Revisor de spec | <Sí / No> | <...> |
| Revisor de código | Sí | Interviene siempre |
| Revisor de bugs | <Sí / No> | <...> |
| Revisor de rendimiento | <Sí / No> | <...> |
| Revisor de seguridad | <Sí / No> | <...> |

### Registro de coordinación

<!--
Un paso por línea, según ocurre. Qué se pidió, a quién, y qué respondió.
Canal: teléfono o correo, solo cuando el paso es una comunicación con una sesión; si no, "—".
Motivo: la clave de `channels` en sdd.yml (revision_documento, estado_roadmap, desviacion...).
-->

| Fecha | Paso | Canal | Motivo |
|---|---|---|---|
| <AAAA-MM-DD> | Incremento abierto | — | — |
| <AAAA-MM-DD> | Pedida al PM la revisión de increment.md | Teléfono | revision_documento |
| <AAAA-MM-DD> | Pedido al PM que lo marque en curso en roadmap.md | Teléfono | estado_roadmap |
| <AAAA-MM-DD> | Commit de las specs hecho por el Release manager | — | — |
| <AAAA-MM-DD> | <...> | <...> | <...> |

### Pasadas del panel

<!--
Mínimo de pasadas por tipo, con panel completo: spec 1, código 1, bugs 3, rendimiento 1, seguridad 1.
Con panel rápido: código 1, bugs 1.
Si una pasada encuentra algo alto: corrige el Implementador, el QA relanza las pruebas y se hace una pasada más de ese tipo.
Las pasadas que exceden el mínimo las autoriza el Humano.
-->

Modo desatendido para este incremento: <Sí / No>

| Tipo | Pasada | Hallazgos altos | Excede el mínimo | Autorizada por el Humano |
|---|---|---|---|---|
| Spec | 1 | <n> | No | No aplica |
| Código | 1 | <n> | No | No aplica |
| Bugs | 1 | <n> | No | No aplica |
| Bugs | 2 | <n> | No | No aplica |
| Bugs | 3 | <n> | No | No aplica |
| <...> | <...> | <n> | <Sí / No> | <Sí / No aplica> |

### Cierre

- Sesiones involucradas que han leído su correo y confirmado que están ok: <PM, Arquitecto, Analista…>
- Hallazgos medios copiados a `specs/debt.md`: <Sí / No hay>
- Sesiones no abiertas, a las que no se esperó: <Ninguna, o la lista>
- Commit de la implementación y push hechos por el Release manager: <Sí>
- Aviso enviado al Humano: <Sí>
- Incremento marcado como cerrado en `roadmap.md` por el PM: <Sí>
- Revisión de alineamiento: <No toca / Pedida al PM y al Arquitecto; qué contestaron>

### Aborto

<!-- Solo si el Humano aborta el incremento. result.md se conserva como registro. -->

- Lo pidió el Humano: <AAAA-MM-DD>
- Confirmó qué se perdía: <Sí>
- Código descartado por el Release manager: <lista de lo descartado en dev/>
- Specs del incremento eliminadas por el Director: <Sí>
- Marcado como abortado en `roadmap.md` por el PM: <Sí>
- `architecture.md` modificado por el Arquitecto: <Sí / No hacía falta>
- Commit del aborto hecho por el Release manager: <Sí>

## Implementador

### Qué se ha cambiado

<Qué se ha implementado y dónde.>

### Supuestos

<Supuestos tomados al implementar. Si no hay, se indica "Ninguno".>

### Desviaciones

<!-- Cada desviación respecto a increment.md, design.md o specs/architecture.md. De cada una se avisa al Director. -->

| Desviación | Respecto a | Motivo |
|---|---|---|
| <...> | <increment.md / design.md / architecture.md> | <...> |

### Correcciones

<!-- Una línea por cada hallazgo alto corregido. Se cita el hallazgo por su identificador. -->

| Hallazgo | Qué se ha corregido |
|---|---|
| <B-01> | <...> |

## QA

### Ejecución de las pruebas

<!-- Una fila por cada caso de validate.md, citado por su identificador. -->

| Caso | Requisito | Resultado | Nota |
|---|---|---|---|
| V-01 | R-01 | <Pasa / Falla> | <...> |
| V-02 | R-01 | <Pasa / Falla> | <...> |

### Reejecuciones tras cada corrección

<!-- Las pruebas se relanzan tras cada corrección del Implementador. -->

| Tras corregir | Casos que pasan | Casos que fallan |
|---|---|---|
| <B-01> | <n> | <Ninguno, o la lista de casos> |

## Revisor de spec

<!--
Formato de hallazgos, común a los cinco revisores:
- Identificador: S-01 (spec), B-01 (bugs), C-01 (código), P-01 (rendimiento), X-01 (seguridad). No se reutiliza ni se renumera.
- Severidad: Alta, Media o Baja.
- Prueba: obligatoria si es Alta. El requisito que incumple o un caso concreto que falla, con fichero y línea.
  Si no se puede mostrar, el hallazgo es Media.
- Lo que sobra (código o funcionalidad que la especificación no pide) es Alta.
-->

### Pasada 1

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| S-01 | <Alta / Media / Baja> | <...> | <R-01, fichero:línea> |

## Revisor de código

<!-- Cada hallazgo lleva su CWE. La prueba es la salida de la comprobación automática, o el CWE con fichero y línea. -->

### Pasada 1

#### Comprobación automática

<Resumen de la salida de check.py: ficheros revisados, defectos altos y medios.>

| Hallazgo | Severidad | CWE | Qué pasa | Prueba |
|---|---|---|---|---|
| C-01 | <Alta / Media> | <CWE-1064> | <...> | <fichero:línea; valor y umbral, o motivo> |

## Revisor de bugs

### Pasada 1

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| B-01 | <Alta / Media / Baja> | <...> | <Caso que falla, fichero:línea> |

### Pasada 2

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| <Sin hallazgos, o B-02...> | | | |

### Pasada 3

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| <Sin hallazgos, o B-03...> | | | |

## Revisor de rendimiento

### Pasada 1

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| P-01 | <Alta / Media / Baja> | <...> | <Requisito de rendimiento y medición obtenida> |

## Revisor de seguridad

### Pasada 1

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| X-01 | <Alta / Media / Baja> | <...> | <fichero:línea> |
