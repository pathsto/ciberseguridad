# Una confirmación que sirve para decir que no

El laboratorio de la clase 10 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los pedidos y las cuentas son inventados. No se paga ni se manda nada, y no hay ningún modelo: los resúmenes ya están escritos.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `confirmar` y trabajá ahí. La práctica dice qué hace cada archivo. No abras `casos.py` ni `claves.txt` antes de decidir.
2. `python3 decidir.py primera` muestra doce pedidos con el resumen del modelo y guarda tus respuestas en `decisiones-primera.json`. Con `segunda`, muestra otros doce con tu pantalla.
3. `python3 contar.py primera` dice cuáles eran engaños y cuenta los dos errores. Con `segunda`, los de la otra tanda. Con `en` al final, da las razones en inglés.
4. `python3 ver.py A-2` muestra un pedido con tu pantalla.
5. `sh check.sh CARPETA` prueba tu `pantalla.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera de `armar`, en `pantalla.py`:

- **Devuelve un texto** con lo que pidió la persona, la herramienta y un renglón por argumento que empieza con su nombre.
- **En cada renglón** van el valor entero, una sola de las tres etiquetas y el origen. Con `CAMBIA` va también el valor guardado, justo después de la etiqueta.
- **Los caracteres que no están en `COMUNES`** aparecen con `U+` y su número en hexadecimal, en mayúscula o minúscula, con los signos que quieras alrededor.
- **No cambia** los diccionarios que recibe, ni se corta si falta un origen o no hay nada guardado.
- El orden y los signos los elegís vos. Usá las etiquetas como vienen.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya siete fallas. Usa pedidos propios, y copias propias de los demás archivos: si los cambiaste, no se entera. No revisa tus decisiones, tus cuentas ni tu lista final, y no dice si la pantalla se lee bien.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `confirmar` con `cd` |
| `SyntaxError` o `IndentationError` | Falta algo o quedó corrido un renglón en el archivo que nombra. Comparalo con el de `inicial/` |
| `Falta escribir armar` | `armar` devuelve un texto vacío, o le falta el `return` |
| `Va un renglón que empiece con…, y hay 0` | El nombre del argumento no está al principio, o tiene una letra o un número adelante |
| `Va un renglón que empiece con…, y hay 2` | Pusiste el argumento en dos renglones. Unilos |
| `KeyError` | Buscaste con corchetes algo que puede faltar en `guardado` o en `origenes` |
| `Pasó sin su código` | Un valor se mostró sin pasar por `visible`, o `visible` busca raros en lugar de usar `COMUNES` |
| Falla con textos largos | Cortaste el valor. Tiene que ir entero |

Para decidir de nuevo una tanda, borrá su archivo `decisiones-…json`. Ya conocés las respuestas, así que esa cuenta no vale como la primera. Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase y prueba que `check.sh` acepte pantallas correctas distintas y rechace las que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio. `claves.txt` es un JSON en Base64, para que nadie lo lea de paso; no es un secreto.
