# Un incidente de punta a punta

Un caso inventado que se arma con un número: el mismo número da siempre el mismo incidente. Llega en cuatro entregas, decidís con lo que hay y al final te comparás con la respuesta. **Nada de lo que hay en la imagen o en las carpetas se ejecuta ni se instala:** son textos. Las claves son de ejemplo, el laboratorio no se conecta a nada y no mira tu computadora.

Necesitás Python 3.9 o posterior, que ya trae SQLite. No hacen falta internet, cuentas, ser root ni una máquina virtual. Ocupa unos 5 MB. Las pruebas automáticas del repositorio corren en Ubuntu. También se corrió en macOS. No se probó en Windows.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `incidente.py` | Arma el incidente, da las entregas, hace lo que le pedís a Iván, muestra y restaura copias, y al final abre la respuesta. |
| `leer.py` | Lee la imagen sin montarla. Es el de la clase 5, con `buscar` y `libres`. |
| `revisar.py` | Corre las pruebas. |
| `textos/` | La tabla de niveles y quién es quién. |
| `escena.py`, `respuesta.py` | **Tienen todas las respuestas.** Abrilos después de terminar. |
| `accesos.py`, `disco.py`, `comun.py` | Las credenciales, cómo se escribe la imagen y cómo se lee cada archivo. |
| `solucion/` | Una entrega completa del incidente 13, en español y en inglés. Para después. |

`probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 incidente.py preparar 13
python3 incidente.py entrega 1
python3 incidente.py actuar
python3 revisar.py
```

`preparar 13 en` lo prepara en inglés. Con Bash también sirven `bash preparar.sh 13` y `bash check.sh`. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

**Pedir una medida:** `python3 incidente.py actuar mirar`. Cada una lleva cinco minutos, desde las 13:05 UTC. No se puede volver atrás: si te arrepentís, anotalo y seguí, o prepará el incidente de nuevo.

**Leer la imagen.** Conviene trabajar sobre una copia:

```sh
cp trabajo/entrega-2/original.img trabajo/copia.img
python3 leer.py fls trabajo/copia.img > trabajo/fechas.txt
python3 leer.py mactime trabajo/fechas.txt > trabajo/cronologia.csv
python3 leer.py buscar trabajo/copia.img PALABRA
python3 leer.py icat trabajo/copia.img INODO
```

`INODO` es el número de la columna `Meta` de `cronologia.csv`, y el que `buscar` muestra adelante de cada renglón. En `Type`, `m` es la fecha de contenido; `a`, la de acceso; `c`, la de metadatos, y `b`, la de creación. Sleuth Kit usa los mismos nombres; con esta imagen no lo probamos.

## Cómo se escribe cada cosa

- **`bitacora.csv`:** `numero`, `hora_hecho`, `hora_anotado`, `quien`, `tipo`, `que`, `motivo`, `evidencia` y `corrige`. En `tipo` va `hecho`, `decision`, `accion` o `pregunta`. Las horas, así: `2027-11-11T13:05:00Z`. Si no sabés cuándo pasó, en `hora_hecho` va `no se sabe`.
- **`linea.csv`:** `numero`, `hora`, `hecho`, `fuente`, `cita`, `se_deduce` y `falta`. `fuente` es un camino de la imagen, como `/var/log/auth.log`; `fechas`, y entonces la cita es el camino del archivo; o el nombre de un texto de una entrega. Con `…` podés saltear una parte del medio de la cita.
- **`expediente.txt`:** una frase o más después de cada nombre. Puede seguir en el renglón de abajo.
- **`agenda.csv`:** los ocho socios, uno por renglón, con el día que corresponde.
- **`memoria.jsonl`:** las notas que quedan, enteras y sin cambios.
- **`plan.txt`:** un paso por renglón. Una clave o un token van en tres: `crear`, `entregar` y `anular`. Una contraseña, en uno: `cambiar`. Una sesión, `cerrar`. Lo que no usa nadie, solo `anular`.
- **`decisiones.csv`:** `cargar`, `no-cargar`, `ya-esta` o `dudosa`, y el motivo.
- **`reparado/`:** la configuración que va al equipo.

Si un texto lleva una coma, va entre comillas dobles.

## Qué revisa `revisar.py`

`python3 revisar.py` corre las pruebas de lo que ya llegó. Con un nombre atrás corre una sola.

| Prueba | Qué mira |
| --- | --- |
| `bitacora` | Que esté completa, numerada y en orden, y que lo anotado antes de la última entrega no haya cambiado |
| `linea` | Que cada cita esté en su fuente |
| `hash` | Que `original.img`, y tus copias en `trabajo/`, sean iguales a la que hizo Iván |
| `agente` | Que la agenda y la memoria no conserven nada de la orden ajena ni pisen lo que cambió una persona |
| `accesos` | Con tu plan, qué abre todavía quien entró y quién se queda sin trabajar. En `reparado/`, qué deja volver y qué cambio pedido falta |
| `base` | Las cuotas y los pagos de `nueva.db` contra lo que está confirmado |

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. **No dice si acertaste por dónde entraron ni lee tus motivos:** eso lo comparás vos con la respuesta.

**Lo que simula.** `plan.txt` no cambia ninguna credencial: el programa calcula qué pasaría. Supone que quien entró tiene todo lo que root puede leer en `socios`, y que va a leer lo nuevo apenas pueda. Anular `ssh-vieja` en el plan y sacarla de `reparado/` son dos cosas, como en un equipo de verdad. **No dice que un equipo esté limpio:** mira solo lo que hay acá.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **«Antes de pedir más, anotá…»**: desde la última entrega no agregaste ninguna entrada a la bitácora.
- **«tiene N columnas»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles.
- **«cambiaste entradas anteriores…»**: si arreglaste la forma, está bien. Si cambiaste lo que decía, volvé a ponerlo y agregá otra entrada. La versión anterior está en `bitacora-al-cerrar.csv`, en la carpeta de la entrega.
- **«no encontré la cita»**: copiá un pedazo de un solo renglón, sin cambiarle nada.
- **«copia.img es distinta»**: algo escribió en ella. Anotá qué corriste, borrala y copiala otra vez.
- **«No entiendo…»** en `plan.txt`: va un verbo y una sola credencial por renglón, con el nombre de `inventario.csv`.
- **`cp` creó `reparado/referencia/`**: ya existía `reparado/`. Cambiale el nombre y copiá de nuevo.
- **«esto no lo explica ningún trabajo»**: puede ser algo ajeno, o una copia que dejó tu editor, como `respaldo.sh~`.
- **«no está guardado en UTF-8»**: volvé a guardar el archivo con esa opción del editor.
- **Una planilla cambió las horas:** abrí los `.csv` con un editor de texto.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal, con un usuario común y en menos de un minuto. Arma 60 incidentes con números fijos y comprueba que los archivos digan lo que dice la respuesta. Si está `e2fsck`, revisa doce imágenes. Después hace la práctica de punta a punta: la solución publicada en los dos idiomas, otras nueve entregas válidas y las que tienen errores previsibles, que tienen que rechazarse. También comprueba que las salidas citadas en la clase sean las que salen. No toca `trabajo/`.
