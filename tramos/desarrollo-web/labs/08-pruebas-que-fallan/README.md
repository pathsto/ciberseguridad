# Tres pruebas y seis cambios · práctica local

Para la clase 8 de Desarrollo de software y web. Caso ficticio: la aplicación de una cooperativa de vivienda, que guarda los arreglos que piden sus habitantes. La aplicación ya está hecha; escribís sus pruebas y comprobás que avisan.

Hacen falta Python 3.10 o posterior e internet para instalar Flask una vez. Después no se usa la red ni se levanta un servidor. No hay que usar permisos especiales ni tener una cuenta. Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La aplicación de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia, aplica los cambios y revisa tus pruebas y tu tabla. |
| `cambios.py` | Los seis cambios, como texto que sale y texto que entra. |
| `prestamos/` | El programa del error plantado y sus pruebas. No necesita Flask. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `app.py` | Las rutas: la lista, el formulario, el envío y la página de cada arreglo. |
| `reglas.py` | Qué acepta el servidor. |
| `base.py`, `esquema.sql` | Las tablas y la conexión. |
| `test_arreglos.py` | Tus pruebas. Trae una parte hecha. |
| `cambios.txt` | Tu tabla. |
| `arreglos.db` | La base de trabajo. Las pruebas no la tienen que tocar. |
| `copias/` | Una carpeta por cambio aplicado. Se pueden borrar. |

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`. Después, en `trabajo`:

```sh
python -m unittest -v
python ../laboratorio.py huella
python ../laboratorio.py cambio 1
python -m unittest discover -s copias/cambio-1
python ../laboratorio.py revisar
```

`cambio` parte siempre de la aplicación inicial y copia **tus** pruebas de ese momento. Si las editás, volvé a aplicarlo. Editá siempre las de `trabajo`: lo que cambies adentro de una copia se pierde al aplicar otra vez.

`python3 laboratorio.py preparar en` deja la tabla, los comentarios de tus pruebas y los avisos en inglés. La aplicación es la misma, con sus páginas en español.

## Qué mira `revisar`

- Sin cambios, tus pruebas pasan, todas juntas y cada una sola. Tienen que ser al menos tres.
- Con cada uno de los cinco cambios que rompen algo falla al menos una, y con el que cambia un nombre, ninguna.
- Alguna falla si un envío válido contesta 200 en lugar de 303, y alguna si uno rechazado contesta 200 en lugar de 422.
- «Al final», en tu tabla, es lo que pasa con tus pruebas de ahora. «Previsto» y «primera vez» solo tienen que estar completos.
- La base de trabajo es igual a la que dejó `preparar`.

No mira cómo están escritas ni si las hiciste sin ayuda.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **`No matching distribution found`** al instalar: puede que tu Python sea anterior a 3.10. Miralo con `python --version`.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`, que pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python`.
- **`pip` avisa que los paquetes no coinciden con los hashes** (`DO NOT MATCH THE HASHES`): el archivo que llegó no es uno de los de la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`Ran 0 tests`**, o corre una menos de las que escribiste: el nombre no empieza con `test`, o la función quedó fuera de la clase. Va con cuatro espacios, como `setUp`.
- **`has no attribute 'cliente'`**: falta la tercera línea de `setUp`.
- **`no such table`**: a la base de la prueba le faltan las tablas. ¿Está `crear_base(self.base)`? ¿Recibe `create_app` esa misma base?
- **`assertIn` no encuentra un título que está en la página**: puede tener un apóstrofo o un signo como `<` o `&`, que en el HTML se escriben de otra manera. Usá un título sin esos signos.
- **Un cambio no se nota y debería**: ¿aplicaste el cambio otra vez después de editar tus pruebas?
- **La huella cambió**: alguna prueba escribió en la base de trabajo. Mirá si `create_app` recibe `"BASE"`. Para tener la base como al principio, cambiale el nombre a `trabajo`, corré `preparar` otra vez y copiá ahí tus dos archivos, `test_arreglos.py` y `cambios.txt`. En la carpeta nueva hay que crear el entorno de nuevo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Prueba el revisor con versiones válidas e inválidas y compara las salidas publicadas con las de la corrida.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
