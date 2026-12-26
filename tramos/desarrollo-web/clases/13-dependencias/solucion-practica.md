# Una resolución de referencia

Hay más de una solución correcta. Compará razones y resultados, no renglones. Las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Python 3.12.3 y pip 24.0.

## 1. Leer y preparar

- Con las versiones fijadas y sin hashes, pip confía en el lugar de donde baja los paquetes y en la cadena de certificados de la conexión. También cuenta con que nadie cambie un archivo sin cambiar la versión; la página aclara que PyPI protege contra eso.
- La frase: «Specifying `--hash` against any requirement will activate this mode globally». Un solo hash activa la comprobación para todos.
- Son siete paquetes. Que las versiones coincidan con `en-uso.txt` no lo promete nadie.

## 2. Contar y preguntar por qué

En esta corrida no coincidió Werkzeug: 3.1.9 en lugar de 3.1.8. La eligió pip. Flask 3.1.2 pide `werkzeug>=3.1.0`, y ese día la más nueva que cumplía era la 3.1.9. Más adelante pueden ser más.

| Paquete | Lo pide | Para qué, en esta aplicación |
| --- | --- | --- |
| Flask | yo | Une cada dirección con su función |
| Werkzeug | Flask | Lee los pedidos HTTP, arma las respuestas y entiende `<int:numero>` |
| Jinja2 | Flask | Rellena las plantillas |
| MarkupSafe | Flask, Jinja2, Werkzeug | Escapa el texto que entra en el HTML |
| itsdangerous | Flask | Firma datos, como la cookie de sesión. Esta aplicación no la usa |
| click | Flask | Da el comando `flask`. Esta aplicación no agrega ninguno |
| blinker | Flask | Avisos internos entre partes del programa. Esta aplicación no los usa |

Que la aplicación no use algo no quiere decir que se pueda sacar: Flask importa esos paquetes igual. Y si Flask dejara de pedir MarkupSafe, seguiría ahí, por Jinja2 y Werkzeug.

**Lo que esto no demuestra:** que alguien haya revisado esos paquetes.

## 3. Fijar, guardar y repetir

- El archivo de MarkupSafe es el único que nombra una versión de Python y un sistema. Los otros terminan en `py3-none-any`: Python 3, cualquier sistema.
- El hash de click está en la página de PyPI. Dice que tu archivo es el que PyPI publica. No dice que el código sea bueno, y es el mismo lugar del que lo bajaste: si alguien controlara PyPI, podría cambiar las dos cosas. Lo que protege de ahí en más es que el hash quedó anotado de tu lado.
- Los paquetes no van en Git porque pesan, dependen del sistema y se pueden volver a bajar. Lo que hace falta para reconocerlos está en la lista. Quien necesite instalar sin internet guarda la carpeta en otro lado.
- `venv-2` quedó con las siete versiones de `en-uso.txt`, y pasaron las seis pruebas.

Tu lista tiene un solo hash de MarkupSafe, el de tu sistema. Para que sirva en otros hay que sumar los de esos archivos: el revisor acepta varios.

**Lo que esto no demuestra:** que la instalación funcione en otro sistema o con otra versión de Python.

## 4. Un hash menos

- No baja ninguno. pip termina con error, nombra a MarkupSafe y `aparte` queda vacía. Tampoco sirve borrar el renglón entero: Flask lo pide igual, y el error dice que le falta `==`.
- El hash que ofrece es el del archivo que pip acaba de recibir. Si alguien lo hubiera cambiado, ofrecería el del archivo cambiado. Sirve para copiarlo después de compararlo con otra fuente, no en lugar de compararlo.
- En `venv-2` no hay error: contesta `Requirement already satisfied`. pip no volvió a mirar ningún archivo. Por eso la lista se prueba en un entorno vacío.
- Las dos frases, por ejemplo: «Asegura que el archivo es el mismo del que calculé el hash. No asegura que el paquete esté bien hecho, ni que el archivo fuera el bueno cuando lo anoté».

## 5. Actualizar con un motivo

| | ¿Alcanza a esta aplicación? | Qué lo muestra |
| --- | --- | --- |
| a | No | `session` no aparece en `app.py` ni en las plantillas |
| b | Solo si corre en Windows | `/static/estilos.css` pasa por `safe_join` |
| c | No | No usa `ProfilerMiddleware` |
| d | Sí | `/arreglos/<int:numero>`, con 5000 cifras |
| e | No | No lee `request.authorization` |
| f | Sí | `POST /arreglos`, con más de 500 kB |

Con las versiones nuevas y sin tocar `app.py` cambian dos pedidos:

| Pedido | Antes | Después |
| --- | --- | --- |
| Un número de 5000 cifras | 500 | 404 |
| Un formulario de 600 kB | 413 | 422 |

Falla una prueba, `test_formulario_enorme`: esperaba 413 y llegó 422. **La promesa la cumplía Werkzeug**, con un límite que la aplicación nunca pidió. La versión nueva dejó de aplicarlo a este formato. El 422 sale de nuestra regla de los 2000 caracteres: el formulario se rechaza igual, pero recién después de leerlo entero, sea del tamaño que sea.

La decisión de referencia es pedir el límite de forma explícita, en `create_app`:

```python
    app.config["MAX_CONTENT_LENGTH"] = 500_000
```

- También cumple un número más bajo, siempre que entre un detalle de 2000 caracteres. Con emojis son unos 24 kB: cada uno ocupa cuatro bytes, y en este formato cada byte se escribe con tres caracteres. O un control propio antes de cada pedido, que conteste 413.
- Cambiar la prueba a 422 la hace pasar y rompe la promesa.
- Quedarse en 3.1.8 por un tiempo es una decisión posible, si se anota el motivo. No era lo que pedía la práctica.
- Ese renglón anda igual con Werkzeug 3.1.8. Por eso también vale guardarlo en un commit **anterior**. En uno posterior no: quedaría un commit con la prueba rota en el medio.

**El 500 que sigue** es de la aplicación. Un número de 30 cifras pasa por el conversor, y SQLite no puede guardar un entero tan grande. Las notas de Werkzeug no hablan de ese caso. Se puede arreglar en otro commit, con un máximo en la ruta: `<int(max=9223372036854775807):numero>` contesta 404.

Un motivo posible para el commit:

```
Pasar Flask a 3.1.3 y Werkzeug a 3.1.9

Un número de miles de cifras en la dirección da 404 y no 500.
Werkzeug ya no limita estos formularios a 500 kB: el límite pasa a
estar en app.py, con MAX_CONTENT_LENGTH.
```

Si mañana hay que volver atrás, `git revert` devuelve las versiones y el renglón juntos. Falta instalar otra vez. En la prueba, el código viejo sobre el entorno nuevo volvió a dar 422 con el formulario de 600 kB: la mezcla se queda sin ningún límite.

**Lo que esto no demuestra:** que no haya cambiado nada más. Las pruebas y `mirar.py` miran lo que miran. Tampoco dice qué aviso de seguridad habría que atender primero: eso es otra tarea.

## 6. Los guiones del grupo de teatro

1. **Falsa.** pip no comprueba lo ya instalado. Se ve en su respuesta, `Requirement already satisfied`, y se comprueba instalando en un entorno vacío.
2. **Cierta.** La lista tiene un solo hash de MarkupSafe, el del archivo para Linux. En Windows le toca otro archivo. Se agrega su hash; no se sacan los demás.
3. **Falsa.** Coincidir con PyPI dice que es el archivo publicado. Una versión con fallas también tiene un hash que coincide. Se mira en las notas de las versiones siguientes: ahí figuran errores corregidos.
4. **Cierta.** Las siete están fijadas y con hash. Si un archivo no coincide o no está, pip termina con error en lugar de elegir otro.
5. **Falsa.** El guion de 800 kB, que hoy entra, va a recibir un 413. Que un cambio sea una mejora no dice que no rompa un uso válido.

**Las líneas:** B alcanza, y el pedido es enviar el guion más largo. D importa por B: da una manera de resolverla. A no alcanza, porque usan Python 3.12. C tampoco, porque no usan `OrderedMultiDict`.

**La prueba:** enviar un texto de 800 kB y comprobar que se guarda entero. En la prueba del laboratorio, un formulario de ese tamaño dio 200 con las versiones de hoy y 413 con las que quiere Ramiro.

**El cambio:** poner `app.config["MAX_FORM_MEMORY_SIZE"]` por encima del guion más largo, por ejemplo en 1 000 000. Con ese valor, el de 800 kB entró y uno de 1200 kB dio 413. `MAX_CONTENT_LENGTH` sola no alcanza: en esas versiones, el límite de 500 kB sigue vigente. En el commit van la lista, ese renglón y la prueba.

También es razonable mirar versiones posteriores antes de decidir. Con Flask 3.1.3 y Werkzeug 3.1.9 el guion entra sin configurar nada, porque el límite ya no se aplica a ese formato. Pero entonces no hay ninguno, y conviene poner uno con `MAX_CONTENT_LENGTH`.

> **Fuente:** la frase citada, de «Hash-checking Mode», en [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), de Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). Para qué está cada paquete, de «Dependencies», en [Installation](https://flask.palletsprojects.com/en/stable/installation/); las opciones, de [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/); los cambios, de las notas de [Flask](https://flask.palletsprojects.com/en/stable/changes/) y [Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), de Pallets, BSD-3-Clause. Cambios: traducción y resumen. Los casos son propios.
