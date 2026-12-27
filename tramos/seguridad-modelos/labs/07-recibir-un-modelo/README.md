# Recibir un modelo sin ejecutar nada

Caso ficticio. La Red de Ludotecas Perinola Violeta quiere usar un modelo que publica una cooperativa. Acá están los archivos que llegaron y los programas para mirarlos y compararlos sin cargarlos.

**Todo es inventado e inofensivo:** los modelos tienen ocho números. `pesos-2.pkl`, si alguien lo cargara, mostraría un saludo y nada más. No hace falta cargarlo.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `trabajo/pickles/` | Los pesos en dos archivos pickle |
| `trabajo/publicado/` | La carpeta que publica la cooperativa, versión 1.4 |
| `trabajo/copias/` | Cinco copias de esa carpeta, cada una con su manifiesto. Cuatro están alteradas |
| `trabajo/comparar.py` | Tu función. La crea `preparar.sh`, a partir de `plantilla.py` |
| `trabajo/respuestas.txt` | La hoja para anotar los resultados |
| `cabecera.py` | Muestra un safetensors: el largo de la cabecera, la cabecera y los números |
| `manifiesto.py` | Hace un manifiesto, lo verifica con tu función y calcula su hash |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `armar.py` | Cómo se armaron los archivos. Leelo recién al terminar |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                                          # arma trabajo/; no pisa una que ya esté
python3 -m pickletools trabajo/pickles/pesos-1.pkl        # lista las instrucciones, sin cargar
python3 cabecera.py trabajo/publicado/modelo.safetensors  # muestra la cabecera y los números
python3 manifiesto.py hacer trabajo/publicado             # escribe MANIFIESTO.txt en esa carpeta
python3 manifiesto.py hash trabajo/publicado              # el SHA-256 de ese MANIFIESTO.txt
python3 manifiesto.py verificar trabajo/copias/copia-1    # compara la carpeta con su manifiesto
python3 ronda.py                                          # la ronda de la parte 6
bash check.sh pickles                                     # revisa la parte 2; también: cabecera, manifiesto, ronda
```

**No uses `python3 -m pickle`:** se parece, y carga el archivo. Corré todo desde esta carpeta, no desde adentro de una que recibiste.

`preparar.sh` arma una ronda al azar; `bash preparar.sh 11` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-11 bash preparar.sh 11`, y también `TRABAJO=trabajo-11` antes de `python3 ronda.py` o `bash check.sh`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`:

```text
llama: pesos-9                  el archivo que llama a una función
funcion: abs                    el nombre de la función
renglon: 95                     el número que está adelante de REDUCE
cabecera: 80                    bytes; lo mismo en datos y total
publicado: 91d0…                los 64 dígitos del hash del manifiesto que hiciste
copia-1: cambiado: notas.txt    igual, cambiado, falta o sobra, y el archivo
otro-camino: copia-7            la copia o copias con otro hash en su manifiesto
ronda-A: sí, pedida             sí o no; y pedida, otra, ninguna o no se sabe
```

En `copia-1` a `copia-5` va lo que dice `manifiesto.py verificar`, con el manifiesto de esa copia. Lo que descubras con el hash publicado va en `otro-camino`.

En la ronda:

- **sí o no:** si el archivo llama a una función al cargarse;
- **pedida:** su hash es el que la página muestra para la versión que se pidió;
- **otra:** es el que muestra para otra versión;
- **ninguna:** la página muestra hashes y no es ninguno;
- **no se sabe:** la página no muestra ninguno.

## Qué revisa y qué no

`check.sh` arma los archivos de nuevo, en una carpeta aparte, y compara. A `comparar` la prueba con las cinco copias y con otros casos: tiene que devolver tres listas de nombres, en este orden: `cambiados`, `faltan`, `sobran`. No importa cómo la escribas ni en qué orden estén los nombres.

No lee tu tabla, tu regla ni tu nota. Para eso están el prompt y la lista de la parte 5.

El manifiesto de la clase es simple y no está firmado. `cabecera.py` solo entiende números F32: no sirve para un modelo de verdad.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **Cargaste `pesos-2.pkl` sin querer:** mostró un saludo y nada más. Con un archivo ajeno no lo sabrías de antemano.
- **«Python no lo entiende»:** mirá el renglón que nombra y el anterior. Suele faltar un paréntesis o los dos puntos del `for` o del `if`. Con `indent`, sobran o faltan espacios al comienzo.
- **«tiene que devolver tres listas»:** `return cambiados, faltan, sobran` va al final, alineado con el primer `for`.
- **«Tu función comparar falló: KeyError»:** pediste el hash de un nombre que no está en ese diccionario. Preguntá antes con `if nombre in hallado`.
- **En una copia sobra `.DS_Store`:** lo crea macOS al abrir la carpeta con Finder. La comparación tiene razón: es un archivo de más. Borralo y verificá de nuevo.
- **Cambiaste algo en `trabajo/`:** cambiale el nombre a la carpeta, corré `bash preparar.sh` y copiá tu `comparar.py` y tu `respuestas.txt` a la nueva. La ronda va a ser otra, salvo que pongas el número que dice el primer renglón de tu hoja.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Carga los dos pickle que acaba de armar para comprobar que son inofensivos, prueba el lector con archivos mal hechos, otras funciones que valen y otras que no, y resuelve trescientas rondas.
