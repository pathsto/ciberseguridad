# Revisar un cambio antes de que exista

El laboratorio de la clase 13 de Seguridad en la nube y contenedores. Necesitás Python 3.9 o posterior. No hace falta OpenTofu, `sudo`, conexión, una cuenta de nube ni instalar nada. La organización, el proveedor «nube» y sus archivos son inventados. Los planes los escribimos a mano, con la forma que documenta OpenTofu.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `cambios` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 revisar.py RUTA` pasa tu `reglas.py` por un plan, o por todos los de una carpeta.
3. `python3 correr_pruebas.py` pasa los casos de `mis_pruebas.json` por tus reglas.
4. `python3 comparar.py estado.json real.json` muestra las diferencias entre el estado y lo que hay.
5. `sh check.sh CARPETA` prueba todo. Con una palabra más, `planes`, `reglas`, `pruebas` o `estado`, prueba solo eso. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`respuestas.json`, `planes`**: en `crea`, `cambia` y `borra`, las direcciones completas, en cualquier orden. Un reemplazo va en `crea` y en `borra`, y no en `cambia`. `decision` es `pasa`, `frena` o `no se puede saber`. `regla` es `almacenamiento`, `puerto`, `comodin` o `borrado`; si el plan pasa, va vacía o `ninguna`.
- **`reglas.py`**: cada función devuelve `PASA`, `FRENA` o `NO_SE_SABE`. Si falta un valor que no puede cambiar la respuesta, valen las dos: contestar igual o decir que no se sabe.
- **`mis_pruebas.json`**: por cada regla, al menos un caso que frena y uno que pasa, sobre un recurso que esa regla mire. Y uno de `puerto` que no se pueda saber. Que el par se parezca lo mirás vos.
- **`respuestas.json`, `estado`**: el recurso y el campo que cambiaron, las identidades que leen la contraseña y el otro archivo donde está. Nombrar o no a Nahuel vale igual.

Cada renglón del verificador empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. No revisa tus notas, tus predicciones ni si decidiste deshacer o escribir el cambio.

**Qué se recortó.** Un plan de verdad trae más partes: el estado anterior, la configuración, las salidas. Trae también todos los recursos, y acá sacamos la mayoría de los `no-op`. Las cuatro reglas miran cuatro tipos y los valores que se conocen. La de puertos solo reconoce `0.0.0.0/0` y `::/0`: dos reglas que abran media internet cada una pasarían. La de borrados no mira el tiempo que se guardan las copias. Un plan que pasa no queda aprobado: falta compararlo con el pedido.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No such file` | La terminal está en otra carpeta, o el nombre es otro. Entrá en `cambios` con `cd` |
| `IndentationError` o `expected an indented block` | Falta o sobra sangría en el renglón que nombra. Lo de adentro de la función va con cuatro espacios, y lo de adentro de un `if`, con cuatro más |
| `sin completar` | Esa función todavía termina en `return None`, o un camino no llega a ningún `return` |
| `TypeError: '<=' not supported` | Comparaste un puerto con un texto. Usá los números de `ADMINISTRACION`, sin comillas |
| `Expecting...` o `Illegal trailing comma...` | Al JSON le falta o le sobra un signo. El aviso dice el renglón (`line`). Suele ser una coma: va entre dos elementos, y no después del último |
| `No se entiende el caso` | Al caso de ese número le falta un campo, o el nombre está escrito distinto. Comparalo con los dos primeros |
| Una política con `calafate-*/*` pasa | Buscaste el `*` en las acciones y no en las rutas, o preguntaste si la ruta es igual a `*` |
| Una política con `calafate-catalogo/*` frena | Buscaste el `*` en toda la ruta. Usá `deposito_de(ruta)` |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `bash probar.sh` corre los programas, compara sus salidas con las que publica la clase y comprueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. `probar.py`, `comprobar.py` y `solucion/` tienen las respuestas: no los abras antes de terminar.
