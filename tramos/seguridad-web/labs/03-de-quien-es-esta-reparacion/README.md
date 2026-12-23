# ¿De quién es esta reparación?

Caso ficticio. Un taller de reparaciones tiene una aplicación donde cada cliente ve lo suyo. Alma y Bruno son dos clientes inventados. La reparación 4 es de Bruno, y Alma llega a ella por varios caminos. Sirve para encontrarlos, cerrarlos en un solo lugar y dejar pruebas que avisen si alguno se vuelve a abrir.

Todo pasa en tu computadora, con datos inventados. Las pruebas usan el cliente de prueba de Flask, que no abre ningún puerto. No hay página de ingreso: cada prueba dice con qué cuenta entra.

Necesitás Python 3.10 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar [Flask](https://flask.palletsprojects.com/en/stable/).

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `taller.py` | La aplicación. Tiene los caminos abiertos y un lugar común sin escribir: `reparaciones_de`. La arreglás vos. |
| `pruebas.py` | Tus pruebas. Trae dos completas, para tomar de modelo. |
| `recorrer.py` | Recorre ocho caminos a la reparación 4, desde las dos cuentas, y muestra qué recibe cada una. |
| `enlaces.py` | Una copia chica, sin el arreglo, que cambia los números por textos al azar. |
| `check.py` y `check.sh` | Prueban tu `taller.py` con cuentas nuevas y después prueban tus pruebas. |
| `datos.py` | Crea la base de prueba. No hace falta cambiarlo. |
| `sin_arreglo.py` | La copia original de `taller.py`. No la cambies: `check.py` la usa. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Instalarlo

En Linux o en macOS, desde esta carpeta, un comando por renglón:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install "Flask==3.1.*"
```

En Windows, con PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install "Flask==3.1.*"
```

En cada terminal nueva hay que volver a activar el entorno con el segundo comando.

## Qué deja afuera

- Quien repara y quien coordina necesita ver reparaciones ajenas. Eso va por otra regla, que esta copia no trae.
- La sesión es la cookie firmada de Flask, y las pruebas la escriben directamente. Alcanza para esta práctica. No publiques esta aplicación ni la pongas en una red.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: instalá el paquete con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **`pip` dice `externally-managed-environment`**, o **`No module named 'flask'`**: el entorno no está activado. Repetí el segundo comando.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice `No matching distribution found`**: mirá `python --version`; hace falta 3.10 o posterior. Si la versión alcanza, puede que no haya Internet: seguí por la vía sin instalar.
- **`NotImplementedError: Falta escribir reparaciones_de`**: una ruta ya usa el lugar común y todavía no lo escribiste.
- **`Incorrect number of bindings supplied`**: la cantidad de «?» no coincide con la de valores. Acordate de que la cuenta también es un valor, y de que uno solo va así: `(numero,)`.
- **`SyntaxError` o `IndentationError`**: hay un error de escritura. El mensaje dice en qué renglón.
- **Querés empezar `taller.py` de nuevo**: copiá `sin_arreglo.py` con el nombre `taller.py`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces a la vez, en dos entornos virtuales: con la versión más nueva de Flask 3.1 y con la 3.1.0. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga Flask y no instala nada.
