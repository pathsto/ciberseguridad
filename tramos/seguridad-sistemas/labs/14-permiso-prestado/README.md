# Un permiso prestado

Caso ficticio. En Vivero Quintral, Irupé le pide a un agente que arme el borrador de los turnos de riego. Entre el agente y los archivos hay una puerta que decide cada acción. Sirve para escribir esa puerta, probar lo que rechaza y comparar dos registros. Todo pasa en tu computadora: ningún programa abre una conexión, ninguno usa un modelo y no hace falta una cuenta.

Necesitás Python 3.9.2 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar [PyJWT](https://pyjwt.readthedocs.io/en/stable/) y [cryptography](https://cryptography.io/en/stable/).

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `emisor.py` | Crea una clave de prueba y entrega cuatro permisos firmados. Los deja en `trabajo/` y muestra lo que dice cada uno. |
| `puerta.py` | Decide cada acción. Le faltan cinco pasos: los escribís vos. |
| `agente.py` | Un agente simulado, que intenta siempre las mismas diez acciones. En el medio, Irupé hace dos. |
| `pedir.py` | Le hace un solo pedido a tu puerta. |
| `check.py` y `check.sh` | Le hacen veintiún pedidos nuevos a tu `puerta.py` y dicen cuáles revisar. |
| `comun.py` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar. El `Dockerfile` también es solo para eso.

`agente.py` escribe y borra archivos inventados, solo adentro de `trabajo/archivos`. Los arma de nuevo en cada corrida.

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

En cada terminal nueva hay que volver a activar el entorno con el segundo comando. La versión 2.10.1 es la que trae Debian 13.

## El reloj y las claves

En el laboratorio siempre es el 18 de diciembre de 2026, entre las 10:00 y las 10:15. La hora de cada acción está escrita en `agente.py`: así ves vencer un permiso sin esperar, y la salida es la misma en todas las computadoras.

`emisor.py` no guarda la clave privada: firma los cuatro permisos y la olvida. La clave usa P-384 por ahora; no es poscuántica. Les falta `client_id`, que la norma pide en un token de acceso: acá repetiría un nombre. No sirven en ningún sistema. Al terminar, borrá la carpeta `trabajo`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando del entorno dice que `ensurepip` no está disponible**: falta el paquete `python3-venv`. Instalalo con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **`pip` dice `externally-managed-environment`**: el entorno no está activado. Repetí el segundo comando.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice `No matching distribution found`**: mirá `python --version`; hace falta 3.9.2 o posterior. Si la versión alcanza, puede que no haya Internet o que tu equipo no tenga un instalador preparado: seguí por la vía sin instalar.
- **«No encuentro PyJWT»**: el entorno no está activado, o falta instalar. En Debian 13, usá `python3`.
- **«Faltan los permisos»**: corré `python emisor.py`.
- **«Ya hay permisos en trabajo/»**: ya los emitiste. Seguí con el próximo paso.
- **«No pude leer puerta.py», `SyntaxError` o `IndentationError`**: hay un error de escritura. El final del mensaje dice cuál. Los renglones de `if` terminan en dos puntos, y lo de adentro va con cuatro espacios más.
- **`KeyError: 'act'` o `KeyError: 'scope'`**: tu programa leyó con corchetes un campo que ese permiso no trae. Usá `campos.get(…)`.
- **Querés empezar `puerta.py` de nuevo**: volvé a descomprimir el .zip en otra carpeta y copiá el original.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces a la vez, en dos entornos virtuales: con las versiones más nuevas y con las que trae Debian 13. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga las bibliotecas y no instala nada. El `Dockerfile` la corre en Debian 13 con sus paquetes y sin red.
