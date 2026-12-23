# Solución: la guía para la próxima temporada

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Un hash lo recalcula cualquiera.** SHA-256 no usa clave. Quien puede escribir en la carpeta cambia el texto cifrado, calcula el hash nuevo y reemplaza los dos. **Evidencia:** `ctr.py 6 8` muestra que el cambio se hace sin la clave, y calcular un hash tampoco la pide. **Prueba mínima:** cambiar un byte del texto cifrado, guardar el hash de lo que quedó y hacer el control: coincide. **Qué hacía falta:** preguntarse quién puede fabricar el código de control. Con el tag de AES-GCM, solo quien tiene la clave. El hash serviría si estuviera guardado donde esa persona no pueda escribir, y la guía lo pone en la misma carpeta.

**5. Los datos asociados no se cifran.** Entran en el cálculo del tag y nada más. **Evidencia:** el §2.1 del RFC 5116 los define como datos autenticados y no cifrados. Además, no están en el resultado: quien abre los tiene que conseguir por otro lado, y en esta libreta salen de la fila, que no está cifrada. **Prueba mínima:** en papel, escribir la fila como queda en la carpeta, con el documento, el nonce y el texto cifrado, y marcar qué se lee sin la clave: el documento se lee entero. Después, borrarlo de la fila e intentar abrir con la clave: se rechaza. Por eso tiene que estar a mano, y cifrar no lo escondió. **Qué hacía falta:** separar «entra en la función» de «queda escondido».

**7. Lo viejo sigue siendo auténtico.** Un registro anterior de Ilda se cifró con la misma clave y con su nombre. **Evidencia y prueba mínima:** `registros.py viejo`, con la copia corregida, muestra el monto de octubre en noviembre sin ningún rechazo. **Qué hacía falta:** recordar que el tag dice que lo hizo alguien con la clave, no que sea lo último. Haría falta un dato como el mes o la versión, que quien abre conozca por otro lado.

## Las correctas que se les parecen

- **1** es correcta: es lo que muestra `ctr.py`. Se parece a la 2, que parte de lo mismo y propone un arreglo que no arregla.
- **3** es correcta: la documentación de la biblioteca lista esas causas, y el mensaje no las distingue.
- **4** es correcta: 25 bytes de texto dieron 41. Cifrar no esconde el largo.
- **6** es correcta y se parece a la 7. En las dos, el registro está intacto y en el lugar equivocado. La diferencia es qué hay en los datos asociados: la persona está, y la fecha no.
- **8** es correcta: un rechazo que se tapa con un valor viejo deja elegir a quien rompió el registro.
- **9** es correcta y se parece a la 5: las dos hablan de algo que va a la vista. El nonce no necesita ser secreto; un número de documento sí.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y no hay una por cada par.
