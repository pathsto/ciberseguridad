# Un canal con buenas piezas y varias fallas

Caso ficticio. Un taller corta rompecabezas de madera. La oficina le manda cada molde a `sierra-1`, el agente que maneja la máquina, por una carpeta donde escribe también gente de afuera. Acá escribís una tabla de pruebas, encontrás las fallas del canal y lo corregís sin agregar claves ni algoritmos. Todo queda en tu computadora: ninguno de los programas abre conexiones y ninguna sierra se mueve.

**`entrega/canal.py` tiene fallas a propósito. No lo uses para proteger nada.**

Necesitás Python 3.9.2 o posterior y conexión para instalar una biblioteca. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `entrega/canal.py` | El canal con fallas. Lo corregís en tu copia, `trabajo/canal.py`. |
| `entrega/tabla.txt` | La tabla vacía. La completás en `trabajo/tabla.txt`. |
| `ensayar.py` | Corre las once filas con tu canal y las compara con tu tabla. |
| `comprobar.py` | Prueba tu canal con envíos nuevos y revisa tu tabla. `check.sh` lo llama por vos. |
| `comun.py` | Cifrar, firmar y calcular huellas. No hace falta cambiarlo. |

`probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica. `comprobar.py` dice qué motivos valen en cada fila. No abras ninguno de los tres antes de terminar.

## Instalar

Se hace una sola vez, desde esta carpeta. En Linux o en una Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python -c "import cryptography; print(cryptography.__version__)"
cp -r entrega trabajo
```

En Windows, con PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python -c "import cryptography; print(cryptography.__version__)"
cp -r entrega trabajo
```

El tercer comando muestra la versión: tiene que ser 48.0.1 o posterior.

## Usarlo

```sh
.venv/bin/python ensayar.py --ver
.venv/bin/python ensayar.py
.venv/bin/python ensayar.py --reiniciar
.venv/bin/python comprobar.py
```

En Windows escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`. Lo demás es igual. `bash check.sh` hace lo mismo que el último comando.

`ensayar.py` contesta una de tres cosas por fila:

- `igual`: el resultado y el motivo son los que escribiste.
- `MOTIVO`: la sierra rechazó, pero por otra cosa.
- `DISTINTO`: aceptó lo que esperabas rechazar, o al revés.

Cada corrida crea claves nuevas en memoria y no guarda ninguna.

## Qué mira el verificador

- **Tu canal:** que acepte los envíos buenos y rechace los malos por un motivo que corresponda. Hay más de una manera de hacerlo bien. Usa `preparar`, `recibir` y los campos `texto`, `firma`, `clave` y `cifrado`: no les cambies el nombre. `recibir` tiene que devolver un diccionario con `titulo` y `molde`.
- **Tu tabla:** que cada fila diga lo que corresponde a un canal bien hecho y coincida con el tuyo.

El renglón de «dato» informa y no cuenta como error.

## Si algo falla

- **`ensurepip is not available`**: en Debian y Ubuntu falta un paquete. Instalalo con `sudo apt install python3-venv`, borrá la carpeta `.venv` y empezá de nuevo.
- **`No matching distribution found`**: no hay un instalador listo para tu Python o tu sistema. Mirá `python3 --version`: hace falta 3.9.2 o posterior. Si es ese o más nuevo, probá `.venv/bin/python -m pip install --upgrade pip` y repetí la instalación.
- **Un error de conexión**: `pip` descarga la biblioteca de internet. Probá con otra red.
- **`No encuentro HPKE y ML-DSA`**: corriste el programa con otro Python, o la biblioteca es vieja. Usá el de `.venv`.
- **`can't open file` o `No such file or directory`**: la terminal está en otra carpeta. Volvé a esta con `cd`.
- **`Primero escribí tu predicción`**: el mensaje nombra las filas vacías o con una palabra que no es una de las opciones.
- **`No pude leer canal.py`**: hay un error de escritura. El final del mensaje dice cuál y en qué renglón.
- **Una fila dice `un error, KeyError: 'vence'`**, o con otro nombre: el programa busca ese dato en un lugar donde ya no está.
- **Tu canal quedó peor y no sabés por qué**: copiá de nuevo el original con `cp entrega/canal.py trabajo/` y rehacé los arreglos de a uno.
- **No se pudo instalar**: hacé la práctica con las salidas guardadas, que están al final de la consigna.

## Borrar todo

Al terminar, borrá la carpeta `.venv`. La biblioteca estaba ahí adentro y no queda nada instalado en el sistema. `trabajo/` es tuya: guardala si querés conservar tu solución.

## Mantenimiento

`bash probar.sh` instala la biblioteca con el mismo comando en una carpeta temporal, hace la práctica de punta a punta y la repite con la 48.0.1, la versión más vieja que admite la clase. Prueba también canales y tablas mal o distinto resueltos. Necesita red. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
