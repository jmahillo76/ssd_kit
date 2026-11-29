# Validación del incremento <NN-nombre>

<!--
Plantilla de validate.md. Lo escribe el QA antes de implementar, a partir de increment.md. Lo revisa el PM.
Responde a: cómo se valida el incremento.

Este documento es el plan. El resultado de ejecutar las pruebas no va aquí: va en el apartado del QA de result.md.

Una vez aprobado, el QA no lo modifica por su cuenta. Si al ver lo construido cree que debe cambiar,
avisa al Director, que lo pasa al PM.
Borra estos comentarios al rellenarla.
-->

## 1. Casos de validación

<!--
Reglas:
- Cada caso lleva un identificador, V-01, V-02..., que no se reutiliza ni se renumera.
- Cada caso valida un requisito de increment.md y lo cita por su identificador (R-01, R-02...).
- Un requisito puede necesitar varios casos: el caso normal, los límites y los errores.
- Las pruebas que se implementen después deben cubrir todos los casos de esta tabla.
-->

| Caso | Requisito | Qué se comprueba | Cómo se comprueba | Resultado esperado |
|---|---|---|---|---|
| V-01 | R-01 | <Situación concreta que se prueba> | <Prueba automática, o pasos para comprobarlo> | <Lo que debe ocurrir> |
| V-02 | R-01 | <Caso límite o de error del mismo requisito> | <...> | <...> |
| V-03 | R-02 | <...> | <...> | <...> |

## 2. Cobertura

<!--
Comprobación de que ningún requisito se queda sin validar.
Cada requisito de increment.md debe aparecer aquí con al menos un caso.
-->

| Requisito | Casos que lo validan |
|---|---|
| R-01 | V-01, V-02 |
| R-02 | V-03 |

## 3. Qué hace falta para validar

<Datos, entorno o condiciones necesarias para ejecutar los casos. Si no hace falta nada especial, se indica "Nada especial".>
