# Solución: las notas sobre la trama 9

Las equivocadas son la **4**, la **6** y la **8**. Las medidas correctas son 14 de Ethernet, 28 de IPv4, 8 de UDP, 2 de datos y 8 de relleno: suman 60.

## Las tres equivocadas

**4. Esa dirección es la de destino.** Los bytes están bien leídos y la posición también, pero en la cabecera IPv4 el origen está en 12 a 15 y el destino, en 16 a 19. En la trama son 26 a 29 y 30 a 33. **Evidencia:** en 26 a 29 dice `c000 0250`: lo mandó `192.0.2.80`, y va **hacia** `192.0.2.10`. **Prueba mínima:** 30 − 14 = 16, que es donde empieza el destino. **Qué hacía falta:** no quedarse en que el valor es una dirección conocida. En IP el origen va primero; en Ethernet, el destino. Ese cambio de orden es lo que confunde.

**6. La longitud total incluye la cabecera.** `0026` es 38, y ahí ya están los 28 de la cabecera IP. **Evidencia:** 14 + 38 = 52, menos que 60: no falta nada, sobran 8 bytes. **Prueba mínima:** 38 − 28 = 10, que es justo lo que dice la longitud de UDP. Si los 38 fueran sin la cabecera, UDP tendría que decir 38. **Qué hacía falta:** recordar qué cuenta cada campo, y cruzarlo con el otro antes de declarar cortada una captura.

**8. Los datos son 2 bytes.** El 10 de la nota 7 es cierto, pero cuenta también los 8 de la cabecera de UDP. **Evidencia:** `000a` en 46 y 47: 10 − 8 = 2, `6f 6b`. **Prueba mínima:** el paquete termina en la 52, así que los ocho ceros, de la 52 a la 59, están afuera. **Qué hacía falta:** desconfiar de la coincidencia. Desde la 50 hasta el final hay justo 10 bytes, y el campo dice 10: parece una confirmación y es casualidad.

## Las correctas que se les parecen

- **1** y **3** dan los dos primeros límites, uno por tamaño fijo y otro por un campo. La 3 usa bien la unidad: 7 × 4 = 28.
- **2** es correcta y se parece a la 4: también le pone un papel a una dirección. En Ethernet, la primera es la de destino.
- **5** es correcta: 14 + 28 = 42, y UDP mide siempre 8.
- **7** es correcta: 42 + 4 = 46. No tiene el defecto de la 8, porque dice cuánto vale el campo y no qué cuenta.
- **9** es correcta: sin los 8 bytes de opciones, el paquete mediría 30, menos que el mínimo de 46. Ethernet rellenaría igual hasta 60, con 16 bytes en lugar de 8.
