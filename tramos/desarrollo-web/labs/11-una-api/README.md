# Una API para los arreglos, en Flask

Caso ficticio. La aplicación de una cooperativa de vivienda ya tiene páginas, cuentas y permisos. Escribís su contrato y su API, y la usás desde un botón de la página y desde un agente simulado, que no usa ningún modelo.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. No hay que usar permisos especiales ni tener una cuenta. El servidor escucha solo en `127.0.0.1`. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa el contrato, la API, tus pruebas y los clientes. |

En tu copia, `trabajo`, estos son los que vas a cambiar:

| Archivo | Parte | Qué es |
| --- | --- | --- |
| `contrato.txt` | 2 | Las cuatro operaciones y los casos |
| `cuentas.py` | 3 | Quién pide: la sesión y el token |
| `permisos.py` | 3 y 4 | Qué puede hacer cada rol, y qué acción pide cada ruta |
| `api.py` | 4 | Tus cuatro rutas |
| `reglas.py` | 4 | Qué datos se aceptan, en las páginas y en la API |
| `test_api.py` | 4 | Tus tres pruebas |
| `static/estado.js` | 5 | El botón «Marcar en curso» |
| `agente.py` | 6 | El agente simulado |

Y estos no hace falta cambiarlos:

| Archivo | Qué es |
| --- | --- |
| `app.py`, `base.py`, `esquema.sql`, `templates/` | Las páginas y la base, ya hechas |
| `test_contrato.py`, `prueba.py` | Una prueba por cada caso de `contrato.txt`, y lo que comparten las pruebas |
| `pedir.py`, `nuevo.json` | Un programa que hace un pedido y muestra lo que llegó, y un arreglo para mandar |
| `requirements.txt` | Flask y sus paquetes, con la versión y los hashes |

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app crear-base
python -m flask --app app run --host 127.0.0.1 --port 8111
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

El servidor se cierra con Ctrl-C. En otra terminal, en `trabajo` y con el entorno activado:

```sh
python -m unittest test_contrato
python -m unittest test_api
python pedir.py POST /api/arreglos --token --json nuevo.json
python agente.py
python ../laboratorio.py revisar
```

Para correr una sola prueba, por ejemplo la del caso 9: `python -m unittest test_contrato.Contrato.test_09`.

`python3 laboratorio.py preparar en` deja el contrato y los avisos en inglés.

`token-agente.txt` y las contraseñas son inventados y valen solo en tu base. Igual, no los subas a ningún lado: es la costumbre que sirve cuando son de verdad.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **`No matching distribution found`** al instalar: puede que tu Python sea anterior a 3.10. Miralo con `python --version`. Si tenés otro más nuevo, borrá `.venv` y creá el entorno con ese; si no, seguí con las salidas guardadas.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`no such table`**: falta crear la base, o la creaste en otra carpeta. Si quedó un `arreglos.db` vacío, borralo y corré `crear-base`.
- **Perdiste las contraseñas**: borrá `arreglos.db` y `token-agente.txt`, y corré `crear-base` otra vez. Se pierden los arreglos que hayas cargado.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8111, o quedó abierto un servidor anterior. Cerralo, o cambiá el número en el comando. Para `pedir.py` y el agente, poné el mismo en las variables `PUERTO` y `ARREGLOS_SERVIDOR`, por ejemplo `http://127.0.0.1:8112`.
- **Cambiaste un archivo de Python y todo sigue igual**: cerrá el servidor y volvé a levantarlo. Si cambiaste `estado.js`, recargá la página.
- **La API da 403 a todos**: el nombre de la función no figura en `ACCIONES`, en `permisos.py`.
- **La API da 404 a todos**: la ruta no quedó adentro de `agregar_api`, o la dirección no es la del contrato.
- **`500`**: tu programa se frenó. La causa está en la terminal del servidor o de las pruebas, en la última línea del error.
- **Querés empezar de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno y la base de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas, y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver`, prueba el botón en Chrome, sin ventana; si no, lo avisa y sigue. `PUERTO=8120 bash probar.sh` cambia el puerto; el siguiente es para Chrome.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
