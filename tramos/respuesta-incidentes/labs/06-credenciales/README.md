# Doce credenciales, y alguien que ya entró

Un caso inventado. Marcás qué credenciales quedaron expuestas, escribís el orden para cambiarlas y un simulador lo corre mientras quien entró actúa entre un paso y otro. Todo son textos: no hay claves de verdad, no se conecta a nada y el programa no mira tu computadora.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet, cuentas o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inventario.csv` | Las doce credenciales, igual que en la práctica. `inventario.en.csv` es la misma tabla en inglés. |
| `planes/` | Los tres planes que fallan. |
| `simular.py` | Prepara la práctica y corre un plan. |
| `revisar.py` | Revisa lo que escribiste. |
| `comun.py` | Cómo se lee cada archivo. |
| `accesos.py` | Calcula hasta dónde se llega y qué abre cada credencial. Tiene las respuestas: abrilo después de terminar. |
| `solucion/` | Los archivos de la solución. Para después. |

`preparar` crea `trabajo/`, con `alcance.csv`, `fallas.txt`, `plan.txt`, `bitacora.csv` e `informe.txt` para completar. `python3 simular.py preparar en` los prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 simular.py preparar
python3 revisar.py alcance
python3 simular.py correr planes/falla-1.txt
python3 revisar.py fallas
python3 simular.py correr
python3 revisar.py plan
python3 revisar.py informe
python3 revisar.py
```

`correr` sin nada más corre `trabajo/plan.txt`. El último comando revisa todo. Con Bash también sirven `bash preparar.sh` y `bash check.sh`. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Las reglas del simulador

- Cada paso lleva cinco minutos y hace efecto al empezar. El primero es a las 14:00 UTC. Entran cuarenta.
- Quien entró tiene desde el comienzo todo lo que estaba a su alcance. Después de cada paso usa lo que le sirve, lee lo que hay en los lugares que abre y, si tiene una contraseña que sirve y ninguna sesión, abre una.
- `anular` desactiva todas las viejas y deja la última creada. Si no creaste ninguna, desactiva la que hay.
- Con `edicion` conectado, quien entró lee en el momento lo que se crea ahí. Con `edicion` aislado, no lee nada nuevo en ese equipo, y desde ahí tampoco se puede cambiar nada.
- Iván puede usar el teclado de `servidor`, aunque su clave de SSH no sirva.

**Es una versión simple de la realidad.** Supone lo peor: que quien entró prueba todo, enseguida. De verdad, un paso puede llevar segundos u horas. Un programa a veces tiene que reiniciarse para tomar la clave nueva, y hay sistemas que no permiten dos claves a la vez. Acá, anular una clave de SSH cierra también lo que estaba abierto con ella; en un servidor de verdad hay que cerrarlo aparte. En algunos sitios, cambiar la contraseña sí cierra las sesiones: hay que comprobarlo antes. Tampoco muestra que quien entró a `servidor` pudo agregar una clave suya a la cuenta `ivan`: anular `ssh-ivan` no la saca. En un servidor de verdad se revisa también `~/.ssh/authorized_keys`, la lista de claves que la cuenta acepta.

## Cómo se escribe cada cosa

- **`alcance.csv`:** en `expuesta`, `si` o `no`. En `camino`, por dónde se llega, con los nombres del inventario, o por qué no.
- **`plan.txt`:** `desde:` y `espero:`, y abajo un paso por renglón: `crear`, `entregar`, `anular`, `cambiar` o `cerrar`, y **una** credencial con su nombre. También `esperar`.
- **`bitacora.csv`:** las nueve columnas que explica la tercera lectura. En `evidencia` va el paso, como `p03`, o varios, como `p04 a p06`.
- **`informe.txt`:** los minutos, en números. Lo demás, con tus palabras.

## Qué revisa `revisar.py`

- **El alcance:** que cada una esté bien clasificada y tenga su camino o su motivo.
- **El plan:** que ninguna de las expuestas le abra nada a quien entró, que las demás sigan iguales y que quienes las usan trabajen con las nuevas. Vale cualquier orden que cumpla eso.
- **La bitácora:** la decisión de Marta, el paso en que cada una dejó de servir y, si el servicio o el agente pararon, quién lo decidió y por qué.
- **El informe:** que los minutos sean los de tu plan y que no falte ninguna respuesta.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. El programa busca palabras, nombres y números: no lee si tus motivos son buenos. Eso lo comparás con la solución.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **«Antes de correrlo, completá»**: falta escribir qué esperás ver.
- **«cada paso lleva una sola credencial»**: escribí el nombre igual que en el inventario, y las otras en su propio renglón.
- **«se cambia en tres pasos»** o **«en un solo paso»**: las claves y los tokens se crean, se entregan y se anulan. Las contraseñas se cambian. Las sesiones se cierran.
- **«tiene N columnas»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles.
- **«no está guardado en UTF-8»**: volvé a guardar el archivo con esa opción del editor.
- **Una planilla cambió las horas:** abrí los `.csv` con un editor de texto.

## Para tu proyecto

`accesos.py` lee cualquier `inventario.csv` con estas columnas. `alcance(inventario, lugar)` dice a qué se llega desde un lugar, y `Accesos` guarda qué versión sirve y hace la prueba de acceso. El nombre de cada credencial empieza con `ssh`, `token`, `clave`, `contrasena` o `sesion`: de ahí sale cómo se cambia. Copialo y cambiale la tabla.
