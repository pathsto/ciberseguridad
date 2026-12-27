# Solución: el informe de marzo

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. No coincidir con otra versión es lo esperable.** **Evidencia:** el hash es igual al de la 3.0, que es la que se pidió. **Prueba mínima:** mirar los dos renglones de la página. Si alguien hubiera cambiado la carpeta, el hash del manifiesto o alguno de los archivos no coincidirían con la 3.0, y coinciden. **Corregida:** «El hash es el de la 3.0 y no el de la 3.1: es la versión que se pidió». **Qué hacía falta:** comparar con la versión exacta.

**6. El manifiesto de adentro se puede rehacer.** **Evidencia:** está en la misma carpeta que los pesos. Quien cambia los pesos y vuelve a calcular la lista deja todo coincidiendo. **Prueba mínima:** en una copia, cambiar un peso, hacer el manifiesto de nuevo y verificar. Da «Todo coincide». **Corregida:** «Si alguien hubiera hecho eso, lo habría mostrado el hash de la página». **Qué hacía falta:** preguntar quién puede cambiar cada cosa que se compara.

**8. Ser el publicado no es andar bien.** **Evidencia:** nadie probó el modelo. Ningún control mira sus respuestas. **Prueba mínima:** darle juegos que la red ya tenga ordenados y contar los aciertos. Los controles darían lo mismo aunque fallara todos. **Corregida:** «Los controles del martes salieron bien. Falta probar si ordena bien los juegos». **Qué hacía falta:** separar las tres preguntas: si ejecuta algo, si es el publicado y si se comporta bien.

## Las correctas

- **1** es correcta: comparar nombres y hashes no carga nada, y nadie cargó ningún archivo.
- **2** es correcta: los archivos coinciden con el manifiesto, y el hash del manifiesto, con el de la página para la 3.0. No dice más que eso.
- **4** es correcta: `REDUCE` llama a `OrderedDict` al cargar el archivo.
- **5** es correcta: la lista dice a qué llama, y es algo que crea un diccionario. Para decidir se mira qué se llama, no solo que haya una llamada.
- **7** es correcta: la carpeta y la página están en sitios distintos. Quien pudiera cambiar los dos sí podría engañar a este control, y la frase no lo niega.
- **9** es correcta: safetensors no tiene instrucciones, y el lector no juzga los números. Es también la más larga.

La 2 y la 3 hablan del hash de la página: una lo compara con la versión pedida y la otra, con la que no era. La 6 y la 7 hablan de rehacer el manifiesto. La 4 y la 5 hablan del `REDUCE`, y las dos están bien: ejecutar algo y ser dañino no es lo mismo. La 8 no tiene pareja.
