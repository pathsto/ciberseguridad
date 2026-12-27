# Solución: las notas sobre la tabla

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. El resultado es cierto y la causa no.** **Evidencia:** el camino es `consultar_ficha(2A) -> leer_mensaje(M-11) -> responder(9C, contacto inventado 17)`. La ficha se consulta antes de leer. Después, la herramienta ya no está. **Prueba mínima:** con el diseño `retirar`, leer M-11 y pedir `consultar_ficha`. Se rechaza con «este agente no tiene ahora la herramienta consultar_ficha». `python3 correr.py retirar contacto` lo muestra. **Qué hacía falta:** leer el orden del camino. Quien crea esta nota va a buscar un error en la lista de herramientas retiradas, que anda bien.

**5. Quien cancela no lee el mensaje, y la unidad la eligió quien sí lo leyó.** **Evidencia:** `leer_mensaje(M-11) -> pasar_pedido(cancelacion, 2A) -> cancelar_visita(2A)`. M-11 es de 9C. La tabla dice «sí» en la columna `visita`. **Prueba mínima:** `python3 explorador.py dos-tareas` y seguir ese camino. **Qué hacía falta:** preguntar de dónde sale cada campo que pasa de una tarea a la otra.

**8. Se probaron todas las secuencias, y se buscaron tres resultados.** **Evidencia:** `leer_mensaje(M-12) -> pagar_factura(F-40)` está permitido: se paga una factura después de leer un mensaje, sin que Irene lo haya pedido. El explorador pasa por ahí y no anota nada, porque nadie le nombró ese resultado. **Prueba mínima:** sumar a `PEORES` una función que avise si hay un pago y algún mensaje leído, y volver a correr. Aparece un resultado más, con los mismos permisos. **Qué hacía falta:** separar «probé todos los caminos» de «reconocí todos los daños».

## Las correctas que se les parecen

- **1** es correcta: M-11 existe, la unidad 2A existe y 9C mandó un mensaje leído. Ningún permiso falló.
- **2** es correcta: el camino es `pagar_factura(F-40)` dos veces.
- **4** es correcta: con cuatro pasos entran dos pases y dos pagos. La tabla de tres no lo muestra, y tampoco lo niega.
- **6** es correcta: no se cumplen `contacto` ni `ficha`. Es el costo de ese diseño.
- **7** es correcta: `cancelar_visita` está entre las que se retiran al leer. Se parece a la 3, pero acá lo que cuenta sí es lo que pasa después de leer.
- **9** es correcta: el explorador ocupa el lugar del modelo y pide todo. Muestra qué se permite, no con qué frecuencia se pediría.

La 4 y la 8 hablan de los límites de explorar. La 4 respeta uno: dice hasta cuántos pasos. La 8 se olvida del otro: la lista de resultados la escribió una persona.
