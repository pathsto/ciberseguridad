# El segundo factor: códigos y passkeys

Caso ficticio. Un centro de anillado de aves tiene un panel donde se cargan los registros. Sirve para calcular códigos temporales y compararlos con los del RFC 6238, y para completar lo que hace el servidor cuando le llega un código o la respuesta de una passkey. Todo pasa en tu computadora: no abre conexiones, no usa tu teléfono y no crea cuentas.

Necesitás Python 3.9.2 o posterior, en Linux, macOS o Windows. Las partes 1 y 3 no usan nada más. Las partes 4, 5 y 6 usan además la biblioteca [cryptography](https://cryptography.io/en/stable/), porque la biblioteca estándar de Python no comprueba firmas ES384.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `totp.py` | Calcula códigos temporales. Le falta un renglón: lo escribís vos. |
| `apendice_b.py` | Compara `totp.py` con los 18 valores del apéndice B del RFC 6238. |
| `codigos.py` | Decide si acepta un código. Le faltan dos cosas: las escribís vos. |
| `diez_respuestas.py` | Arma diez respuestas de passkeys y las muestra. |
| `decidir.py` | Decide si acepta la respuesta de una passkey. Le faltan siete pasos: los escribís vos. |
| `sitio_falso.py` | Prueba el mismo engaño contra tus dos comprobaciones. |
| `check.py` y `check.sh` | Le mandan casos nuevos a tus programas y dicen cuáles revisar. |
| `passkeys.py` | Lo que comparten los demás, con la función que comprueba la firma. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

**No lo uses en un sitio de verdad.** `passkeys.py` simula el dispositivo y deja afuera controles que una biblioteca mantenida sí hace. Está para entender qué se comprueba.

## Instalarlo

Las partes 1 y 3 no necesitan este paso. Para las otras, elegí una opción.

**En Debian 13**, la biblioteca viene como paquete:

```sh
sudo apt install python3-cryptography
```

Después usá `python3` donde la clase dice `python`.

**En cualquier sistema**, en un entorno virtual: una carpeta con su propio Python, donde se instalan bibliotecas sin tocar el resto. Desde esta carpeta, un comando por renglón. En Linux y macOS:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "cryptography>=43.0.0"
```

En Windows, con PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "cryptography>=43.0.0"
```

En cada terminal nueva hay que volver a activar el entorno con el segundo comando. Al terminar la clase, borrá la carpeta `trabajo`.

## Si algo falla

- **`python` no se encuentra**: antes de activar un entorno, en Linux y macOS se escribe `python3`, y en Windows, `py`. Si tampoco está, falta Python: se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: falta el paquete `python3-venv`. Instalalo con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí. En Debian 13 también podés usar la primera opción.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice `No matching distribution found`**: mirá `python --version`. Si es 3.9.2 o posterior, puede que tu equipo no tenga un instalador preparado, o que no haya Internet. Seguí por la vía sin instalar.
- **«No encuentro la biblioteca cryptography»**: el entorno no está activado, o falta instalarla.
- **«No pude leer uno de tus programas»**: hay un error de escritura. El final del mensaje dice cuál y en qué renglón. Los renglones de `if` terminan en dos puntos, y lo de adentro va con cuatro espacios más.
- **Rompiste un programa y no sabés cómo volver**: bajá otra vez el archivo original y empezá de nuevo solo con ese.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Prueba varias soluciones que valen y varias que no. La parte de passkeys la hace dos veces, en entornos virtuales: con cryptography 43.0.0, la versión de la que parte el paquete de Debian 13, y con la más nueva. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
