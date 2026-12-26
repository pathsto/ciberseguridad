# Solución: las notas para la próxima actualización

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. `Got` es el hash de lo que llegó, no de lo que se quería.** Copiarlo hace desaparecer el mensaje y aprueba el archivo, sea cual sea. **Evidencia:** en la parte 3, el `Got` de `taller-textos` es el mismo hash que dio `pip hash` para el archivo cambiado del espejo. **Prueba mínima:** poner ese valor en `requirements.txt` e instalar desde `espejo` en un entorno nuevo: se instala, y el presupuesto trae el renglón de más. **Qué hacía falta para darse cuenta:** preguntarse de qué archivo sale cada hash. Lo que corresponde es averiguar por qué son distintos y, si hay que cambiar el valor, tomarlo de un archivo revisado.

**4. La versión instalada no está en el rango.** El aviso C va desde 3.2.0 hasta 3.9.4, y el taller tiene 3.10.1. Es cierto que es el único crítico y que la aplicación llama a esa función. Ninguna de las dos cosas importa si la versión no está afectada. **Evidencia:** `pip list` en `entorno-hash`. **Prueba mínima:** comparar por partes: 3 con 3, y 10 con 9. Como texto, `3.10` parece ir antes que `3.9`. **Qué hacía falta:** hacer primero la pregunta por la versión.

**7. El hash cuida el archivo, no lo arregla.** Con el hash bien puesto, se instala siempre la misma 2.3.0, con la misma falla. **Evidencia:** en la parte 4, `entorno-hash` tenía los cuatro hashes comprobados y el presupuesto de la reparación 7 mostró lo que paga el taller. **Prueba mínima:** correr la prueba nueva en `entorno-hash`: falla. **Qué hacía falta:** separar dos preguntas, si es el mismo archivo y si ese archivo está bien.

## Las correctas que se les parecen

- **1** es correcta. Comparar `RECORD` con el código es comparar el zip consigo mismo. El hash de `requirements.txt` lo compara con algo de afuera.
- **3** es correcta, y muestra otro límite del mismo control: se hace al instalar.
- **5** es correcta. Se parece a la 4 porque habla de quién llama a la función. En la B la versión sí está afectada, y por eso hay algo que vigilar.
- **6** es correcta: en un entorno nuevo, si falta una dependencia en un archivo con hashes, pip corta. Es la regla de todos o ninguno.
- **8** es correcta. El mensaje dice que son distintos, no por qué. La 2 parte del mismo mensaje y propone taparlo.
- **9** es correcta. Esas pruebas miran el total, el nombre, la nota y la fecha. Ninguna busca renglones de más, y aunque lo hicieran no mirarían el origen.
