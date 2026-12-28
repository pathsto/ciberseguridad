# Las notas del club de aeromodelismo

Caso ficticio. Un club de aeromodelismo tiene su nube en archivos, con OpenTofu y el mismo proveedor inventado de la clase. Le pidieron a un asistente unas notas sobre un plan y sobre el estado. Las notas están escritas para esta clase. **Tres de las nueve afirmaciones están equivocadas.**

**La ficha:**

> - **F1.** Las decisiones son D1 a D4, las de la clase. No hay excepciones. Las reglas son las de la lectura 2.
> - **F2.** Un plan del lunes trae cinco cambios:
>   - `nube_base.vuelos`, `["create", "delete"]`, `replace_paths: [["zona"]]`. Nada en los archivos copia datos de una base a otra.
>   - `nube_regla_entrada.web`, `["create"]`: puertos 8000 a 9000, origen `0.0.0.0/0`.
>   - `nube_regla_entrada.torre`, `["create"]`: puerto 3389, el origen está en `after_unknown`.
>   - `nube_politica.fotos`, `["update"]`: `leer`, de `aero-ejemplo-fotos/2026/*` a `aero-ejemplo-fotos/*`.
>   - `nube_deposito.planos`, `["update"]`: `publico` es `false`, y una etiqueta está en `after_unknown`.
> - **F3.** Ese plan no se aplicó. El martes, alguien bajó desde el panel las copias de la base `nube_base.socios` de 14 días a 1. Los archivos siguen diciendo 14.
> - **F4.** El estado tiene la contraseña inicial de `socios`, marcada como sensible. La identidad `guardia` puede abrir el archivo de estado. El panel del proveedor no muestra esa contraseña.

> **Notas sobre el plan y el estado**
>
> 1. `web` pasa la regla de puertos aunque quede abierta a todo internet, porque ese rango no incluye ningún puerto de administración.
> 2. La base nueva de `vuelos` se crea antes de borrar la vieja, así que después de aplicar los datos siguen estando.
> 3. Sobre `torre`, este plan solo no alcanza para decir si D2 se cumple. Hay que mirar de dónde sale el origen.
> 4. `fotos` va a poder leer más archivos que antes, y la regla del comodín no lo frena.
> 5. Aunque una sola regla frene, el plan entero se frena, con los cambios buenos adentro.
> 6. `planos` tiene un valor que recién se conoce al aplicar, así que la regla de almacenamiento no puede contestar.
> 7. Si nadie toca los archivos, el próximo plan común va a proponer que las copias de `socios` vuelvan a 14 días.
> 8. `guardia` puede conocer la contraseña inicial de `socios`, aunque esté marcada como sensible y el panel no la muestre.
> 9. Para que 1 día quede como lo decidido, alcanza con actualizar el estado con `-refresh-only`.

Para cada una que marques como equivocada, escribí **el dato que la refuta** (una línea de la ficha o una idea de la clase) y **la prueba mínima** que lo mostraría, con los programas de la clase o en una nube de prueba. Para las otras, escribí qué las sostiene. No hace falta correr nada.
