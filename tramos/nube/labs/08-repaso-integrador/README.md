# Repaso integrador

Un caso inventado. Un programa arma la nube de una organización en una carpeta, le hace entre cinco y siete cambios al azar y guarda la respuesta aparte. Contestás diez pedidos de acceso en papel, completás un comando que compara la nube con lo decidido, la corregís y recién entonces mirás qué había cambiado. Nada se conecta a un proveedor ni necesita una cuenta.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `nube.py` | Arma un caso, compara tus diez respuestas y muestra la lista de cambios. |
| `piezas.py` | Lo que ya viene hecho para tu programa, con el evaluador de la clase 2. Se puede leer. |
| `revisar.py` | Prueba tu programa y revisa la nube corregida. |
| `inicial/` | El programa con sus cinco huecos. |
| `caso.py`, `solucion/` | Tienen las respuestas: los cambios posibles y el programa completo. Para después. |

`armar` crea `trabajo/`, con `comprobar.py` y una carpeta por caso: `practica`, `ensayo` o `evaluacion`. Esta última es para la evaluación del tramo: no la armes antes. `python3 nube.py armar en` lo prepara en inglés; los archivos JSON quedan en español. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 nube.py armar
python3 nube.py pedidos practica
python3 revisar.py programa
python3 trabajo/comprobar.py practica
python3 nube.py respuesta practica
python3 revisar.py nube practica
```

`respuesta` va después de corregir. `bash check.sh` hace las dos revisiones juntas. Con `--numero` y un número entero, `armar` repite ese caso; sin él, elige uno y te dice cuál. Para armar otro, cambiale el nombre a la carpeta del anterior.

La respuesta no está protegida: `respuesta.sellada` y `caso.py` se pueden abrir. Están aparte para que no la leas sin querer.

## Los diez pedidos

`pedidos.csv` se separa con coma o con punto y coma. En `previsto` va `permitido`, `está prohibido`, `no hay permiso` o `no lo puedo evaluar`. En `linea`, el `Sid` de la línea que decide, o `lista` si decide la lista de acceso. Se comparan con la nube **como te llegó**, aunque ya la hayas corregido. El programa no lee `explicacion`.

## Qué revisa, y qué no

`revisar.py programa` prueba lo que hayas completado con ochenta nubes: sin cambios, con un cambio cada vez, y con archivos que faltan.

`revisar.py nube CASO` mira qué permite tu nube, no cómo la escribiste. La mira también con el bloqueo general apagado y con otras etiquetas. Acepta más de una corrección: por ejemplo, el bloqueo prendido, o apagado con su fila actualizada. En `decidido.json` podés sumar filas; las que había cambian solo si un pedido lo autoriza. Si volvés atrás algo que tenía pedido, avisa y no lo toma como falla. No lee tu tabla, tu orden ni tu página: eso lo comparás con la solución.

El evaluador es un recorte para estudiar: archivos de S3 en una sola cuenta, con `Effect`, `Principal`, `Action`, `Resource` y tres condiciones. No lo uses para decidir sobre una cuenta real. Los archivos de `nube/` son un resumen inventado, y no lo que exporta un proveedor.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/practica/ ya existe` | Ya lo armaste. Seguí con ese caso o cambiale el nombre a la carpeta. |
| `Falta contestar` | Quedan pedidos sin `previsto`. Primero los diez. |
| `tiene columnas de más` | Un texto lleva comas y le faltan las comillas dobles. |
| `NotImplementedError: hueco…` | Queda un hueco en `comprobar.py`. `python3 revisar.py programa` prueba lo que ya completaste. |
| `no se puede cargar` | Hay un error de escritura en tu programa. Mirá los dos puntos y los espacios del comienzo. |
| `Tu programa se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |
| `no se puede leer: Expecting…` | Un JSON quedó mal escrito, casi siempre por una coma de más o de menos. El mensaje dice el renglón. |
| `Falta cerrar la regla` | El bloqueo general la está tapando. Sacala del depósito. |

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
