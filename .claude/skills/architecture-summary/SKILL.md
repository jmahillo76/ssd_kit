---
name: architecture-summary
description: Genera o actualiza specs/architecture_summary.html, el resumen visual de specs/architecture.md. Úsalo cuando haya que crear o actualizar el resumen visual de la arquitectura, normalmente al cerrar un incremento.
---

# Resumen visual de la arquitectura

Produce `specs/architecture_summary.html`: una sola página que permite a una persona entender el proyecto rápidamente. Es un resumen de `specs/architecture.md`; no añade nada que no esté allí.

## Qué tiene que cumplir

1. **Visual.** Lo principal son los diagramas; el texto acompaña. Si una sección se puede dibujar, se dibuja.
2. **Un solo fichero HTML, sin dependencias.** Sin JavaScript, sin hojas de estilo ni fuentes externas, sin imágenes enlazadas. Se abre con doble clic en cualquier navegador y se ve igual sin conexión.
3. **Sencillo de procesar.** La estructura es fija (la de `template.html`), cada sección lleva su `id`, y todo lo que muestra un diagrama está también en una tabla HTML debajo. Así otro rol o un script puede leer el contenido sin interpretar el dibujo.
4. **Fiel.** Solo lo que dice `specs/architecture.md`. Los nombres de componentes son los mismos, letra por letra.

## Procedimiento

1. Lee `specs/architecture.md` entero.
2. Copia `template.html`, que está junto a este skill, como punto de partida. Si `specs/architecture_summary.html` ya existe, pártelo de él y conserva la estructura.
3. Rellena las secciones en este orden. No añadas ni quites secciones; si una no aplica, deja la sección con la frase "No aplica en este proyecto".

| Sección (`id`) | Contenido | Forma |
|---|---|---|
| `overview` | Qué es el producto y para quién, en tres frases como máximo | Texto |
| `components` | Los componentes y cómo se conectan | Diagrama SVG de cajas y flechas + tabla |
| `flows` | Los flujos principales, de dos a cuatro: qué pasa, paso a paso, entre componentes | Un diagrama SVG de pasos por flujo + lista numerada |
| `data` | Qué datos se guardan y dónde | Tabla |
| `tech` | Tecnologías elegidas, por componente | Tabla |
| `status` | Fecha de actualización e incremento con el que se corresponde | Texto |

4. Actualiza la fecha y el incremento en `status`.
5. Comprueba antes de terminar:
   - Cada caja del diagrama de componentes tiene su fila en la tabla, y al revés.
   - Cada flecha tiene su fila en la tabla de conexiones.
   - No queda texto de ejemplo de la plantilla.
   - El fichero no referencia nada externo (`http`, `<script`, `<link`).

## Cómo dibujar

Los diagramas son SVG escrito a mano dentro del HTML, con las clases de la plantilla. No uses librerías ni generadores.

- **Cajas:** `<rect class="box">` con su `<text>` centrado. Una caja por componente. Ancho 160, alto 56.
- **Elementos externos** (usuarios, sistemas de terceros): `<rect class="box ext">`.
- **Almacenes de datos:** `<rect class="box store">`.
- **Flechas:** `<line class="arrow">` o `<path class="arrow">`, con `marker-end="url(#arrow)"`. Si la flecha lleva etiqueta, un `<text class="label">` junto a su punto medio.
- **Rejilla:** coloca las cajas en columnas separadas 220 y filas separadas 110. El flujo principal va de izquierda a derecha.
- **Límite:** como mucho doce cajas en el diagrama de componentes. Si la arquitectura tiene más, agrupa en cajas de nivel superior y detalla en la tabla.
- **Texto dentro de las cajas:** el nombre del componente, sin descripción. La descripción va en la tabla.
- Cada `<svg>` lleva `role="img"` y un `<title>` que dice qué muestra.

## Qué evitar

- Párrafos largos. Si hace falta explicar mucho, es que no es resumen: remite a `specs/architecture.md`.
- Detalle de implementación (nombres de clases, de funciones, de ficheros).
- Colores o estilos distintos de los de la plantilla.
- Inventar componentes, conexiones o flujos para que el dibujo quede completo.
