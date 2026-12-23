# Las páginas de los arreglos, en Flask

Caso ficticio. Una aplicación chica para una cooperativa de vivienda: una lista de arreglos y la página de cada uno. Escribís las dos rutas y completás las dos plantillas; el HTML ya está hecho.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. No hay que usar permisos especiales ni tener una cuenta. El servidor escucha solo en `127.0.0.1`. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tu aplicación y tu tabla. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `app.py` | La aplicación, con el lugar para tus rutas. |
| `datos.py` | Los arreglos, en una lista. No hace falta cambiarlo. |
| `templates/`, `static/` | Las dos páginas y la hoja de estilos. |
| `pedir.py` | Hace un pedido y muestra el código y el HTML que llegó. |
| `pedidos.txt` | Tu tabla de los seis pedidos. |
| `requirements.txt` | Flask y sus paquetes, con la versión y los hashes. |

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run --host 127.0.0.1 --port 8051
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

El servidor se cierra con Ctrl-C. En otra terminal, en `trabajo` y con el entorno activado:

```sh
python pedir.py GET /arreglos
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla y los avisos en inglés.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **`No matching distribution found`** al instalar: puede que tu Python sea anterior a 3.10. Miralo con `python --version`. Si tenés otro más nuevo, borrá `.venv` y creá el entorno con ese; si no, seguí con las salidas guardadas.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8051, o quedó abierto un servidor anterior. Cerralo, o cambiá el número en el comando y agregalo al final de `pedir.py`, por ejemplo `python pedir.py GET /arreglos 8052`.
- **Cambiaste un archivo y la página sigue igual**: cerrá el servidor y volvé a levantarlo.
- **`500 INTERNAL SERVER ERROR`**: tu programa se frenó. La causa está en la terminal del servidor, en la última línea del error. `TemplateNotFound` y `TemplateSyntaxError` hablan de la plantilla. `UndefinedError` dice que la plantilla usa un nombre que la función no le pasó.
- **`IndentationError`**: las rutas van adentro de `create_app`, con cuatro espacios.
- **Querés empezar de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver`, abre las páginas en Chrome, sin ventana; si no, lo avisa y sigue. `PUERTO=8060 bash probar.sh` cambia el puerto.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
