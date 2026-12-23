# De la versión 1 a la versión 2

Caso ficticio. Un equipo de paleontología firma una ficha por cada hallazgo. La versión 1 del formato firma con Ed25519, una curva elíptica; la 2, con ML-DSA-65, poscuántica. Sirve para hacer que la base rechace las fichas de la versión 1 cuando ya no la permite, y para pasar el archivo viejo a la versión nueva sin arrastrar fichas alteradas. Todo pasa en tu computadora y no abre conexiones.

Necesitás Python 3.9.2 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar la biblioteca [cryptography](https://cryptography.io/en/stable/). No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `crear_fichas.py` | Crea las claves de prueba y cinco fichas viejas, en `trabajo/`. |
| `recibir.py` | Decide si la base acepta una ficha y lo prueba con seis mensajes. Le falta un paso: lo escribís vos. |
| `convertir.py` | Pasa las cinco fichas a la versión 2. Le falta un paso: lo escribís vos. |
| `check.py` y `check.sh` | Prueban tus dos programas con fichas nuevas y dicen qué casos revisar. |
| `formato.py` | Las dos versiones del formato y lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

El formato es un ejemplo para practicar el cambio de versión. No lo copies en un sistema real.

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

La versión 48.0.1 es la última con instalador para Mac con Intel y ya trae ML-DSA; `pip` elige sola la que corresponde a tu equipo. En cada terminal nueva hay que volver a activar el entorno con el segundo comando.

## Las claves privadas

`crear_fichas.py` guarda las claves privadas sin cifrar, para que el laboratorio sea corto. Son de prueba: no las uses para nada más ni las subas a ningún lado. En Linux y macOS solo tu usuario puede leerlas. Al terminar, borrá la carpeta `trabajo`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: falta el paquete `python3-venv`. Instalalo con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice que no encuentra una versión que sirva (`No matching distribution found`)**: mirá `python --version`. Hace falta 3.9.2 o posterior. Si la versión alcanza, puede que tu equipo no tenga un instalador preparado, o que no haya Internet: seguí por la vía sin instalar.
- **«No encuentro ML-DSA en la biblioteca cryptography»**: el entorno no está activado, o falta instalar la biblioteca. Mirá la versión con `python -m pip show cryptography`.
- **«Faltan las fichas»**: corré `python crear_fichas.py`.
- **«Ya hay fichas en trabajo/»**: ya las creaste. Seguí con el próximo paso.
- **«No pude leer recibir.py»** o **«No pude leer convertir.py»**: hay un error de escritura. El final del mensaje dice cuál y en qué renglón. El renglón de `if` termina en dos puntos, y lo de adentro va con cuatro espacios más.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces: con la versión más nueva de la biblioteca y con la 48.0.1, instaladas en dos entornos virtuales. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
