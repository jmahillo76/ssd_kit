---
name: update
description: Rota todas las sesiones abiertas para que arranquen con una versión nueva de la metodología. Lo usa el Director cuando el Humano escribe /update, después de copiar al proyecto los ficheros de un kit nuevo.
---

# Actualizar la metodología en las sesiones abiertas

Una sesión abierta cargó sus instrucciones al arrancar y sigue con las antiguas aunque los ficheros cambien. Para que use la versión nueva hay que rotarla cerrándola y abriendo otra: limpiarla o compactarla no basta. Este skill coordina la rotación de todas a la vez.

Tú coordinas la rotación. Las sesiones las vuelve a abrir el Humano.

## Antes de empezar

El Humano ya ha actualizado el kit del proyecto con `./sdd upgrade <zip>`. Si no te lo ha dicho, pregúntaselo antes de seguir.

## Procedimiento

1. **Comprueba que es un punto limpio.** No puede haber un incremento a medias: ninguno en curso en `specs/roadmap.md`, ni subagentes lanzados sin recoger su resultado, ni revisiones pedidas sin respuesta. Si lo hay, para y díselo al Humano: o se termina primero, o él decide seguir igualmente.

2. **Llama por teléfono a cada sesión abierta** para que rote. Las sesiones posibles son `pm`, `architect`, `analyst`, `researcher` y el Operador de cada componente desplegado (`operator-<componente>`). El mensaje es:

   > [update] Rota ahora con el skill `rotate`: cierra lo que tengas a medias, deja tu `rotN.md` y contéstame por teléfono cuando termines, con la ruta del fichero.

   Si una sesión no está abierta, la llamada no llegará: anótala como "no abierta" y sigue con las demás.

3. **Espera a que todas confirmen.** Cada sesión contesta por teléfono con la ruta de su `rotN.md`. Si alguna dice que no puede cerrar algo, díselo al Humano y espera su decisión.

4. **Rota tú el último.** Sigue el skill `rotate` como cualquier otro rol y deja tu `rotN.md`.

5. **Dile al Humano qué sesiones tiene que volver a abrir,** con su orden, por ejemplo:

   ```
   ./sdd director
   ./sdd pm
   ./sdd architect
   ```

   Al abrirlas, el script les pasa su último `rotN.md` y retoman solas con la versión nueva.

## Qué reportas al Humano

En pirámide: primero si la rotación ha terminado; después la lista de sesiones con su estado (rotada, con la ruta de su `rotN.md`, o no abierta) y los comandos para reabrirlas.

## Lo que no haces

- No copias ni modificas los ficheros del kit: eso lo hace el Humano.
- No tocas `specs/`, salvo tu `rotN.md` y la anotación del paso en `result.md` si hay un incremento abierto.
- No lanzas subagentes durante la actualización. Los subagentes no se rotan: cargan la versión nueva la próxima vez que los lances.
