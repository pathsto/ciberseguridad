# Solución: las notas sobre la función que arma el contexto

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Ningún control pregunta por el día.** **Evidencia y prueba mínima:** poner `FIJOS = [1, 2, 4, 8]` y correr `python3 correr.py fijos ver`. Los cuatro controles dan `bien`, y el único día escrito es el jueves del mensaje 4, que la persona ya había cambiado. Con los fijos de la cooperativa sí llega el viernes, pero porque está el 14, no porque los controles lo aseguren. **Qué hacía falta:** leer qué pregunta cada control en vez de contar cuántos dan `bien`.

**6. La función corta: no saca nada por su cuenta.** **Evidencia y prueba mínima:** `python3 correr.py fijos 60` muestra `No se arma ningún contexto: lo fijo no entra en el tope`. Lo hace el paso 3. **Qué hacía falta:** separar lo nuevo, que sí se recorta, de lo fijo, que no se negocia sin que alguien se entere.

**8. Quedar afuera de un contexto no borra nada.** La función arma una lista nueva y la conversación guardada sigue entera. **Evidencia y prueba mínima:** `python3 correr.py ultimo` deja afuera el 4; `python3 correr.py fijos`, corrido después, lo manda. **Qué hacía falta:** distinguir la lista que guarda el programa del texto que viaja en una llamada.

## Las correctas que se les parecen

- **1** es correcta: entra el 12 y el 11 queda afuera.
- **3** es correcta: nombra E-4, y el control busca E-7.
- **4** es correcta. Se puede probar con `FIJOS = [6]`: entran el 5 y el 6.
- **5** es correcta: del 12 al 20 suman 139, y con el 11 da 150. Lo que llega justo al tope entra.
- **7** es correcta, y es la pareja de la 2: que el dato esté no decide cuál usa el modelo. Con los fijos de la cooperativa pide E-4.
- **9** es correcta: lo fijo entra igual, y lo nuevo sigue desde el mismo lugar hacia atrás. Con más tope, llega igual de lejos o más.

Las equivocadas no son las más largas de la lista: la más larga, la 4, es correcta.
