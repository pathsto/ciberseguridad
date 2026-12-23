# Solución: la hoja del taller

Las equivocadas son la **2**, la **6** y la **9**.

## Las tres equivocadas

**2. Una negación cierra lo que nombra, no el archivo.** **Qué la refuta:** el pedido 1 de la práctica. `encargos.txt` le niega `WD` y `AD` a `Aprendices`, y Ramiro lo lee. **Prueba mínima:** token con `Aprendices` y `Taller`; lista: 1) niega `WD,AD` a `Aprendices`, 2) permite `M` a `Taller`; pedido `RD`. Da permitido por la 2. **Qué hacía falta:** comparar los permisos negados con los pedidos.

**6. En el token común el grupo sigue estando, solo para negar.** **Qué la refuta:** `agenda.txt`, en la parte 3. Sin elevar, Nélida no puede cambiarlo, y Ramiro, que no está en `Administrators`, sí. **Prueba mínima:** la tabla de `bash check.sh tabla`: con `nelida-comun`, cambiar `agenda.txt` da negado por la 1; con `nelida-sin-grupo`, permitido por la 2. **Qué hacía falta:** leer `Group used for deny only` completo.

**9. Vacía y ausente son opuestas.** Con la lista vacía el recorrido termina enseguida, falta todo y se niega. **Qué la refuta:** el tercer final del recorrido, el mismo que sostiene la 3. **Prueba mínima:** `decidir(token, [], {"RD"})` da negado por ninguna; `decidir(token, None, {"RD"})`, permitido. **Qué hacía falta:** preguntar qué concede el acceso, no qué lo prohíbe.

## Las correctas que se les parecen

- **1** es correcta: los permisos se juntan entre entradas. Importan las dos condiciones que pone: si uno de los grupos sirviera solo para negar, o si una entrada negara algo que falta, no alcanzaría.
- **3** es correcta y contradice a la 9: es la negación implícita.
- **4** es correcta. Lo que corta los accesos es borrar la cuenta y crear otra, aunque se llame igual.
- **5** es correcta y se parece a la 2: también hay una negación para un grupo tuyo. El pedido 5 lo mostró.
- **7** es correcta y se parece a la 6: con el token elevado el grupo cuenta para las dos cosas, así que la negación también vale. En `agenda.txt`, elevar no cambia el resultado.
- **8** es correcta: sin lista no hay regla que mirar.
