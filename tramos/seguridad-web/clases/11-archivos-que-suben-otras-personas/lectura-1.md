# El nombre también es un dato

## Tres datos, y los escribe quien sube

Caso ficticio. Un taller de reparaciones tiene una aplicación web. Cada cliente sigue las suyas y puede agregarles archivos: una foto de la falla o un presupuesto en PDF. Alma y Bruno son dos clientes inventados, y son los de la práctica.

Cuando Alma sube una foto, el pedido lleva una parte como esta:

```text
Content-Disposition: form-data; name="archivo"; filename="radio.png"
Content-Type: image/png

(los bytes de la foto)
```

Hay un **nombre**, un **tipo** y un **contenido**. Suele completarlos el navegador, pero los manda la computadora de quien sube. Quien arma el pedido con un programa escribe lo que quiere en los tres.

Esta lectura trata del nombre. La que sigue, del tipo y del contenido.

## Un caso resuelto

La aplicación guarda así:

```python
guardado = "publica/fotos/" + archivo.filename
lugar(guardado).write_bytes(contenido)
```

`lugar` da la ruta completa dentro de la carpeta de la aplicación. En `publica/` están también las imágenes de la página, como el logo. Llega una foto con el nombre `../logo.png`.

1. **¿Qué llegó de afuera?** El nombre. En una ruta, `..` quiere decir «la carpeta de arriba».
2. **¿Dónde cae?** `publica/fotos/../logo.png` es `publica/logo.png`.
3. **¿Qué pasa?** El logo del taller queda reemplazado, y lo ven todas las personas que entran a la página. Esto se llama **path traversal**: salir de la carpeta prevista por medio del nombre.
4. **¿Dónde está la causa?** En que el nombre que mandó otra persona decide **en qué lugar del disco** se escribe.

La misma causa tiene una versión sin mala intención. Alma sube `pantalla.png`. Después Bruno sube la suya, con el mismo nombre. La segunda tapa a la primera, y Alma abre su reparación y ve la foto de Bruno.

## El arreglo: elige el servidor

```python
guardado = "archivos/" + secrets.token_hex(16)
```

`secrets.token_hex(16)` arma un texto con 16 bytes al azar. Cada archivo tiene el suyo, y nadie de afuera lo elige. La base anota a qué reparación pertenece y con qué nombre quedó. El nombre original se puede guardar como un texto más, para mostrarlo; ya no decide nada.

También cambió la carpeta. `publica/` se entrega a cualquiera, sin entrar. Si la foto queda ahí, quien tenga la dirección `/publico/fotos/radio.png` la abre y ninguna regla de permisos llega a correr. En `archivos/`, el único camino es la ruta que pregunta de quién es.

## Cuando el nombre tiene que entrar en la ruta

A veces no se puede evitar: por ejemplo, un programa que abre una plantilla que la persona elige por su nombre. Entonces se comprueba **la ruta final**, no el texto que llegó:

1. unir la carpeta y el nombre;
2. resolver la ruta: sacar los `..` y seguir los enlaces del disco;
3. comprobar que el resultado siga adentro de la carpeta;
4. abrir **esa** ruta, la comprobada.

Dos atajos fallan:

- **Borrar `../` del texto.** El nombre `....//logo.png`, después de borrar `../` una vez, queda en `../logo.png`.
- **Comparar las primeras letras.** `fotos-viejas` empieza con las mismas letras que `fotos` y es otra carpeta. Hay que comparar las partes de la ruta. En Python lo hace `os.path.commonpath`.

Antes del chequeo, tapá el texto y decí de memoria qué dos cosas cambia el arreglo y qué resuelve cada una.

> **Fuente:** que el nombre lo genere la aplicación, y guardar fuera de lo público, de «Filename Safety» y «File Storage Location» en [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html). Los pasos y los dos atajos, de «Validate the Resolved Path» en [Path Traversal Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html). Las dos son de OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias; la guía suma un paso antes, decodificar el texto una sola vez, que en estos ejemplos ya hizo Flask. La forma de un pedido con archivos, de [Content-Disposition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). El caso y el código son propios.
