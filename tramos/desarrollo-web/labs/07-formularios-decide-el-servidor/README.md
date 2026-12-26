# El formulario de los arreglos, en Flask

Caso ficticio. Una aplicación chica para una cooperativa de vivienda: quien vive ahí pide un arreglo con un formulario, y queda en una base SQLite. Viene sin reglas: guarda lo que llegue. Escribís diez envíos, un programa que los manda, las reglas y la respuesta.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. No hay que usar permisos especiales ni tener una cuenta. El servidor escucha solo en `127.0.0.1`. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tus envíos, tus reglas, tu ruta, tu programa y tu tabla. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `app.py` | La aplicación. En la parte 4 cambiás `guardar`. |
| `reglas.py` | Los sectores, `limpiar` y el lugar para tu función `revisar`. |
| `envios.py` | Tus diez envíos. |
| `enviar.py` | El programa que los manda sin abrir la página. Completás `mandar`. |
| `envios.txt` | Tu tabla: qué previste, qué llegó y qué frenó cada uno. |
| `base.py` | Las tablas y las consultas. `python base.py crear`, `contar` y `ver`. No hace falta cambiarlo. |
| `templates/`, `static/` | Las tres páginas y la hoja de estilos. Cambiás `nuevo.html`. |
| `requirements.txt` | Flask y sus paquetes, con la versión y los hashes, las huellas de cada archivo publicado. |

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python base.py crear
python -m flask --app app run --host 127.0.0.1 --port 8057
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

El servidor se cierra con Ctrl-C. En otra terminal, en `trabajo` y con el entorno activado:

```sh
python enviar.py
python base.py contar
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla y los avisos en inglés.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **`No matching distribution found`** al instalar: puede que tu Python sea anterior a 3.10. Miralo con `python --version`. Si tenés otro más nuevo, borrá `.venv` y creá el entorno con ese; si no, seguí con las salidas guardadas.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8057, o quedó abierto un servidor anterior. Cerralo, o cambiá el número en el comando y en `DIRECCION`, al comienzo de `enviar.py`.
- **`no such table: arreglos`**: falta crear la base. Con el servidor cerrado, `python base.py crear`, en `trabajo`.
- **«¿Está abierto el servidor?»**: `enviar.py` no encontró a nadie en esa dirección. Levantá el servidor en otra terminal.
- **`NotImplementedError: mandar`**: todavía no escribiste esa función en `enviar.py`.
- **Cambiaste un archivo y todo sigue igual**: cerrá el servidor y volvé a levantarlo.
- **Un 500 después de poner tus reglas**: la causa está en la terminal del servidor, en la última línea del error. `IntegrityError` quiere decir que llegó a la base algo que ella no acepta. `UndefinedError` y `TemplateSyntaxError` hablan de la plantilla.
- **La cuenta de filas no da**: puede que hayas mandado la tanda dos veces, o uno suelto. Cerrá el servidor, cambiale el nombre a `arreglos.db`, corré `python base.py crear` y repetí esa parte.
- **En Windows, no te deja cambiarle el nombre a `arreglos.db`**: algún programa la tiene abierta. Cerrá el servidor.
- **Querés empezar de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno y la base de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS, Internet y el puerto 8057 libre: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver` o `geckodriver`, manda los diez envíos desde Chrome o Firefox, sin ventana; si no, lo avisa y sigue.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
