# Nada se pierde y nada entra dos veces

## Un lector por fuente

El programa de la práctica tiene un **lector** por formato: una función que recibe una línea y su ficha. Solo puede terminar de dos maneras: devuelve un evento o avisa que no la entiende. Este es el comienzo del lector de CSV:

```python
def leer_csv(linea, ficha):
    try:
        valores = next(csv.reader([linea], strict=True), [])
    except csv.Error as error:
        raise NoSeEntiende(f"CSV mal formado: {error}")
    if len(valores) != len(ficha["columnas"]):
        raise NoSeEntiende(f"tiene {len(valores)} campos y van {len(ficha['columnas'])}")
```

Para avisar usa una **excepción** (*exception*): `raise` corta la función, y quien la llamó decide qué hacer. `NoSeEntiende` es una excepción propia, creada para esto.

¿Por qué no cortar por las comas con `linea.split(",")`? Por títulos como este:

```text
irene.paz,alta,"Mapas, postales y otros papeles",ok
```

La coma de adentro es parte del título, y las comillas lo dicen. El módulo `csv` las respeta; `split` corta donde ve una coma. Con `strict=True`, además, una comilla que nunca se cierra es un error, y así se descubre una línea cortada.

## Atrapar solo lo que esperás

El programa que llama al lector guarda la línea en `rechazados` cuando recibe `NoSeEntiende`. **Solo esa excepción.** Si atrapara cualquiera, con `except Exception`, un error tuyo de tipeo mandaría todas las líneas a `rechazados`. El programa terminaría sin quejarse y las cuentas darían.

`rechazados` tampoco es un tacho de basura. Ahí hay hechos que ninguna consulta sobre `eventos` va a encontrar. Cuando una búsqueda no da nada, también hay que mirar ahí.

## Correrlo dos veces

El programa lee los archivos completos cada vez. Si el `id` ya está en alguna de las dos tablas, no lo guarda de nuevo. Por eso podés correrlo cada hora: entra solo lo que se agregó al final.

Eso tiene dos límites:

- **Si corregís un lector,** las filas viejas quedan como estaban, porque sus `id` ya existen. Hay que borrar la base y cargar todo de nuevo desde los archivos. Se puede porque los originales siguen ahí.
- **Si alguien reemplaza el archivo** por otro con el mismo nombre, la línea 5 ya no es la misma línea 5. Este programa lo nota, porque compara con `original`, y se detiene. Uno que solo mire el `id` se saltea la línea nueva sin avisar.

## Dos líneas iguales

```text
2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usuario=irene.paz desde=10.4.1.21 resultado=rechazado
2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usuario=irene.paz desde=10.4.1.21 resultado=rechazado
```

Pudo haber dos intentos en el mismo segundo. O uno solo, anotado o enviado dos veces. La tabla no lo puede decidir, así que no borra: guarda las dos y, en la segunda, `repite` lleva el `id` de la primera.

La regla exacta: una línea repite a otra si es **igual a una anterior de la misma fuente, sin contar la hora de llegada**. La llegada se deja afuera porque un lote reenviado llega más tarde, y con ella dos copias nunca serían iguales. `repite` apunta siempre a la primera, aunque haya tres.

Al contar, hacé las dos cuentas: con las repetidas y sin ellas (`WHERE repite IS NULL`). Si dan distinto, el resultado es un rango, y decirlo es parte de la respuesta.

El mismo hecho visto por **dos fuentes** es otra cosa. El cambio del agente está en su registro y en el del catálogo. Ninguno repite al otro: son dos testigos, y conviene conservar a los dos.

## Las tres cuentas

1. Las líneas de cada archivo son los eventos más los rechazados.
2. Correrlo otra vez no agrega filas.
3. De diez eventos al azar se llega a su línea original.

Las tres miran que **no se pierda ni se duplique nada**. Ninguna mira si el lector **entendió bien**. Eso se comprueba con líneas de las que ya sabés la respuesta, porque las pasaste a mano.

## Para llevarte

- Normalizar es interpretar. Por eso el original se guarda y el `id` lleva hasta él.
- Lo que falta queda en NULL; lo que no se entiende, en `desconocido`; lo que no se puede leer, en `rechazados` con su motivo. Nunca en `éxito`.
- Una hora sin zona no se adivina: la dice la línea, la dice la ficha o no entra.
- Una línea repetida se marca y no se borra. Que las cuentas den no prueba que las columnas estén bien.

> **Fuente:** por qué el separador puede ir dentro de un campo y qué hace `strict`, de la [guía de csv](https://docs.python.org/es/3/library/csv.html), de Python Software Foundation; solo se enlaza. Que estas funciones se hacen, por lo general, sin alterar los registros originales, del §3.2 de la [guía SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), del NIST, de dominio público en Estados Unidos. Guardar el original para volver a procesarlo, de `event.original` en [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event), de Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). El programa, la regla de `repite` y las tres cuentas son propios.
