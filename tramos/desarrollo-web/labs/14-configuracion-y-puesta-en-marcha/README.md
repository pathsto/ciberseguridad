# El mismo código, otra carpeta

Caso ficticio. La aplicación de arreglos de una cooperativa de vivienda ya anda, con cuentas, sesiones y una base SQLite, pero solo en la máquina de quien la escribió: la base, el puerto y las opciones de la cookie están fijos en el código. La dejás lista para que otra persona la instale: escribís la configuración, el arranque, la ruta de estado, una prueba y el README, y lo probás todo en una carpeta limpia.

Hacen falta Python 3.10 o posterior, Git, un navegador e Internet para instalar los paquetes. No hay que usar permisos especiales ni tener una cuenta en ningún sitio. **No publiques esta aplicación en Internet:** aun resuelta le faltan HTTPS y una defensa completa contra los pedidos que manda otro sitio (CSRF). Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas. Se probó en Ubuntu; en Windows y macOS, no.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `herramientas/` | `pedir.py` hace un pedido y muestra lo que llegó. `escucha.py` dice por qué direcciones contesta un puerto. |
| `laboratorio.py` | Arma tu copia y la revisa. |

`preparar` deja `trabajo/`, con las dos herramientas, tu tabla, `comprobaciones.txt`, y `cooperativa/`, un repositorio de Git con un commit. En `cooperativa/` cambiás estos:

| Archivo | Qué es |
| --- | --- |
| `configuracion.py` | La función `leer`, que hoy devuelve valores fijos. |
| `app.py` | La aplicación. Se cambian la cookie y `/estado`. |
| `sesiones.py` | Las sesiones. Se cambia de dónde salen los minutos. |
| `servir.py` | El arranque con Waitress. Le falta el final. |
| `test_app.py` | Las pruebas. Falta escribir una. |
| `README.md`, `.gitignore` | Las instrucciones de la aplicación y lo que Git ignora. |

Y usás estos sin cambiarlos: `base.py`, `crear_base.py`, `datos.py`, `esquema.sql`, `requirements.txt`, `templates/` y `static/`.

Las cuentas son `taller` (mantenimiento) y `rsolis` (vive ahí). Las dos entran con `solo-para-practicar`, una contraseña que está a la vista porque solo sirve en tu máquina.

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo/cooperativa
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest
```

En Windows, con PowerShell, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\Activate.ps1`. Al empezar falla una prueba, la que falta escribir.

Para revisar lo que hiciste, en `trabajo/cooperativa` y con el entorno activado:

```sh
python ../../laboratorio.py revisar
```

El revisor marca lo que falta en cada parte: podés correrlo antes de terminar. `python3 laboratorio.py preparar en` deja la tabla y los avisos en inglés.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **`No matching distribution found`** al instalar: puede que tu Python sea anterior a 3.10. Miralo con `python --version`. Si tenés otro más nuevo, borrá `.venv` y creá el entorno con ese; si no, seguí con las salidas guardadas de la práctica.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas.
- **PowerShell no deja correr `Activate.ps1`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`DO NOT MATCH THE HASHES`** al instalar: el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **Tu programa dice que falta una variable y vos la pusiste**: las variables valen en la terminal donde se pusieron. Miralas con `echo "$ARREGLOS_PUERTO"`; en PowerShell, `$env:ARREGLOS_PUERTO`. Mirá también que el nombre esté bien escrito y que hayas usado `export`.
- **`unable to open database file`**: no hay una base en esa ruta. Corré `python crear_base.py` con las mismas variables que el servidor.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa ese puerto, o quedó abierto un servidor anterior. Cerralo, o usá otro número en `ARREGLOS_PUERTO` y en los comandos.
- **Cambiaste un archivo o una variable y todo sigue igual**: cerrá el servidor con Ctrl-C y volvé a levantarlo.
- **`Working outside of application context`**: `current_app` solo se puede usar mientras se atiende un pedido. Usalo adentro de la función, no arriba del archivo.
- **`NameError: name 'sqlite3' is not defined`**: falta `import sqlite3` al comienzo de `app.py`.
- **El navegador vuelve siempre a la página de entrada**: mirá si `ARREGLOS_COOKIE_SECURE` está en `true`. Sin HTTPS, hay navegadores que no mandan esa cookie.
- **`git clone` dice que la carpeta ya existe**: usá otro nombre. Cada intento va en un clon nuevo.
- **El revisor dice que `git status` no está limpio**: hay cambios sin guardar. Corré `git status` en `cooperativa` y decidí si cada archivo va en un commit o en `.gitignore`. En macOS puede aparecer `.DS_Store`: también se ignora.
- **Querés empezar de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Sigue el README de partida y el corregido en clones nuevos y sin variables, levanta las dos instancias, prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver`, entra con Chrome, sin ventana; si no, lo avisa y sigue. Usa los puertos 8141, 8142 y 8149. Para comprobar qué pasa sin `host`, durante un momento levanta el servidor en todas las direcciones: correlo en una red de confianza.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
