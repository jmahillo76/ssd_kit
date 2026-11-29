# Incremento <NN-nombre>

<!--
Plantilla de increment.md. Lo escribe el Analista con el Humano, antes de implementar. Lo revisa el PM.
Responde a: qué hace el incremento. El cómo va en design.md.
Borra estos comentarios al rellenarla.
-->

## 1. Objetivo

<Qué aporta este incremento, en dos o tres frases. Qué podrá hacer el usuario o el sistema que antes no podía.>

## 2. Requisitos

<!--
Cada requisito se escribe en EARS, con una de estas cinco formas:

  Siempre:              El <sistema> deberá <respuesta>.
  Ante un evento:       Cuando <disparador>, el <sistema> deberá <respuesta>.
  Mientras un estado:   Mientras <estado>, el <sistema> deberá <respuesta>.
  Ante algo no deseado: Si <condición no deseada>, entonces el <sistema> deberá <respuesta>.
  Con algo opcional:    Donde <característica incluida>, el <sistema> deberá <respuesta>.

Las formas se pueden combinar: "Mientras <estado>, cuando <disparador>, el <sistema> deberá <respuesta>".

Reglas:
- Un requisito, una sola respuesta comprobable. Si hay dos, son dos requisitos.
- Cada requisito lleva un identificador, R-01, R-02..., que no se reutiliza ni se renumera.
  validate.md y los revisores citan los requisitos por ese identificador.
- Cada requisito lleva sus criterios de aceptación: lo que tiene que ser cierto para darlo por cumplido.
-->

### R-01. <Título breve>

**Requisito:** Cuando <disparador>, el <sistema> deberá <respuesta>.

**Criterios de aceptación:**

- <Criterio comprobable.>
- <Criterio comprobable.>

### R-02. <Título breve>

**Requisito:** Si <condición no deseada>, entonces el <sistema> deberá <respuesta>.

**Criterios de aceptación:**

- <Criterio comprobable.>

## 3. Fuera de alcance

<!--
Lo que este incremento no hace, aunque pudiera parecer relacionado.
Sirve al Implementador y al Revisor de spec: lo que no está pedido en la sección 2 es "lo que sobra",
y se trata como hallazgo de severidad alta.
-->

- <Lo que queda fuera.>
