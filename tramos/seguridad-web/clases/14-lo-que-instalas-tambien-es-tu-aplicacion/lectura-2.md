# De dónde sale el hash

## El mensaje que ofrece la respuesta

Volvamos al coro de la pregunta del comienzo. A su lista le falta un hash, el de `carteles-coro`. Alguien instala desde un espejo y pip contesta esto, recortado:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from
some requirements. [...] Add lines like these to your requirements files to
prevent tampering.
    carteles-coro==1.2.0 --hash=sha256:c41d77e0...
```

Parece la solución: copiar esa línea. Pero pip calculó ese hash **con el archivo que acaba de encontrar en el espejo**. Si el espejo tiene un paquete cambiado, copiarla lo deja aprobado, y desde ahí pip va a rechazar el bueno.

El hash que da una herramienta contesta «¿qué archivo es este?». No contesta «¿es el que quiero?». Para eso, antes de anotarlo, alguien tiene que decidir por qué confía en **ese** archivo. Por ejemplo:

- lo bajó del lugar donde publica el proyecto, y no del espejo que se quiere controlar;
- comparó el hash con el que muestra el proyecto en otro lado;
- miró qué cambió desde la versión anterior.

Ninguna prueba que el paquete sea bueno. Dejan dicho contra qué se comparó, y un cambio posterior se nota.

## Cuando no coincide

Con todos los hashes puestos, un archivo cambiado da otro error:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. [...]
        Expected sha256 5a9e02b6...
             Got        c41d77e0...
```

`Expected` es lo que dice tu archivo. `Got` es lo que llegó. pip no sabe cuál está bien: sabe que son distintos. Hay varias explicaciones:

| Qué pasó | Cómo se distingue |
| --- | --- |
| Cambiaste la versión y dejaste el hash viejo | Lo ves en tu propio cambio |
| Es la misma versión, armada para otro sistema | El nombre del archivo es otro. Esa versión puede llevar varios hashes, uno por archivo |
| El archivo se dañó al bajar | Bajado de nuevo, coincide |
| Alguien cambió el paquete | Mismo nombre de archivo, otro contenido, y sigue así al repetir |

Las primeras tres tienen una explicación que se puede comprobar. Mientras no la tengas, **no se instala y no se toca el hash**. Copiar `Got` sobre `Expected` hace desaparecer el mensaje y también el control.

## El entorno que ya lo tenía

Para probar sin mezclar, Python usa **entornos virtuales**: carpetas donde se instalan paquetes, separadas entre sí y del Python del sistema.

Supongamos un entorno donde ya se instaló el `carteles-coro` cambiado. Ahora agregás los hashes y repetís la instalación ahí mismo, desde una carpeta con el archivo bueno. pip mira qué hay, encuentra `carteles-coro` 1.2.0 y contesta:

```text
Requirement already satisfied: carteles-coro==1.2.0
```

Termina sin error. **No comparó ningún hash**: ya había algo con ese nombre y ese número, y no buscó el archivo. El paquete cambiado sigue ahí.

El hash se revisa al instalar, no después. De eso salen dos reglas:

- Para probar un arreglo, usá un ____ nuevo.
- Lo que se instaló antes de tener hashes no queda aprobado por haberlos agregado.

Pensá qué palabra va en el hueco y por qué no alcanza con repetir el comando.

## Qué se arregla y qué queda

La causa era que la lista dejaba abierta la pregunta «¿cuál 1.2.0?». El hash la cierra. Revisar cada tanto quién puede escribir en el espejo también ayuda, y no reemplaza al hash: baja la probabilidad de un cambio, pero no lo muestra.

> **Fuente:** para qué sirve `--require-hashes`, que muestra el hash de lo que bajó, y que una versión puede tener varios, adaptados de «Hash-checking Mode» en [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), de los desarrolladores de pip, licencia [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt). Cambios: resumen, traducción y ejemplos propios. Los mensajes son de pip, recortados. El paquete y los hashes de estos ejemplos son inventados; la prueba automática del laboratorio produce los mismos mensajes con los paquetes de la práctica. La tabla y las reglas son propias.
