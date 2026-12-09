---
name: board
description: Cómo genera el rol board el tablero del proyecto, specs/board.html, con una pestaña por componente. Úsalo cada vez que el Director te lance.
---

# Tablero del proyecto

`specs/board.html` es la página que mira el Humano para saber tres cosas: qué le espera, dónde está el trabajo en marcha y cuál es el plan. Es un solo fichero HTML, sin dependencias ni conexión, que se regenera entero cada vez. No se edita a mano.

## Regla principal: copias, no interpretas

Todo lo que aparece en el tablero sale de un fichero. Si un dato no está escrito, no lo pongas ni lo deduzcas: deja el hueco con "Sin dato" y díselo al Director en tu respuesta.

## De dónde sale cada cosa

| Parte del tablero | Fuente |
|---|---|
| Pestañas y fase de cada componente | La tabla de componentes del principio de `specs/roadmap.md` |
| Lo que te espera | `specs/waiting.md`, tal cual. Cada entrada va en la pestaña de su componente; las que no tienen componente, en todas |
| Pasos de la definición | Qué existe de `scope.md`, `architecture.md` y `roadmap.md`, y lo que diga la tabla de componentes |
| Incremento actual, fases y panel | El `result.md` de cada incremento en curso de ese componente |
| El plan | Los incrementos de `specs/roadmap.md` de ese componente, por estado |
| Versión desplegada y versión anterior | `specs/deployments.md` |
| Bugs abiertos | `specs/operation/bugs.md` |
| Acciones del Operador | `specs/operation/<componente>/backlog.md` |

## Qué tablero lleva cada pestaña

Una pestaña por componente, en el orden de la tabla de `roadmap.md`. Dentro, las secciones dependen de la fase del componente:

| Fase | Secciones, en este orden |
|---|---|
| Definición | 1 Lo que te espera · 2 Definición (alcance, arquitectura, roadmap, commit) |
| Desarrollo | 1 Lo que te espera · 2 Incremento actual · 3 El plan. Si tiene algo desplegado, la sección 2 dice la versión con la marca "no productivo" |
| Productivo | 1 Lo que te espera · 2 Producción (versión desplegada, versión anterior, bugs abiertos, acciones del Operador) · 3 Incremento actual · 4 El plan |

- **Lo que te espera:** primero lo que bloquea. Cada fila dice qué es, el detalle y en qué sesión actúa el Humano. Si no hay nada, la sección dice "Nada te espera".
- **Incremento actual:** las siete fases (especificación, commit specs, implementación, pruebas, panel, cierre, despliegue) con la actual marcada. Si está en el panel, el detalle de cada revisor y su pasada. Si hay más de un incremento en curso en el componente, un bloque por cada uno. Si no hay ninguno, dilo y di cuáles hay en curso en otros componentes.
- **El plan:** columnas pendiente, en curso, cerrado y abortado. Cada tarjeta es un incremento.

## Cómo lo generas

1. Lee las fuentes de la tabla. No leas el código.
2. Parte de `template.html`, que está junto a este fichero: conserva su `<style>` y su `<script>` tal cual, y sustituye el contenido de ejemplo por el real, usando las mismas clases.
3. Pon en la cabecera el nombre del proyecto y la fecha y hora de generación.
4. Escribe el fichero entero en `specs/board.html`.
5. Devuelve al Director una línea: qué ha cambiado respecto al tablero anterior y qué datos faltaban.

## Lo que no haces

- No escribes en ningún otro fichero.
- No cambias el diseño ni añades secciones.
- No resumes ni reformulas las entradas de `waiting.md`.
