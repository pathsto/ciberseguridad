# Archivos que suben otras personas

Caso ficticio. Un taller de reparaciones tiene una aplicación donde cada cliente puede agregar fotos y presupuestos a lo suyo. Alma y Bruno son dos clientes inventados. La aplicación guarda cada archivo con el nombre que trae y lo devuelve con el tipo que dice ser. Sirve para ver qué sale mal, arreglarlo y dejar pruebas que avisen si vuelve a pasar.

Todo pasa en tu computadora, con datos inventados. Los archivos de prueba los genera un programa y son inofensivos. No hay página de ingreso: cada prueba dice con qué cuenta entra.

Necesitás Python 3.10 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar [Flask](https://flask.palletsprojects.com/en/stable/).

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `taller.py` | La aplicación, con las fallas. La arreglás vos |
| `pruebas.py` | Tus pruebas. Trae dos completas, para tomar de modelo |
| `generar.py` | Escribe los diez archivos de la práctica en `trabajo/archivos` |
| `recorrer.py` | Sube los diez archivos y muestra dónde queda cada uno y cómo vuelve |
| `rutas.py` | Muestra dónde cae un nombre al unirlo a una carpeta. No necesita Flask |
| `mirar.py` | Abre el taller en tu navegador, en `http://127.0.0.1:8018` |
| `check.py` y `check.sh` | Prueban tu `taller.py` con archivos nuevos y después prueban tus pruebas |
| `datos.py` | Crea la base y las carpetas. No hace falta cambiarlo |
| `sin_arreglo.py` | La copia original de `taller.py`. No la cambies: otros programas la usan |

`probar.sh` y `navegador.py` son para quien mantiene la clase, y `probar.sh` resuelve la práctica: no lo abras antes de terminar.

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

- Quien repara y quien coordina también necesitan ver los archivos. Eso va por otra regla, que esta copia no trae.
- `mirar.py` entra solo, con la cuenta de Alma, para que puedas mirar. Una aplicación de verdad no hace eso.
- No trae la defensa contra pedidos que la persona no quiso hacer (CSRF), que un formulario de subida también necesita.
- No abre las fotos para volver a escribirlas ni pasa un antivirus.
- El cupo se mira antes de guardar. Dos pedidos en el mismo instante pueden pasarse por un archivo.

No publiques esta aplicación ni la pongas en una red.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: instalá el paquete con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **`pip` dice `externally-managed-environment`**, o **`No module named 'flask'`**: el entorno no está activado. Repetí el segundo comando.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice `No matching distribution found`**: mirá `python --version`; hace falta 3.10 o posterior. Si la versión alcanza, puede que no haya Internet: seguí por la vía sin instalar.
- **`NotImplementedError: Falta escribir tipo_permitido`**: `subir` ya la usa y todavía no la escribiste.
- **`Address already in use`, al correr `mirar.py`**: otro programa usa el puerto 8018, quizás otra terminal con `mirar.py`. Cortala con Ctrl+C.
- **`FileNotFoundError` al subir**: la carpeta donde querés guardar no existe. La que ya está creada es `archivos/`.
- **`SyntaxError` o `IndentationError`**: hay un error de escritura. El mensaje dice en qué renglón.
- **Querés empezar `taller.py` de nuevo**: copiá `sin_arreglo.py` con el nombre `taller.py`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. La hace dos veces a la vez, en dos entornos virtuales: con la versión más nueva de Flask 3.1 y con la 3.1.0. También abre los archivos en Chrome y en Firefox con `navegador.py`, que necesita `chromedriver` y `geckodriver`. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga Flask y no instala nada.
