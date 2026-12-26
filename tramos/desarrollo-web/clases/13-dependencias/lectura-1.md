# Pedir uno y recibir varios

## Lo que nadie escribió

Caso ficticio. Un comedor comunitario arma su menú con un programa chico, y el programa usa Jinja2, que rellena plantillas. Quien lo instala escribe un solo nombre:

```sh
python -m pip install Jinja2==3.1.6
```

Un **paquete** es código de otras personas, preparado para instalarse. **PyPI** es el índice público donde se publican los de Python, y **pip**, el programa que los baja e instala. `==3.1.6` pide esa versión y ninguna otra. Todo va a un entorno virtual, una carpeta con su propio Python y sus propios paquetes, para no mezclarse con lo demás.

`pip list` muestra qué quedó:

```text
$ python -m pip list
Package    Version
---------- -------
Jinja2     3.1.6
MarkupSafe 3.0.4
pip        24.0
```

`pip` ya estaba: vino con el entorno. MarkupSafe es nuevo, y nadie lo pidió. ¿Quién lo trajo? Lo dice `pip show`:

```text
$ python -m pip show Jinja2 MarkupSafe
Name: Jinja2
Version: 3.1.6
[…]
Requires: MarkupSafe
Required-by:
---
Name: MarkupSafe
Version: 3.0.4
[…]
Requires:
Required-by: Jinja2
```

`Requires` son los paquetes que ese necesita. `Required-by`, los que lo necesitan a él, entre los instalados. Se lee así: el programa pidió Jinja2, y Jinja2 pidió MarkupSafe.

- **Dependencia directa:** la que pide tu programa. Acá, Jinja2.
- **Dependencia transitiva** (*transitive*): la que trae otra. Acá, MarkupSafe.

El programa del comedor nunca nombra a MarkupSafe. Igual, su código corre en esa computadora, con los mismos permisos que el resto.

## Para qué está cada uno

Antes de sacar o de cambiar un paquete conviene saber qué hace. MarkupSafe sirve para reemplazar los signos que HTML usaría como etiquetas. Con ese reemplazo, si un plato se llama `<b>Guiso</b>`, en la página se leen los signos y no aparece en negrita. Jinja2 no lo hace si nadie se lo pide, con `autoescape=True`; Flask lo pide para las plantillas `.html`. El programa del comedor necesita el paquete en los dos casos, aunque nunca lo mencione: sin él, Jinja2 no arranca.

La fuente para averiguarlo es la documentación de quien lo pide. `pip show` da también un `Summary`, un resumen de una línea, que ayuda a orientarse.

## Quién eligió la versión

La persona escribió `==3.1.6` para Jinja2. ¿Y `3.0.4`, de dónde salió? Jinja2 3.1.6 pide `MarkupSafe>=2.0`: **cualquiera desde la 2.0**. Con esa condición, pip eligió la más nueva que servía el día de la instalación.

Eso quiere decir que el mismo comando puede instalar otra cosa más adelante. Si mañana sale MarkupSafe 3.0.5, quien instale mañana la recibe. Las dos personas escribieron lo mismo, y las dos van a decir «tengo Jinja2 3.1.6». Es cierto, y no alcanza para decir que tienen lo mismo.

Fijar la dependencia directa **no fija las transitivas**. En la próxima lectura, cómo se fijan todas.

> **Fuente:** qué muestran `Requires` y `Required-by`, de [pip show](https://pip.pypa.io/en/stable/cli/pip_show/); que `==` pide una versión exacta y que hay que fijar también las transitivas, de «Pinning the package versions», en [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/), los dos de Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). Qué hace MarkupSafe, de «Dependencies», en [Installation](https://flask.palletsprojects.com/en/stable/installation/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Que Jinja2 no lo hace por defecto, de [API](https://jinja.palletsprojects.com/en/stable/api/), en la documentación de Jinja, y que Flask lo activa, de [Templates](https://flask.palletsprojects.com/en/stable/templating/), los dos de Pallets, BSD-3-Clause. Cambios: traducción, resumen y ejemplo propios. Las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Python 3.12.3 y pip 24.0; `[…]` marca lo que se recortó.
