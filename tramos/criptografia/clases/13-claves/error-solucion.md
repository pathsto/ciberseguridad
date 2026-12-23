# Solución: el instructivo de la cooperativa

Las equivocadas son la **3**, la **4** y la **7**.

## Las tres equivocadas

**3. Las claves de datos ya salieron.** Con la maestra copiada se abren las fichas copiadas, y de ahí salen las claves de datos. Los archivos de hoy siguen cifrados con esas mismas claves. **Evidencia:** en la parte 4, después de cambiar la maestra y borrar la vieja, `probar-copia` abrió las tres cajas de hoy. **Prueba mínima:** `copiar carpeta`, `cambiar-maestra` y `probar-copia`. **Qué hacía falta:** seguir el camino desde lo copiado y preguntar qué claves se pueden sacar, no solo cuál se ve. Falta dar otra clave de datos a cada archivo.

**4. La clave que abre también cifra.** AES-GCM usa la misma clave para las dos cosas. Quien la tiene cifra otro texto con el nombre del archivo, y la ficha que ya está en la carpeta lleva a esa clave. **Evidencia:** el §5.5.1 de la SP 800-57 dice que con una clave expuesta se puede cifrar información elegida y darla por verdadera. **Prueba mínima:** después de `deposito.py copiar ladera`, un programa de cuatro pasos en la carpeta del laboratorio:

```python
import runpy
claves = runpy.run_path("trabajo/claves.py")
clave = bytes.fromhex(open("trabajo/afuera/ladera.datos").read())
falsa = claves["cifrar"](clave, "cosecha 0 g; lugar: ninguno".encode(), "ladera")
open("trabajo/deposito/ladera.caja", "wb").write(falsa)
```

`runpy.run_path` carga las funciones de tu copia. Después, `deposito.py abrir ladera` muestra «cosecha 0 g; lugar: ninguno», sin ningún rechazo. **Qué hacía falta:** recordar qué dice un archivo que abre: que lo cifró alguien con la clave. No dice quién.

**7. No tener la clave no es no tener el texto.** La ventanilla entrega el archivo abierto, y el agente puede copiarlo en una respuesta, un registro o un correo. **Evidencia:** `agente.py con-pedidos` muestra completos los textos de `ladera` y `umbria`, con su ubicación, en «Lo que leyó el agente». **Prueba mínima:** correrlo y buscar en la salida un lugar que el encargo no necesitaba. **Qué hacía falta:** separar la clave de lo que la clave protege. La ventanilla cuida la primera. Para cuidar lo segundo, tiene que entregar menos: el total, por ejemplo.

## Las correctas que se les parecen

- **1** es correcta: es lo que muestran las huellas de la parte 3. La 3 parte del mismo hecho, que las cajas no cambian, y se olvida de su consecuencia.
- **2** es correcta: una copia de respaldo anterior tiene fichas que solo abre la maestra vieja.
- **5** es correcta: el identificador es un nombre, no una clave. `probar-copia` nunca abrió nada por saberlo.
- **6** es correcta: en la parte 4, «la caja que se llevó» siguió abriendo hasta el final.
- **8** es correcta y se parece a la 7. El registro cuenta lo que pasó en la ventanilla. Lo que pasa después queda afuera, y por eso la 7 es falsa.
- **9** es correcta: sin la maestra no hay cómo abrir lo envuelto, y sin la clave de datos no abre la caja. Vale para quien robó la carpeta y vale para la cooperativa.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y hay parejas en las que las dos son correctas, como la 1 y la 2.
