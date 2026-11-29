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

### Roles elegidos

<!-- El QA interviene siempre. El revisor de rendimiento, solo si hay un requisito de rendimiento y algo que medir. -->

| Rol | Interviene | Motivo |
|---|---|---|
| QA | Sí | Interviene siempre |
| Revisor de spec | <Sí / No> | <...> |
| Revisor de bugs | <Sí / No> | <...> |
| Revisor de rendimiento | <Sí / No> | <...> |
| Revisor de seguridad | <Sí / No> | <...> |

### Registro de coordinación

<!-- Un paso por línea, según ocurre. Qué se pidió, a quién, y qué respondió. -->

| Fecha | Paso |
|---|---|
| <AAAA-MM-DD> | Incremento abierto. Marcado en curso en roadmap.md |
| <AAAA-MM-DD> | <...> |

### Pasadas del panel

<!--
Mínimo de pasadas por tipo: spec 1, bugs 3, rendimiento 1, seguridad 1.
Si una pasada encuentra algo alto: corrige el Implementador, el QA relanza las pruebas y se hace una pasada más de ese tipo.
Las pasadas que exceden el mínimo las autoriza el Humano.
-->

Modo desatendido para este incremento: <Sí / No>

| Tipo | Pasada | Hallazgos altos | Excede el mínimo | Autorizada por el Humano |
|---|---|---|---|---|
| Spec | 1 | <n> | No | No aplica |
| Bugs | 1 | <n> | No | No aplica |
| Bugs | 2 | <n> | No | No aplica |
| Bugs | 3 | <n> | No | No aplica |
| <...> | <...> | <n> | <Sí / No> | <Sí / No aplica> |

### Cierre

- Hallazgos medios copiados a `specs/debt.md`: <Sí / No hay>
- Commit y push hechos por el Release manager: <Sí>
- Aviso enviado al Humano: <Sí>
- Incremento marcado como cerrado en `roadmap.md`: <Sí>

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
Formato de hallazgos, común a los cuatro revisores:
- Identificador: S-01 (spec), B-01 (bugs), P-01 (rendimiento), X-01 (seguridad). No se reutiliza ni se renumera.
- Severidad: Alta, Media o Baja.
- Prueba: obligatoria si es Alta. El requisito que incumple o un caso concreto que falla, con fichero y línea.
  Si no se puede mostrar, el hallazgo es Media.
- Lo que sobra (código o funcionalidad que la especificación no pide) es Alta.
-->

### Pasada 1

| Hallazgo | Severidad | Qué pasa | Prueba |
|---|---|---|---|
| S-01 | <Alta / Media / Baja> | <...> | <R-01, fichero:línea> |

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
