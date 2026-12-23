# Órdenes firmadas para un agente

Caso ficticio. Una oficina firma órdenes para `riego-norte`, un agente que abre compuertas. Sirve para predecir qué firmas pasan, ver qué no dice una firma que pasa y completar el programa que decide. Todo pasa en tu computadora: no abre conexiones y ninguna compuerta se mueve.

Necesitás Python 3.9.2 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar la biblioteca [cryptography](https://cryptography.io/en/stable/). No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `primera_firma.py` | Firma una orden y la comprueba. No guarda nada. |
| `claves.py` | Crea tres pares de claves de prueba y la lista de claves permitidas, en `trabajo/claves/`. |
| `seis_casos.py` | Arma seis mensajes y dice si pasa la firma de cada uno. |
| `mac_o_firma.py` | Muestra quién puede fabricar un mensaje con un MAC y con una firma. |
| `agente.py` | Decide si cumple una orden. Le faltan tres pasos: los escribís vos. |
| `check.py` y `check.sh` | Le mandan once órdenes nuevas a tu `agente.py` y dicen cuáles revisar. |
| `firmas.py` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

`seis_casos.py --usar-adjunta` comprueba con la clave que trae el mensaje. Es **inseguro** a propósito, para ver qué pasa. No lo copies en un programa tuyo.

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

`claves.py` guarda las claves privadas sin cifrar, para que el laboratorio sea corto. Son de prueba: no las uses para nada más ni las subas a ningún lado. En Linux y macOS solo tu usuario puede leerlas. Al terminar, borrá la carpeta `trabajo`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: falta el paquete `python3-venv`. Instalalo con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice que no encuentra una versión que sirva (`No matching distribution found`)**: mirá `python --version`. Hace falta 3.9.2 o posterior. Si la versión alcanza, puede que tu equipo no tenga un instalador preparado, o que no haya Internet: seguí por la vía sin instalar.
- **«No encuentro ML-DSA en la biblioteca cryptography»**: el entorno no está activado, o falta instalar la biblioteca. Mirá la versión con `python -m pip show cryptography`.
- **«Faltan las claves»**: corré `python claves.py`.
- **«Ya hay claves en trabajo/claves»**: ya las creaste. Seguí con el próximo paso.
- **«No pude leer agente.py»**: hay un error de escritura. El final del mensaje dice cuál y en qué renglón. Los renglones de `if` terminan en dos puntos, y lo de adentro va con cuatro espacios más.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces: con la versión más nueva de la biblioteca y con la 48.0.1, instaladas en dos entornos virtuales. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga la biblioteca y no instala nada.
