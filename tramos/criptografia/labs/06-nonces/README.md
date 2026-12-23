# Dos avisos con el mismo nonce

Caso ficticio. Un grupo cuida nidos de halcón y sus puestos mandan avisos cifrados por radio. Estos programas muestran qué puede leer quien escucha si un nonce se repite con la misma clave, y cuánto tarda en repetirse uno elegido al azar. Todo queda en tu computadora: ninguno abre conexiones.

Necesitás Python 3.9.2 o posterior. Para `avisos.py` hace falta además una biblioteca, que se instala con conexión. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace | Biblioteca |
| --- | --- | --- |
| `capturas/` | Cuatro grabaciones ya hechas, con la clave descartada | No |
| `recuperar.py` | Lee una captura. Le falta una función, que vas a completar en una copia | No |
| `comprobar.py` | Prueba tu copia con avisos distintos en cada corrida. `check.sh` lo llama por vos | No |
| `contar.py` | **Demostración.** Cuenta mensajes hasta que se repite un nonce corto al azar | No |
| `avisos.py` | **Demostración insegura.** Cifra dos avisos tuyos repitiendo el nonce | Sí |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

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

El último comando muestra la versión: tiene que ser 48.0.1 o posterior. Si no vas a usar `avisos.py`, alcanza con el primero.

## Usarlo

```sh
mkdir trabajo
cp recuperar.py trabajo/
.venv/bin/python trabajo/recuperar.py capturas/repetido.txt
.venv/bin/python comprobar.py
.venv/bin/python contar.py
.venv/bin/python contar.py 16 1000
.venv/bin/python avisos.py repetido "hoy sin novedad" "la escalera quedo en el galpon"
.venv/bin/python trabajo/recuperar.py
```

En Windows escribí `.venv\Scripts\python` en lugar de `.venv/bin/python`. Lo demás es igual. `bash check.sh` hace lo mismo que `comprobar.py`.

## Si algo falla

- **`ensurepip is not available`**: en Debian y Ubuntu falta un paquete. Instalalo con `sudo apt install python3-venv`, borrá la carpeta `.venv` y empezá de nuevo. O seguí sin entorno: escribí `python3` en lugar de `.venv/bin/python` y salteá `avisos.py`.
- **`No matching distribution found`**: no hay un instalador listo para tu Python o tu sistema. Mirá `python3 --version`: hace falta 3.9.2 o posterior. Si es ese o más nuevo, probá `.venv/bin/python -m pip install --upgrade pip` y repetí la instalación.
- **Un error de conexión**: `pip` descarga la biblioteca de internet. Probá con otra red.
- **`No module named 'cryptography'`**: la biblioteca no está, o corriste el programa con otro Python. Usá el de `.venv`.
- **`No encuentro …` o `can't open file`**: la terminal está en otra carpeta, o falta copiar `recuperar.py` a `trabajo`. Volvé a esta con `cd`.
- **`recuperar devuelve None`**: la función está sin completar, o hace la cuenta y le falta el `return`.
- **Un error largo después de tocar `recuperar.py`**: leé la última línea, que dice qué pasó, y el número de línea que aparece justo antes. Si no lo encontrás, copiá de nuevo `recuperar.py` y empezá otra vez.
- **No se pudo instalar**: hacé la práctica con las capturas, que no necesitan la biblioteca.

## Borrar todo

Al terminar, borrá la carpeta `.venv`. La biblioteca estaba ahí adentro y no queda nada instalado en el sistema. `trabajo/` es tuya: guardala si querés conservar tu solución.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal: primero sin la biblioteca y después con ella, instalada con el mismo comando de la clase. Repite la parte que la usa con la 48.0.1, la versión más vieja que admite la clase. Prueba también tres soluciones distintas que el verificador tiene que aceptar y cuatro que tiene que rechazar. Necesita red. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.

Las capturas se hicieron con `avisos.py` y avisos propios.
