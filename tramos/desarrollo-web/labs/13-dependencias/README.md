# Las dependencias de los arreglos

Caso ficticio. Una aplicación chica en Flask para una cooperativa de vivienda: la lista de arreglos, la página de cada uno y el formulario para pedir uno. Ya anda. Fijás sus dependencias, repetís la instalación sin conexión y actualizás dos paquetes con sus pruebas.

Hacen falta Python 3.10 o posterior, Git 2.28 o posterior e Internet para bajar los paquetes de PyPI. No hay que usar permisos especiales ni tener una cuenta, y no se levanta ningún servidor. Los comandos dicen `python3`; en Windows, escribí `py`. Con un entorno activado, `python` en todos los sistemas.

**Las versiones iniciales son anteriores a propósito**, para poder actualizarlas. No las uses en otro proyecto.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia, con su repositorio de Git, y revisa tu trabajo. |

En tu copia, `trabajo`:

| Archivo | Qué es |
| --- | --- |
| `requirements.txt` | La lista de lo que hay que instalar. Empieza con una línea. La cambiás vos. |
| `en-uso.txt` | Lo que hay instalado en la computadora de la cooperativa, con sus versiones. |
| `paquetes.txt` | Tu tabla: quién pide cada paquete y para qué está. |
| `huellas.py` | Agrega a `requirements.txt` el hash de los archivos de una carpeta. |
| `mirar.py` | Le hace siete pedidos a la aplicación y muestra el código de cada respuesta. |
| `app.py`, `esquema.sql`, `templates/`, `static/` | La aplicación. |
| `test_arreglos.py` | Lo que la aplicación promete, en seis pruebas. |

`venv-1`, `venv-2`, `venv-3`, `paquetes`, `paquetes-nuevos`, `aparte`, `sin-uno.txt` y `nuevas.txt` los creás vos. Git no los registra: están en `.gitignore`.

`mantenimiento.py` y `probar.sh` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv venv-1
source venv-1/bin/activate
python -m pip install -r requirements.txt
```

En Windows, el entorno se crea con `py -m venv venv-1` y se activa con `venv-1\Scripts\activate`. Para salir, `deactivate` en todos los sistemas.

Al final, en `trabajo` y con `venv-3` activado:

```sh
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja la tabla y los avisos en inglés.

## Si algo falla

- **`No module named flask`**: el entorno no está activado en esa terminal, o todavía no instalaste nada en él. `python -m pip list` muestra qué tiene.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear un entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas de la práctica.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `venv-1\Scripts\python` en lugar de `python` en cada comando, con el número del entorno que toque.
- **`Hashes are required in --require-hashes mode`**: a uno o más paquetes de la lista les falta el hash. En la parte 4 es lo que se busca. En otra parte, mirá qué renglón nombra el mensaje.
- **`THESE PACKAGES DO NOT MATCH THE HASHES`**: el archivo no es el que figura en la lista. Si acabás de cambiar una versión, falta cambiar su hash. Si no cambiaste nada, no lo instales de otra manera: borrá la carpeta de paquetes, bajalos de nuevo y, si se repite, seguí con las salidas guardadas.
- **`No matching distribution found`** con `--no-index`: en la carpeta no está ese paquete en esa versión, o el archivo es para otra versión de Python. Los tres entornos se crean con el mismo Python.
- **`No matching distribution found`** al bajar, con `--only-binary`: no hay un paquete ya armado para tu sistema. Seguí con las salidas guardadas.
- **`huellas.py` dice que no hay un archivo**: la versión de `requirements.txt` no es la de los paquetes de esa carpeta.
- **`mirar.py` da 500 en el pedido 6 antes y después**: tu Python es anterior a 3.10.7 y no tiene el máximo de cifras. El resto de la práctica no cambia.
- **`Please tell me who you are`** al hacer un commit: estás en otro repositorio. `git rev-parse --show-toplevel` tiene que terminar en `trabajo`.
- **El revisor dice que fallan pruebas con el código del commit**, y a vos te pasan: el arreglo quedó sin guardar o en un commit posterior. Si todavía estás a tiempo, `git commit --amend` suma lo preparado al último commit.
- **La salida de Git termina en `:`** y no podés escribir: es un visor. La barra espaciadora avanza y `q` sale.
- **Querés empezar todo de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez.

## Qué mira el revisor y qué no

Le pregunta a pip, sin conexión, si acepta tus dos listas con los paquetes de `paquetes` y `paquetes-nuevos`. Corre las pruebas, también las del principio, con el código del commit que actualiza y con el de `main`. Acepta más de un hash por paquete, otros límites que cumplan lo prometido, y el límite en el mismo commit o en uno anterior. No sabe si el «para qué» de tu tabla es correcto, ni si tu mensaje dice el motivo.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet. Hace la práctica con los comandos que publica la clase, compara las salidas guardadas con las de la corrida y prueba el revisor con respuestas válidas e inválidas. Instala en entornos dentro de una carpeta temporal y no levanta servidores. Si salió una versión más nueva de un paquete, la primera salida guardada cambia: la prueba lo avisa y sigue.
