# Solución: el plan que armó un asistente

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Las copias que alguien ya se llevó no cambian.** Siguen siendo los mismos bytes, con la clave cifrada con RSA. Lo que se haga después en el servidor no las toca. **Evidencia y prueba mínima:** la guía de OWASP, en la etapa 2: actualizar el cifrado más tarde no puede proteger las copias que un adversario ya juntó. **Qué hacía falta:** separar lo que pasa desde hoy de lo que ya pasó. Por eso se hace pronto y se anota qué quedó expuesto.

**5. Mezcla las dos palabras.** Según el IR 8547, después de 2030 Ed25519 pasa a **desaconsejado**: se puede usar si quien es dueño de los datos asume el riesgo. Deja de permitirse después de **2035**. **Evidencia y prueba mínima:** la fila EdDSA de la tabla 2, página 15, y las definiciones de la página 14. **Qué hacía falta:** leer qué fecha va con cada palabra. Si al estudiar encontraste un calendario nuevo, las fechas pueden ser otras; la frase confunde los dos estados igual, porque pone «desaconsejado» antes de la fecha en que empieza.

**7. Leer la versión no frena una ficha falsa.** La versión la escribe quien arma el mensaje. Si alguien puede fabricar firmas de la versión 1, pone un 1 y pasa. **Evidencia y prueba mínima:** `python recibir.py`, sin el paso 1, acepta el mensaje 3, que es falso. Con el paso 1 y `--solo-2`, responde `version`. **Qué hacía falta:** preguntar quién elige el algoritmo. Lo tiene que decidir quien recibe, con su lista de versiones permitidas.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 2: las dos hablan del mismo cambio. La 1 dice qué se reemplaza; la 2 le atribuye un efecto hacia atrás.
- **3** es correcta: la conexión lleva coordenadas secretas hasta 2045, y lo grabado hoy se podría abrir después. Una firma no guarda un secreto.
- **4** es correcta: el equipo no es un organismo federal de Estados Unidos, y nada le exige esas normas.
- **6** es correcta: es lo que dice el RFC 6151. Sacarlo de lo que ya funciona no era urgente, y un diseño nuevo no debería usarlo.
- **8** es correcta: es el paso que escribiste en `convertir.py`.
- **9** es correcta: con `--solo-2`, el mensaje 2 se rechaza aunque sea bueno.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas. Las tres se parecen a una frase verdadera de la clase, y por eso hay que leerlas enteras.
