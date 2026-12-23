# Las notas de quien cargó la tabla

Caso ficticio. Alguien cargó los tres registros de la Biblioteca Rodante Amancay, con el lector de texto ya completo, y dejó estas notas para quien siga. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene.

> **Notas de la carga**
>
> 1. `ingresos.log:1` tiene en `hora` el 10 de noviembre, aunque su línea dice 9. Está bien.
> 2. `catalogo.csv:4` está en `rechazados` porque su hora no trae zona y la ficha tampoco la dice. Su hora de llegada se puede leer en `original`.
> 3. El cambio que hizo el agente a las 11:20:41Z está en `agente.jsonl:3` y en `catalogo.csv:3`. Es el mismo hecho, así que a una de las dos le falta `repite`.
> 4. Rocío Vera tiene un solo ingreso con `éxito`. Si contáramos como éxito todo lo que no dice `rechazado`, tendría dos.
> 5. Las tres cuentas dieron bien. Con eso queda comprobado que `hora` y `hora_llegada` no están cruzadas.
> 6. Si el programa se salteara una línea en blanco sin anotarla, la primera cuenta no daría.
> 7. `ingresos.log:6` repite a `ingresos.log:5`, y las dos llegaron a la misma hora. Con la tabla no se puede saber si fueron dos intentos o uno anotado dos veces.
> 8. Después de la primera carga corregí un error del lector y volví a correr `normalizar.py`. Las filas que estaban mal ya quedaron corregidas.
> 9. En `catalogo.csv:3`, `en_nombre_de` está en NULL aunque el registro del agente nombre a Rocío Vera. No hay que completarlo ahí.
