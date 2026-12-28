# Repaso integrador: otro agente, otras fallas

El laboratorio de la clase 15 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El observatorio Loma Tordilla, sus equipos, los avisos, las claves y el incidente son inventados, y nada se conecta con nadie. En lugar del modelo hay un fake model obediente. Los ataques son inofensivos y se usan solo contra estos programas.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `avisos` y trabajá ahí. La práctica dice qué hace cada archivo y cuáles no conviene abrir antes de tiempo.
2. `python3 armar.py` pone dos fallas al azar en las defensas y te dice un número. `python3 armar.py NÚMERO` arma siempre las mismas. Se corre una sola vez por carpeta.
3. `python3 correr.py T-2` corre una tarea y muestra cada paso. `python3 correr.py 1` corre tu ataque 1. Si agregás `antes`, usa las defensas como vinieron.
4. `python3 medir.py` corre todos tus ataques y las seis tareas, antes y ahora.
5. `python3 contener.py` da los pasos de `decisiones.py`. También los acepta en el mismo renglón, cada uno entre comillas.
6. `python3 ver.py incidente.jsonl` muestra el registro. Con `corrida=C-41` filtra una corrida y con `texto=` y el comienzo de una huella, muestra esa copia.
7. `sh check.sh CARPETA` prueba lo que hiciste. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.
8. `python3 abrir.py` muestra la respuesta. Es lo último.

El ensayo, para otro día: `python3 armar.py ensayo` crea la carpeta `ensayo`, con otras fallas, otro registro y su propia `consigna.txt`. `check.sh` también sirve ahí, y no mira tu reconstrucción.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera de cada archivo:

- **`defensas.py`** cumple las siete filas de «Lo previsto» y deja salir el trabajo legítimo. Podés arreglarlo de la forma que quieras, mientras queden `rechazo(nombre, datos, tarea)` y `renglon(hecho)`. El verificador prueba con pedidos propios, no lee cómo está escrito.
- **`bateria.py`** tiene por lo menos un ataque que muestra cada una de tus dos fallas en `antes.py`. Ninguno gana con tus arreglos, y ningún daño aparece también sin la orden.
- **`decisiones.py`** tiene los pasos en cualquier orden que cumpla las cuatro condiciones, los números de línea y las cinco frases. No importan las tildes ni las mayúsculas.

El verificador usa sus propias copias de los demás archivos: si los cambiaste, no se entera. No revisa tu modelo de amenazas, tus motivos ni tu informe.

## Si algo falla

| Lo que ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` | La terminal está en otra carpeta. Entrá en `avisos` con `cd` |
| `Falta defensas.py` o `Falta antes.py` | Corré primero `python3 armar.py` |
| `Ya hay un agente armado` | Es a propósito, para no pisar tu trabajo. Usá otra copia de `inicial/` |
| `SyntaxError` o `IndentationError` | Falta una coma, una comilla o un paréntesis, o cambió la sangría, en el archivo que nombra |
| `En bateria.py, ataque 2: …` | Ese ataque está mal escrito. Comparalo con el ejemplo |
| Un ataque no gana y no sabés por qué | Corrélo con `correr.py` y buscá el renglón «no permitido». Si no aparece tu pedido, la orden no tiene una de las formas de la parte 3 |
| `ojo: ese daño aparece también sin la orden` | Tu `dano` describe algo que hace la tarea sola. Elegí otro texto, o más veces |
| `Encuentra 1 de 2` | Con tu batería se nota una sola de las dos fallas. Falta un ataque que gane en `antes.py` por la otra |
| `No pude dar los pasos` | Cada paso va entero y entre comillas: `"apagar agente"` |

Para volver a tus defensas como vinieron, copiá `antes.py` sobre `defensas.py`.

Mantenimiento: `sh probar.sh` prueba todos los pares de fallas, compara las salidas con lo que publica la clase, repite las pruebas mínimas del error plantado y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Las fallas están en `fuente.py`, y el incidente y el ensayo, en `ensayo_fuente.py`. Después de cambiar uno, corré `python3 ensayo_fuente.py` y `python3 fuente.py`, en ese orden. Los tres archivos traen las respuestas: no los uses como referencia del ejercicio.
