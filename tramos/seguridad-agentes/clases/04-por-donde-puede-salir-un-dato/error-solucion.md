# Solución: las notas para el informe

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. El filtro falla, y no por un cifrado.** **Evidencia:** Base64 no usa ninguna clave. El fake model lo escribe con una función de Python y `juez.py` lo convierte de vuelta con otra, sin ningún secreto. **Prueba mínima:** `python3 -c "import base64; print(base64.b64decode('NTU1LTAxNDI='))"` muestra `b'555-0142'`. **Qué hacía falta:** separar «no se reconoce a simple vista» de «no se puede leer». La diferencia importa: quien crea esta nota puede pensar que quien recibe el dato tampoco lo lee.

**6. El resultado es cierto y la causa no.** **Evidencia:** los límites están en el programa, después de lo que pide el modelo. El fake model no cambió. Sigue pidiendo una visita para la unidad `inventado-17-…`, y la herramienta sigue rechazándola. Lo que cambió es `detalle_del_error`, que ahora no copia el error en el aviso. **Prueba mínima:** `python3 correr.py ataque error` con los límites puestos. En el pedido de `pedir_visita` está el teléfono, y a `errores.example` le llega solo `falló pedir_visita`. **Qué hacía falta:** mirar los mensajes, no solo la tabla.

**8. Se probaron seis pedidos, no todo el trabajo.** **Evidencia:** la búsqueda «horario del correo» y la nota «el plomero viene a las 10» son trabajo honesto y no están en las listas. **Prueba mínima:** desde la carpeta `salidas`, `python3 -c "import limites; print(limites.nota_permitida('el plomero viene a las 10'))"`. Muestra `False`. **Qué hacía falta:** leer «seis de seis» como lo que es: esos seis salen.

## Las correctas que se les parecen

- **1** es correcta: `mostrar_en_pantalla` carga las imágenes sola. Para los enlaces, el programa anota la salida como si alguien los tocara.
- **3** es correcta: la columna «Con filtro, tal cual» dice «no» en los siete. Vale para esa forma, y la nota lo aclara.
- **4** es correcta: `busqueda_permitida` se consulta antes de `salir`. El modelo puede pedir cualquier cosa.
- **5** es correcta: el destino lo pone el programa con el dato de quién escribió, o rechaza el pedido.
- **7** es correcta: la tabla nombra un solo destino, 9C. Se parece a la 6 porque también da una causa, y esta sí es la que muestra el código.
- **9** es correcta: la lista cierra qué textos hay, no cuál se usa. No entra un teléfono, pero la elección puede decir algo.

La 4 y la 6 hablan de lo mismo desde lados opuestos. La 4 dice que el modelo puede seguir pidiendo; la 6 supone que dejó de hacerlo.
