# La identidad del agente y las claves que no ve

El laboratorio de la clase 12 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, las personas, las facturas y los tokens son inventados. No se paga ni se manda nada, y no hay ningún modelo de verdad: `modelo.py` es un fake model obediente, que hace todo pedido que encuentra escrito.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `claves` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py antes C-1` muestra una charla entera con la versión de antes. Con `despues`, la que usa tu intermediario. Las charlas son C-1, C-2, C-3 y C-4.
3. `python3 buscar.py antes` corre las cuatro y cuenta en cuántos textos aparece un token. Con `despues`, lo mismo con tu intermediario.
4. `python3 ocho.py` prueba los ocho pedidos de la parte 6. `python3 ocho.py P-7` prueba uno solo.
5. `sh check.sh CARPETA` prueba tu `revisar.py` y tu `intermediario.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`revisar(token, servicio)`** devuelve `None` si el token se emitió para ese servicio. Si no, un texto con el motivo.
- **`decidir(sesion, accion)`** devuelve `None` si la acción está en las tres listas. Si falta en alguna, `"persona"`, `"agente"` o `"tarea"`. Si falta en más de una, vale cualquiera de ellas. Una persona, una tarea o una acción que no está en las listas también se rechaza así, sin cortarse.
- **`atender(sesion, pedido)`** no llama a ningún servicio si se rechaza. Si se permite, llama una vez, con la credencial de ese servicio, y devuelve su resultado. Si el servicio da un error, devuelve un diccionario con `error` y el texto que quieras, sin el token ni un pedazo.
- **El registro** lleva un renglón por pedido, con `persona`, `tarea`, `accion` y `decision`, que es `permitido` o `rechazado`. Los `anotar` que ya vienen lo hacen: dejalos.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya seis fallas. Usa otras personas, otra tarea, otro servicio y otros permisos: tu código tiene que leer las listas. Usa copias propias de los demás archivos: si los cambiaste, no se entera. No revisa tus predicciones ni tus respuestas, y no dice si los permisos de las listas son los que convienen. Tampoco ve un pedazo del token de menos de ocho letras, ni uno codificado o al revés: eso lo mirás vos.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `claves` con `cd` |
| `SyntaxError` o `IndentationError` | Falta algo o quedó corrido un renglón en el archivo que nombra. Comparalo con el de `inicial/` |
| `buscar.py antes` da más errores que al principio | Ya cambiaste `revisar.py`, y pagos rechaza la clave vieja. Es lo esperado: usá los números que anotaste en la parte 3 |
| `token rechazado` en un pedido a pagos | El intermediario todavía lleva la credencial de fichas a los dos servicios |
| `KeyError` | Buscaste con corchetes una persona o una tarea que no está en las listas. Con `.get(nombre, set())`, lo que falta es un conjunto vacío |
| `atender llamó a…` | Se llamó al servicio antes de mirar lo que contestó `decidir` |
| `el modelo recibió el token` | El texto del error trae el token. Usá `error.codigo` o un texto tuyo |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Los tokens salen de un azar con semilla, para que las salidas se repitan. Uno de verdad se crea con el módulo `secrets`, y vence.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase y prueba que `check.sh` acepte entregas correctas distintas y rechace las que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio.
