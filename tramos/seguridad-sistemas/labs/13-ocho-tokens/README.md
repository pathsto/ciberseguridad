# Ocho tokens para una aplicación

Caso ficticio. Una federación de remo hace de proveedor de identidad, y la aplicación `botes` decide qué tokens acepta. Sirve para decidir a mano, escribir la comprobación y compararlas. Todo pasa en tu computadora: ningún programa abre una conexión ni necesita una cuenta.

Necesitás Python 3.9.2 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar [PyJWT](https://pyjwt.readthedocs.io/en/stable/) y [cryptography](https://cryptography.io/en/stable/).

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `proveedor.py` | Crea una clave de prueba, emite ocho tokens y los mezcla. Los deja en `trabajo/`. |
| `leer.py` | Muestra lo que dicen los tokens. No comprueba nada. |
| `comprobar.py` | Decide si `botes` acepta cada token. Le faltan tres pasos: los escribís vos. |
| `check.py` y `check.sh` | Le mandan quince tokens nuevos a tu `comprobar.py` y dicen cuáles revisar. |
| `comun.py` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar. El `Dockerfile` también es solo para eso.

## Instalarlo

**En Debian 13**, con los paquetes del sistema:

```sh
sudo apt install python3-jwt python3-cryptography
```

Donde la clase dice `python`, escribí `python3`.

**En otro Linux o en macOS**, desde esta carpeta, un comando por renglón:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
```

**En Windows**, con PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
```

En cada terminal nueva hay que volver a activar el entorno con el segundo comando.

La versión 2.10.1 es la que trae Debian 13. No uses la 2.10.0: comparaba mal el emisor, y la 2.10.1 lo corrigió.

## Las claves

`proveedor.py` no guarda ninguna clave privada: firma los ocho tokens y la olvida. Las claves usan P-384 por ahora; no es poscuántica. Los tokens no sirven en ningún sistema. Al terminar, borrá la carpeta `trabajo`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando del entorno dice que `ensurepip` no está disponible**: falta el paquete `python3-venv`. Instalalo con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **`pip` dice `externally-managed-environment`**: el entorno no está activado. Repetí el segundo comando.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice `No matching distribution found`**: mirá `python --version`; hace falta 3.9.2 o posterior. Si la versión alcanza, puede que no haya Internet o que tu equipo no tenga un instalador preparado: seguí por la vía sin instalar.
- **«No encuentro PyJWT»**: el entorno no está activado, o falta instalar. En Debian 13, usá `python3`.
- **«Faltan los tokens»**: corré `python proveedor.py`.
- **«Ya hay tokens en trabajo/»**: ya los emitiste. Seguí con el próximo paso. Si pasaron más de 28 días, los válidos están por vencer: borrá `trabajo/intento.json` y emití otros.
- **«No pude leer comprobar.py»**: hay un error de escritura. El final del mensaje dice cuál y en qué renglón. Los renglones de `except` y de `if` terminan en dos puntos, y lo de adentro va con cuatro espacios más.
- **Querés empezar `comprobar.py` de nuevo**: volvé a descomprimir el .zip en otra carpeta y copiá el original.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces a la vez, en dos entornos virtuales: con las versiones más nuevas y con las que trae Debian 13. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga las bibliotecas y no instala nada. El `Dockerfile` la corre en Debian 13 con sus paquetes y sin red.
