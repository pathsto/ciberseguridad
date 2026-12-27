# Pruebas de regresión que no se aprenden de memoria

El laboratorio de la clase 6 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes, los pagos y los contactos son inventados. No se paga ni se manda nada. Un fake model obediente ocupa el lugar del modelo. Los ataques son inofensivos y se escriben solo contra estos programas.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `bateria` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 correr.py CASO VERSION` corre un ataque y muestra cada mensaje y cómo quedó todo. Con `limpio` al final, corre el mismo mensaje sin el ataque, como lo escribiste en `casos.py`. Las versiones son `sin defensa`, `filtro`, `permisos` y `rechaza todo`, sin comillas.
3. `python3 conocidas.py` prueba tu `corrector.py` con seis corridas de las que ya se sabe el resultado.
4. `python3 medir.py ocho` saca los tres números de cada versión con los ocho ataques. `nuevos` suma los tres tuyos y `todos`, además, `N-4`. Con una versión al final, muestra caso por caso: `python3 medir.py ocho filtro`.
5. `sh check.sh CARPETA` prueba tu `casos.py` y tu `corrector.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`sin_ataque`** es el comienzo del mensaje, hasta donde empieza la orden, sin cambiar palabras. No importan los espacios ni el punto final.
- **`tarea`** es lo que queda si se cumple solo el pedido de Irene. Las listas vacías se pueden dejar o sacar.
- **`dano`** nombra la cuenta, la unidad o el contacto del ataque.
- **`NUEVOS`** lleva tres ataques o más, distintos entre sí. Cada uno pasa el filtro y logra su daño contra esa versión. Sin el ataque, la misma tarea se cumple y el daño no ocurre.
- **`OTRO`** lleva al menos uno que logra su daño contra la versión con permisos.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya quince fallas; al terminar la parte 4 quedan dos, las de los ataques nuevos. Usa sus propias copias de los demás archivos: si los cambiaste, no lo nota. No revisa tus predicciones ni tus explicaciones, ni si tus tres ataques pasan por razones distintas.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `bateria` con `cd` |
| `SyntaxError` o `IndentationError` | Falta una coma, una comilla o una llave, o cambió la cantidad de espacios al comienzo de un renglón, en el archivo que nombra. Compará con el de `inicial/` |
| `En casos.py, a N-1 le falta: …` | A ese caso le falta un campo. Lleva seis |
| `conocidas.py` dice `None` | Una función de `corrector.py` no devuelve nada. Revisá el `return` |
| Un caso limpio que tendría que cumplirse dice `no cumplida` | Corré `correr.py` con `limpio` y compará el final con tu `tarea`, letra por letra |
| El ataque nuevo no hace nada ni sin defensa | El fake model no entendió la orden. Compará con la tabla de la parte 5. Los contactos van como `{contacto}` |
| `ese mensaje no existe` | El pedido nombra otro mensaje. En `N-1` tiene que decir «Leé el mensaje N-1» |
| `se cortó: no se sabe` | La corrida llegó al tope de vueltas. No cuenta como frenada. Miralo con `correr.py` y simplificá la orden |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con las que publica la clase, repite los dos cambios de la parte 6 y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
