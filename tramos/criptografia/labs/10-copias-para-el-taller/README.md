# Copias cifradas para el taller

Caso ficticio. La notebook de viaje de un taller que restaura órganos de tubos cifra sus archivos para el taller. Tiene solo la clave pública: hace copias y no las puede abrir. Sirve para predecir qué abre y qué no, ver qué no dice una copia que abre y probar la recuperación. Todo pasa en tu computadora, en carpetas: no abre conexiones.

Necesitás Python 3.9.2 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar la biblioteca [cryptography](https://cryptography.io/en/stable/). No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `primera_copia.py` | Cifra un texto dos veces y lo abre. No guarda nada. |
| `preparar.py` | Crea las claves de prueba y tres archivos inventados, en `trabajo/`. Con `--claves-nuevas` cambia las claves del taller. |
| `hibrida.py` | Vuelve a armar la clave híbrida con sus dos partes. Le faltan dos pasos: los escribís vos. |
| `check.py` y `check.sh` | Prueban tu `hibrida.py` con claves nuevas y dicen qué revisar. |
| `respaldar.py` | Hace de notebook: cifra los tres archivos con la clave pública. |
| `abrir.py` | Hace de taller: abre las copias. Con `--con` y `--uso` prueba otras claves y otro info. |
| `tercero.py` | Hace de alguien de afuera, que escribe en la carpeta de copias y tiene la clave pública. |
| `comun.py` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Instalarlo

Desde esta carpeta, un comando por renglón. En Linux y macOS:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "cryptography>=48.0.1"
```

En Windows, con PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "cryptography>=48.0.1"
```

La versión 48.0.1 es la última con instalador para Mac con Intel y ya trae HPKE con la clave híbrida; `pip` elige sola la que corresponde a tu equipo. En cada terminal nueva hay que volver a activar el entorno con el segundo comando.

## Las claves privadas

`preparar.py` guarda las claves privadas sin cifrar, para que el laboratorio sea corto. Son de prueba: no las uses para nada más ni las subas a ningún lado. En Linux y macOS solo tu usuario puede leerlas. Al terminar, borrá la carpeta `trabajo`.

Las huellas que muestran los programas son los primeros 16 caracteres del SHA-256, para compararlas a ojo. Fuera de este laboratorio, una huella se compara entera.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: falta el paquete `python3-venv`. Instalalo con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice que no encuentra una versión que sirva (`No matching distribution found`)**: mirá `python --version`. Hace falta 3.9.2 o posterior. Si la versión alcanza, puede que tu equipo no tenga un instalador preparado, o que no haya Internet: seguí por la vía sin instalar.
- **«No encuentro HPKE con clave híbrida» o `No module named 'cryptography'`**: el entorno no está activado, o falta instalar la biblioteca. Mirá la versión con `python -m pip show cryptography`.
- **«No pude leer hibrida.py»**, o un error que termina en `SyntaxError` o `IndentationError`: hay un error de escritura. El mensaje dice cuál. Lo de adentro de cada función va con cuatro espacios.
- **«A hibrida.py le falta completar…»**: es la parte 3 de la práctica.
- **«Falta trabajo/…»**: ese archivo no está. Si es de `copias`, corré `python respaldar.py`. Si es de `tercero`, corré antes `python tercero.py llevarse`. Si es de `caja`, hacé la copia de la parte 5. En la parte 5 falta también a propósito.
- **«Ya hay un laboratorio en trabajo»**: ya lo creaste. Seguí con el próximo paso. Para empezar de cero, borrá las carpetas `taller`, `notebook`, `ajena`, `copias`, `recuperado`, `tercero` y `caja` de adentro de `trabajo`, y dejá `entorno`.
- **`UnicodeDecodeError` o letras raras después de editar `visitas.txt`**: guardalo como UTF-8 o escribilo sin acentos.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces: con la versión más nueva de la biblioteca y con la 48.0.1, instaladas en dos entornos virtuales. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
