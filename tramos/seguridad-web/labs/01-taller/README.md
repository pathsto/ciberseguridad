# El taller de reparaciones

Caso ficticio. Un taller usa una aplicación web chica: quien es cliente carga una reparación, el personal técnico la toma, coordinación la asigna y un agente simulado la resume. Sirve para hacer su modelo de amenazas. Las personas y los datos son inventados.

Necesitás Python 3.10 o posterior, en Linux, macOS o Windows, e Internet una sola vez, para instalar [Flask](https://flask.palletsprojects.com/en/stable/). Todo pasa en tu computadora. Si preferís no instalar nada, leé los programas y usá las salidas guardadas al final de la práctica.

## Los archivos

| Archivo | Qué tiene |
| --- | --- |
| `app.py` | La aplicación y sus rutas. Es lo primero que vas a leer. |
| `informes.py` | Trabajos de la oficina que se sumaron después. |
| `agente.py` | El agente simulado: junta datos en un resumen, con reglas fijas y sin ningún modelo. |
| `apoyo.py` | Lo que usan las rutas: la base, la sesión, los permisos y el registro. |
| `base.sql` | Las cinco tablas. |
| `plantillas/` | Las páginas. |
| `pedir.py` | Le hace pedidos a la aplicación sin abrir ningún puerto y muestra qué cambió. |
| `rutas.py` | Lista las rutas que la aplicación atiende y revisa tus requisitos. |
| `requisitos.txt` | Donde escribís los tuyos. |

`check.sh` corre `rutas.py requisitos.txt`. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Lo que ofrece la aplicación

| Ruta | Para qué |
| --- | --- |
| `/entrar` | Entrar con nombre y contraseña |
| `/salir` | Cerrar la sesión |
| `/recuperar` | Pedir un enlace para cambiar la contraseña |
| `/restablecer/<token>` | Elegir otra contraseña con ese enlace |
| `/` | La lista de reparaciones |
| `/reparaciones/nueva` | Cargar una reparación |
| `/reparaciones/<int:numero>` | Ver una reparación y sus comentarios |
| `/reparaciones/<int:numero>/comentar` | Sumar un comentario |
| `/reparaciones/<int:numero>/tomar` | Quedarse con una reparación que nadie tomó |
| `/reparaciones/<int:numero>/asignar` | Decidir quién repara y cuánto cuesta |
| `/reparaciones/<int:numero>/estado` | Marcar si está en curso o lista |
| `/reparaciones/<int:numero>/resumir` | Pedirle un resumen al agente |

## Las personas

| Nombre | Rol en el código | Quién es |
| --- | --- | --- |
| `ana`, `beto` | `cliente` | Cargan reparaciones |
| `tere`, `nico` | `tecnico` | Reparan |
| `cora` | `coordinacion` | Asigna y pone el costo |

La contraseña de `ana` es `taller-practica-ana`, y así las demás. Son de práctica y están a la vista: no uses una así en nada tuyo.

## Instalarlo

**En Linux o macOS**, desde esta carpeta, un comando por renglón:

```sh
python3 -m venv trabajo/entorno
source trabajo/entorno/bin/activate
python -m pip install "Flask==3.1.*"
```

**En Windows**, con PowerShell:

```powershell
py -m venv trabajo\entorno
trabajo\entorno\Scripts\Activate.ps1
python -m pip install "Flask==3.1.*"
```

En cada terminal nueva hay que volver a activar el entorno con el segundo comando.

## Verlo en el navegador (optativo)

`python app.py` levanta la aplicación en `http://127.0.0.1:8018`. Esa dirección es tu propia computadora: otra no puede conectarse. Para cortarla, `Ctrl+C`. La práctica no lo necesita: `pedir.py` no usa el navegador ni abre un puerto.

La base queda en `trabajo/taller.db`. Los enlaces para cambiar la contraseña no se mandan por correo: se escriben en `trabajo/mensajes.txt`. Para empezar de cero, cortá la aplicación y borrá `trabajo/taller.db`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **En Debian o Ubuntu, el primer comando dice que `ensurepip` no está disponible**: instalá el paquete con `sudo apt install python3-venv`, borrá `trabajo/entorno` y repetí.
- **`pip` dice `externally-managed-environment`**: el entorno no está activado. Repetí el segundo comando.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Usá `trabajo\entorno\Scripts\python` en lugar de `python` en todos los comandos.
- **`pip` dice `No matching distribution found`**: mirá `python --version`; hace falta 3.10 o posterior. Si la versión alcanza, puede que no haya Internet: seguí por la vía sin instalar.
- **«No encuentro Flask»**: el entorno no está activado, o falta instalar.
- **En Git Bash, en Windows, la ruta sale cambiada**: esa terminal traduce lo que empieza con `/`. Usá PowerShell.
- **`Address already in use`** al correr `app.py`: ya la tenés abierta en otra terminal.
- **`NameError` o `IndentationError` después de editar `informes.py`**: revisá que el nombre esté en el renglón `from apoyo import …` y que lo de adentro de la función vaya con cuatro espacios.
- **Querés un archivo como vino**: volvé a descomprimir el .zip en otra carpeta y copialo.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir, con la última Flask 3.1 y, si encuentra Python 3.10, también con Flask 3.1.0. `PYTHON=/ruta/a/python bash probar.sh` usa un Python que ya tenga Flask y no instala nada. También comprueba que la tabla de rutas de este README siga siendo la que necesita la práctica.
