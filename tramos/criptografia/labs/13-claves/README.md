# Un depósito donde cada archivo tiene su clave

Caso ficticio. Una cooperativa que busca trufas guarda cifrado dónde está cada trufera, el lugar donde crecen, y cuánto dio. Estos programas arman ese depósito, cambian sus claves y muestran qué abre quien se llevó una copia. Todo queda en tu computadora: ninguno abre conexiones ni lee archivos fuera de esta carpeta.

Necesitás Python 3.9.2 o posterior y conexión para instalar una biblioteca. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `claves.py` | Las funciones que cifran y abren. Tres están sin terminar: es el que vas a completar, en una copia. |
| `deposito.py` | Lee y escribe los archivos del depósito con las funciones de tu copia. También simula una copia robada. |
| `agente.py` | Un encargo hecho de dos formas: con la clave en la mano o pidiendo cada operación. No usa ningún modelo. |
| `comprobar.py` | Prueba tu copia con claves y textos distintos en cada corrida. `check.sh` lo llama por vos. |

`probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

`deposito.py` escribe en tres carpetas adentro de `trabajo/`: `deposito`, con los archivos cifrados; `llavero`, con las claves maestras; y `afuera`, con lo que se llevó la copia robada. **Es una simulación:** las claves del llavero están sin cifrar y al lado del depósito. No guardes nada tuyo ahí.

## Instalar

Se hace una sola vez, desde esta carpeta. En Linux o en una Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python -c "import cryptography; print(cryptography.__version__)"
```

En Windows, con PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python -c "import cryptography; print(cryptography.__version__)"
```

El último comando muestra la versión: tiene que ser 48.0.1 o posterior. La parte 1 de la práctica explica cada comando.

## Usarlo

```sh
mkdir trabajo
cp claves.py trabajo/
.venv/bin/python deposito.py crear
.venv/bin/python deposito.py ver
.venv/bin/python comprobar.py
```

`crear` funciona recién cuando completaste `guardar` en tu copia. `.venv/bin/python deposito.py`, sin nada más, muestra todas las órdenes. En Windows escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`. Lo demás es igual. `bash check.sh` hace lo mismo que el último comando.

## Si algo falla

- **`ensurepip is not available`**: en Debian y Ubuntu falta un paquete. Instalalo con `sudo apt install python3-venv`, borrá la carpeta `.venv` y empezá de nuevo.
- **`No matching distribution found`**: no hay un instalador listo para tu Python o tu sistema. Mirá `python3 --version`: hace falta 3.9.2 o posterior. Si es ese o más nuevo, probá `.venv/bin/python -m pip install --upgrade pip` y repetí la instalación.
- **Un error de conexión**: `pip` descarga la biblioteca de internet. Probá con otra red.
- **`No module named 'cryptography'`**: corriste el programa con otro Python. Usá el de `.venv`.
- **`can't open file` o `No such file or directory`**: la terminal está en otra carpeta. Volvé a esta con `cd`.
- **`Falta completar…`**: esa función de tu copia todavía devuelve `None`, o le falta el `return`.
- **Un error largo después de tocar `claves.py`**: leé la última línea, que dice qué pasó, y el número de línea que aparece justo antes. Si termina en `InvalidTag`, una clave o un nombre no es el que se usó al cifrar.
- **El depósito quedó sin poder abrirse**: corregí tu copia, corré `comprobar.py` y después `deposito.py crear`, que reemplaza todo por un depósito nuevo.
- **No se pudo instalar**: hacé la práctica con las salidas guardadas, que están al final de la consigna.

## Borrar todo

Al terminar, borrá la carpeta `.venv`. La biblioteca estaba ahí adentro y no queda nada instalado en el sistema. `trabajo/` es tuya: guardala si querés conservar tu solución.

## Mantenimiento

`bash probar.sh` instala la biblioteca con el mismo comando en una carpeta temporal, hace la práctica de punta a punta y la repite con la 48.0.1, la versión más vieja que admite la clase. Prueba también quince copias mal o distinto resueltas. Necesita red. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada. `TRABAJO=/otra/carpeta` cambia dónde escribe `deposito.py`.
