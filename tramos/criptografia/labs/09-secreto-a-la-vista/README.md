# Un secreto acordado a la vista de todos

Caso ficticio. Un barco de avistaje de ballenas y su base en la costa hablan por una radio que cualquiera puede escuchar, y que pasa por una repetidora ajena. Estos programas muestran cómo acuerdan un secreto y qué pasa si la repetidora cambia lo que viaja. Las tres partes están adentro de cada programa: ninguno abre conexiones ni lee otros archivos.

Necesitás Python 3.9.2 o posterior. Solo `encapsular.py` pide instalar una biblioteca, y para eso hace falta conexión. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace | ¿Pide la biblioteca? |
| --- | --- | --- |
| `numeros.py` | **Demostración insegura.** Un intercambio de Diffie-Hellman con los números que le des. | No |
| `adivinar.py` | Recupera el secreto de un intercambio propio probando todos los valores. | No |
| `encapsular.py` | Acuerda un secreto con ML-KEM-768 y, si querés, altera lo que viaja. | Sí |
| `camino.py` | **Demostración insegura.** La repetidora sustituye las claves públicas. Es el que vas a completar, en una copia. | No |
| `comprobar.py` | Prueba tu copia con números distintos en cada corrida. `check.sh` lo llama por vos. | No |

`probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usar los que no piden instalar

Desde esta carpeta:

```sh
python3 numeros.py 29 2 5 8
python3 adivinar.py 4
mkdir trabajo
cp camino.py trabajo/
python3 trabajo/camino.py
python3 comprobar.py
```

En Windows escribí `py` en lugar de `python3`. Lo demás es igual. `bash check.sh` hace lo mismo que el último comando.

## Instalar la biblioteca

Se hace una sola vez, desde esta carpeta. En Linux o en una Mac:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv/bin/python encapsular.py
```

En Windows, con PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install --only-binary=:all: "cryptography>=48.0.1"
.venv\Scripts\python encapsular.py
```

La parte 3 de la práctica explica cada comando.

## Si algo falla

- **`command not found: python3`**, o en Windows `py` no se reconoce: falta Python. Bajalo de [python.org](https://www.python.org/downloads/), instalalo y abrí una terminal nueva.
- **`can't open file` o `No such file or directory`**: la terminal está en otra carpeta. Volvé a esta con `cd`.
- **`ensurepip is not available`**: en Debian y Ubuntu falta un paquete. Instalalo con `sudo apt install python3-venv`, borrá la carpeta `.venv` y empezá de nuevo.
- **`No matching distribution found`**: no hay un instalador listo para tu Python o tu sistema. Mirá `python3 --version`: hace falta 3.9.2 o posterior. Si es ese o más nuevo, probá `.venv/bin/python -m pip install --upgrade pip` y repetí la instalación.
- **Un error de conexión**: `pip` descarga la biblioteca de internet. Probá con otra red.
- **`No module named 'cryptography'`**: corriste `encapsular.py` con otro Python. Usá el de `.venv`.
- **`IndentationError` o `TabError`** en tu copia: una línea tiene espacios de más o de menos, o usaste la tecla Tab. Adentro de una función van cuatro espacios.
- **Otro error largo**: leé la última línea, que dice qué pasó, y el número de línea que aparece justo antes. Si no lo encontrás, copiá de nuevo `camino.py` y empezá otra vez.
- **No se pudo instalar**: hacé la parte 3 con las salidas guardadas, que están al final de la consigna. Las demás no necesitan la biblioteca.

## Borrar todo

Al terminar, borrá la carpeta `.venv`. La biblioteca estaba ahí adentro y no queda nada instalado en el sistema. `trabajo/` es tuya: guardala si querés conservar tu solución.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta. Las partes sin biblioteca corren con el Python del sistema. Después instala `cryptography` con el mismo comando en una carpeta temporal, corre `encapsular.py` y lo repite con la 48.0.1, la versión más vieja que admite la clase. Prueba también el verificador con cuatro copias correctas y once equivocadas o a medio hacer. Necesita red. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
