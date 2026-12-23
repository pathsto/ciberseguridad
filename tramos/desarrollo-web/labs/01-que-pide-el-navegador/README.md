# Una página y su servidor de archivos

Caso ficticio. La página de los arreglos de una cooperativa de vivienda, para ver qué pide el navegador y qué le llega al servidor. Todo pasa en `127.0.0.1`: nada sale de tu máquina.

Hacen falta Python 3.10 o posterior y un navegador. No hay que instalar nada más, ni usar permisos especiales, ni tener una cuenta. Los comandos dicen `python3`; en Windows, escribí `python`.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `sitio/` | La página: HTML, estilos, script e imágenes. No trabajes acá, sino en la copia que deja `preparar`. |
| `laboratorio.py` | Arma tu copia y revisa tus dos tablas. |
| `ejemplo/` | La página de la biblioteca que muestra la lectura 1. |

`preparar.sh` y `check.sh` hacen lo mismo que `laboratorio.py preparar` y `laboratorio.py revisar`, para quien usa Bash. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta, en una terminal:

```sh
python3 laboratorio.py preparar 29
python3 -m http.server 8021 --bind 127.0.0.1 --directory trabajo/sitio
```

Dejala abierta: ahí se ve cada pedido. Se cierra con Ctrl-C. En el navegador, entrá en `http://127.0.0.1:8021/`.

Completá `trabajo/pedidos.txt` y `trabajo/metodos.txt` con un editor de texto. Pegá lo que mostró la terminal en `trabajo/registro.txt`. En otra terminal, en la misma carpeta:

```sh
python3 laboratorio.py revisar pedidos
python3 laboratorio.py revisar metodos
```

El 29 da siempre las mismas doce acciones. Para otras, cambiale el nombre a `trabajo` y corré `python3 laboratorio.py preparar`. Con `en` al final, las tablas y los avisos salen en inglés.

## Si algo falla

- **`Address already in use`**, o en Windows un aviso de que el puerto está en uso: otro programa ocupa el 8021, o quedó abierto un servidor anterior. Cerralo, o usá otro número en el comando y en la dirección, por ejemplo 8022.
- **El navegador dice que no se puede conectar**: fijate que la terminal del servidor siga abierta y que la dirección empiece con `http://`, no con `https://`.
- **Aparece una lista de archivos en vez de la página**: el servidor está entregando otra carpeta. Corré el comando desde la carpeta del laboratorio, con `--directory trabajo/sitio`.
- **En la primera visita faltan pedidos o hay algún 304**: el navegador ya tenía copias. Cerrá todas las ventanas privadas y abrí una nueva.
- **Tocaste un archivo del sitio y no sabés cuál**: cambiale el nombre a `trabajo` y corré `preparar` otra vez.
- **«Ya hay una carpeta trabajo»**: es para no pisar tus tablas. Cambiale el nombre.

## Mantenimiento

`bash probar.sh` necesita Linux o macOS. Levanta el servidor, hace los pedidos sin navegador y completa las tablas, bien y mal, para comprobar que el revisor acepte y rechace lo que corresponde. Si encuentra Chrome y Firefox, repite la práctica con ellos, sin ventana y con un perfil temporal; si no, lo avisa y sigue. `PUERTO=8022 bash probar.sh` cambia el puerto.

La lista de pedidos de Chrome sale de su protocolo de depuración, que tiene los datos que muestra el panel Red; el panel no se abre. De Firefox solo se lee el registro del servidor. Qué copias usa cada navegador puede cambiar con la versión: la prueba exige lo que la práctica necesita, y lo demás lo muestra.
