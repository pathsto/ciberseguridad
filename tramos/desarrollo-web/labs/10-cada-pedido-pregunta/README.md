# Quién puede, en cada pedido

Caso ficticio. La aplicación de arreglos de una cooperativa de vivienda, con cuentas y sesiones que ya andan y sin ningún permiso: cualquiera que entra ve todo y cambia todo. Escribís la tabla de permisos, la función que decide, el control que corre antes de cada pedido y las pruebas.

Hacen falta Python 3.10 o posterior, un navegador e Internet para instalar Flask una vez. No hay que usar permisos especiales ni tener una cuenta en ningún sitio. El servidor escucha solo en `127.0.0.1`. **No publiques esta aplicación:** empieza abierta a propósito, y aun resuelta le faltan HTTPS y una defensa completa contra los pedidos que manda otro sitio (CSRF). Los comandos dicen `python3`; en Windows, escribí `py`. Con el entorno activado, `python` en todos los sistemas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inicial/` | La versión de la que partís. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y la revisa. |

En tu copia, `trabajo`, cambiás estos:

| Archivo | Qué es |
| --- | --- |
| `tabla.py` | La tabla, con las dos últimas columnas para completar. |
| `permisos.py` | La función `puede` y la lista de rutas. |
| `app.py` | La aplicación. Se cambian `pedir_arreglo`, `ver_lista` y `controlar`. |
| `pruebas.py` | Tus pruebas, con una de modelo. |
| `templates/detalle.html` | La página de un arreglo. |

Y usás estos sin cambiarlos:

| Archivo | Qué es |
| --- | --- |
| `apoyo.py` | Las ayudas de las pruebas. Cada una arma su propia base temporal. |
| `pedir.py` | Entra con una cuenta, hace un pedido y muestra lo que llegó. |
| `crear_base.py`, `datos.py`, `esquema.sql` | La base, con las cuentas y los arreglos inventados. |
| `base.py`, `sesiones.py` | La conexión con la base y quién hace el pedido. |

Las cuentas son `rsolis` e `iluna` (viven ahí), `taller` (mantenimiento) y `agente`. Todas entran con `solo-para-practicar`, una contraseña que está a la vista porque solo sirve en tu máquina.

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en Linux o macOS:

```sh
python3 laboratorio.py preparar
cd trabajo
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python crear_base.py
python -m flask --app app run --host 127.0.0.1 --port 8101
```

En Windows, el entorno se crea con `py -m venv .venv` y se activa con `.venv\Scripts\activate`.

El servidor se cierra con Ctrl-C. En otra terminal, en `trabajo` y con el entorno activado:

```sh
python pedir.py rsolis GET /arreglos
python pruebas.py
python ../laboratorio.py revisar
```

`python3 laboratorio.py preparar en` deja los avisos del revisor en inglés.

## Si algo falla

- **`No module named flask`** o «Este Python no tiene Flask»: el entorno no está activado en esa terminal. Activalo otra vez.
- **`No matching distribution found`** al instalar: puede que tu Python sea anterior a 3.10. Miralo con `python --version`. Si tenés otro más nuevo, borrá `.venv` y creá el entorno con ese; si no, seguí con las salidas guardadas de la práctica.
- **En Debian o Ubuntu, `ensurepip is not available`** al crear el entorno: falta el paquete de sistema `python3-venv`. Instalarlo pide permisos de administración. Si no los tenés, seguí con las salidas guardadas.
- **En Windows, PowerShell no deja correr `activate`**: no hace falta activarlo. Escribí `.venv\Scripts\python` en lugar de `python` en cada comando.
- **`DO NOT MATCH THE HASHES`** al instalar: el archivo que llegó no es uno de los que figuran en la lista. No lo instales de otra manera. Probá en otra red y, si se repite, seguí con las salidas guardadas.
- **`unable to open database file`**: falta la base. Corré `python crear_base.py` en `trabajo`.
- **`Address already in use`**, o en Windows un error de acceso al puerto: otro programa usa el 8101, o quedó abierto un servidor anterior. Cerralo, o levantalo en otro puerto y avisale a `pedir.py`: en Linux o macOS, `PUERTO=8102 python pedir.py …`; en PowerShell, primero `$env:PUERTO=8102`.
- **Cambiaste un archivo y todo sigue igual**: cerrá el servidor y volvé a levantarlo. Las pruebas no lo necesitan.
- **`500 INTERNAL SERVER ERROR`**: tu programa se frenó. La causa está en la terminal del servidor, en la última línea del error.
- **`'NoneType' object is not subscriptable`** en `puede`: llegó `None` en lugar de una persona o de un arreglo, y la función buscó un dato adentro.
- **Una prueba dice `ERROR` y no `FAIL`**: se cortó antes de comparar. Mirá la última línea de ese aviso.
- **Las páginas salen sin estilos**: el control también corre para `/static/estilos.css`.
- **`IndentationError`**: las rutas van adentro de `create_app` y las pruebas, adentro de la clase `Permisos`, con cuatro espacios.
- **Querés empezar de nuevo**: cambiale el nombre a `trabajo` y corré `preparar` otra vez. En la carpeta nueva hay que crear el entorno y la base.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS e Internet: arma un entorno en una carpeta temporal, instala lo que dice `requirements.txt` y corre el código que publica la clase, en los dos idiomas. Cuenta cuántas pruebas fallan en cada parte, prueba el revisor con versiones válidas e inválidas y compara las salidas guardadas de la práctica con las de la corrida. Si encuentra `chromedriver`, entra con Chrome, sin ventana; si no, lo avisa y sigue. `PUERTO=8110 bash probar.sh` cambia el puerto.

Los hashes de `requirements.txt` son los que publica PyPI para los archivos de esas versiones, sin los que son solo para Python 3.9.
