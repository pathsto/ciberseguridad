# El orquestador cumple lo que está escrito

El laboratorio de la clase 11 de Seguridad en la nube y contenedores. Necesitás Python 3.9 o posterior. No hace falta un clúster, Docker, `sudo`, conexión, una cuenta de nube ni instalar nada. La organización y sus archivos son inventados, y ningún programa lanza un contenedor.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `orquestador` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 simular.py empezar`, `vuelta`, `ver`, `apagar NOMBRE` o `cambiar NOMBRE IMAGEN` usan tu `bucle.py`. Lo que corre queda en `copias.json`, que escribe el programa.
3. `python3 puede.py ARCHIVO CUENTA VERBO RECURSO ESPACIO` dice si la API acepta un pedido.
4. `python3 mirar.py RUTA` pasa tu `filtro.py` por un Pod, o por todos los de una carpeta.
5. `sh check.sh CARPETA` prueba todo. Con una palabra más, `bucle`, `respuestas`, `separado` o `filtro`, prueba solo eso. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`bucle.py`**: `decidir` devuelve una lista con `"crear"` o `"borrar NOMBRE"`. Cuál se borra es una elección: vale cualquiera de las que corren, sin repetir. No tiene que mirar la imagen.
- **`respuestas.json`**: `"sí"` o `"no"`. También valen `"si"` y `"yes"`.
- **`separado.json`**: `publicador` ya no llega a `clave-copias` ni a `clave-prestamos`, y las cinco cuentas siguen con su tarea. El espacio nuevo se llama como quieras. Los cuatro secretos y las cuentas conservan su nombre.
- **`filtro.py`**: `revisar` devuelve una lista con los nombres `runAsNonRoot`, `allowPrivilegeEscalation`, `capabilities` y `seccompProfile`. El orden no importa, y se pueden repetir.

Cada renglón del verificador empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. No revisa tus tablas, tus predicciones ni tus explicaciones.

**Qué se recortó.** `simular.py` no es Kubernetes: no usa las etiquetas del `selector`, da una vuelta por vez y pone números donde un clúster pone letras al azar. `puede.py` mira roles y ataduras, y no otras maneras de dar permisos. El filtro mira cuatro controles de los que tiene el perfil Restricted, y solo lo que vale para cada contenedor: el de Kubernetes también rechaza un valor malo escrito en el Pod. Para `separado.json`, el verificador sigue lo que una cuenta lee, lo que puede montar y las cuentas que puede usar. No mira lo que haría un Pod que llegue a la máquina.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No such file` | La terminal está en otra carpeta, o el nombre es otro. Entrá en `orquestador` con `cd` |
| `IndentationError` o `expected an indented block` | Falta o sobra sangría en el renglón que nombra. Un `if` y lo que va adentro se separan con cuatro espacios |
| `NameError` con `true` o `false` | En Python van con mayúscula: `True` y `False` |
| `Expecting...` o `Illegal trailing comma...` | Al JSON le falta o le sobra un signo. El aviso dice el renglón (`line`). Suele ser una coma: va entre dos elementos, y no después del último |
| `está en el espacio ..., que no está creado` | Falta el renglón `Namespace` de ese espacio, o el nombre está escrito distinto |
| `nombra el Role ..., que no está en ...` | Una atadura y su Role van en el mismo espacio. Mudaste uno solo |
| `No entiendo la orden` | `decidir` devolvió otro texto. Entre `borrar` y el nombre va un espacio |
| El filtro no marca un Pod donde falta el campo | Preguntaste por el valor malo. Preguntá si **no** es el bueno |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `bash probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. `probar.py`, `comprobar.py` y `solucion/` tienen las respuestas: no los abras antes de terminar.
