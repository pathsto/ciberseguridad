# Un secreto, varias claves

Caso ficticio. Un tren turístico a vapor guarda cifradas dos planillas: la de pasajeros y la de la caldera. Estos programas muestran qué se abre si se filtra una clave, y qué pasa cuando el secreto es un PIN. Todo queda en tu computadora: ninguno abre conexiones ni lee otros archivos.

Necesitás Python 3.9.2 o posterior y conexión para instalar una biblioteca. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `caso.py` | El primer caso del apéndice A del RFC 5869, con los datos en blanco. Lo completás en una copia. |
| `tren.py` | Cifra las dos planillas y prueba qué abre quien se llevó una sola cosa. Es el que vas a corregir, en una copia. |
| `pin.py` | **Demostración insegura.** Saca una clave de un PIN que él mismo sortea, y lo encuentra. |
| `comprobar.py` | Prueba tu copia de `tren.py` con secretos distintos en cada corrida. `check.sh` lo llama por vos. |

`probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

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
cp caso.py tren.py trabajo/
.venv/bin/python trabajo/caso.py
.venv/bin/python trabajo/tren.py
.venv/bin/python trabajo/tren.py filtrar caldera
.venv/bin/python pin.py
.venv/bin/python comprobar.py
```

En Windows escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`, y copiá los archivos de a uno: `cp caso.py trabajo/` y `cp tren.py trabajo/`. Lo demás es igual. `bash check.sh` hace lo mismo que el último comando.

## Si algo falla

- **`ensurepip is not available`**: en Debian y Ubuntu falta un paquete. Instalalo con `sudo apt install python3-venv`, borrá la carpeta `.venv` y empezá de nuevo.
- **`No matching distribution found`**: no hay un instalador listo para tu Python o tu sistema. Mirá `python3 --version`: hace falta 3.9.2 o posterior. Si es ese o más nuevo, probá `.venv/bin/python -m pip install --upgrade pip` y repetí la instalación.
- **Un error de conexión**: `pip` descarga la biblioteca de internet. Probá con otra red.
- **`No module named 'cryptography'`**: corriste el programa con otro Python. Usá el de `.venv`.
- **`can't open file` o `No such file or directory`**: la terminal está en otra carpeta. Volvé a esta con `cd`.
- **`Faltan datos` o `ValueError` en `caso.py`**: falta completar algo, o quedó un `0x` o un paréntesis del RFC.
- **`TypeError` en `tren.py`**: el info tiene que estar en bytes. Fijate si falta `.encode()`.
- **Un error largo después de tocar `tren.py`**: leé la última línea, que dice qué pasó, y el número de línea que aparece justo antes. Si no lo encontrás, copiá de nuevo `tren.py` y empezá otra vez.
- **No se pudo instalar**: hacé la práctica con las salidas guardadas, que están al final de la consigna.

## Borrar todo

Al terminar, borrá la carpeta `.venv`. La biblioteca estaba ahí adentro y no queda nada instalado en el sistema. `trabajo/` es tuya: guardala si querés conservar tu solución.

## Mantenimiento

`bash probar.sh` instala la biblioteca con el mismo comando en una carpeta temporal, hace la práctica de punta a punta y la repite con la 48.0.1, la versión más vieja que admite la clase. Prueba también catorce copias resueltas mal o de otra manera. Necesita red. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
