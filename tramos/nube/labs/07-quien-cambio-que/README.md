# ¿Quién cambió qué?

Un caso inventado. Leés un día de registro de auditoría en el formato de AWS CloudTrail, armás la línea de tiempo de un cambio, clasificás lo que se afirma sobre él y completás dos búsquedas en Python. El programa no se conecta a nada ni necesita una cuenta.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `red/registro.json` | Los dieciocho eventos de la Red de Bibliotecas Populares Calafate. |
| `museo/`, `taller/` | Los del caso nuevo y los del error plantado. |
| `piezas.py` | Lo que ya viene hecho para tu programa. Se puede leer. |
| `registro.py` | Prepara la práctica, muestra los eventos y corre tus búsquedas. |
| `revisar.py` | Revisa lo que escribiste. Tiene las respuestas: abrilo después de terminar. |
| `inicial/` | El programa con sus tres huecos. |
| `solucion/` | El programa completo y las tablas. Para después. |

`preparar` crea `trabajo/`, con `busquedas.py`, `linea.csv`, `ocho.csv`, `casos.csv` y `museo.csv`. `python3 registro.py preparar en` los prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 registro.py preparar
python3 registro.py lista red
python3 registro.py lista red --sin-sesion
python3 registro.py ver red r-07
python3 revisar.py linea
python3 revisar.py ocho
python3 registro.py buscar red
python3 revisar.py busquedas
python3 revisar.py casos
python3 revisar.py museo
python3 revisar.py
```

El último revisa todo junto. `bash check.sh` hace lo mismo. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Las tablas

Se separan con coma o con punto y coma. Si un texto lleva comas, va entre comillas dobles. Los nombres de los campos van como en el archivo: `errorCode`, `sourceIPAddress`. Podés poner la ruta entera, `userIdentity.arn`, y más de uno.

- **`linea.csv`:** una fila por pedido, ordenadas por hora. `quien` lleva la sesión si el rol es compartido. En los demás, el nombre del rol. `resultado` lleva `hecho` o `rechazado`. En un rechazo, `campo` lleva `errorCode`. Podés sumar más pedidos de los que se piden.
- **`ocho.csv` y `museo.csv`:** `veredicto` lleva `la muestra`, `la contradice` o `no se puede saber`. En los dos primeros van `evento` y `campo`; en el tercero, `falta`.
- **`casos.csv`:** `busqueda` lleva `politica` o `apagado`; `previsto`, `aparece` o `no aparece`; y `porque` no puede quedar vacío. Si tu programa da lo contrario y el programa está bien, no cambies lo previsto: escribí en `explicacion` qué no miraste.

El revisor no lee `que`, `falta`, `porque` ni `explicacion`: mira que no estén vacíos donde hacen falta, y eso lo comparás vos con la solución.

## Qué hace, y qué no

Los eventos son un recorte de los campos de CloudTrail, con valores inventados. Un evento real trae más campos, y un identificador más largo. `accessKeyId` viene vacío a propósito: AWS avisa que puede pasar.

Las búsquedas miran solo los pedidos que nombra la consigna. No ven cambios en el bloqueo general, en las listas de acceso ni en los permisos de cada identidad, y no entienden la otra manera que tiene AWS de elegir qué se anota, los selectores avanzados. Es para estudiar: no lo uses para decidir sobre una cuenta real.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/ ya existe` | Ya lo preparaste. Seguí con esos archivos o cambiale el nombre a la carpeta. |
| `El primer renglón de … tiene que ser` | Se borró o cambió el encabezado de la tabla. Copiá el que dice el mensaje. |
| `hay columnas de más` | Un texto tiene comas y le faltan las comillas dobles. |
| `Falta completar el hueco…` | Queda un `raise NotImplementedError` en `busquedas.py`. |
| `no se puede cargar` | Hay un error de escritura en tu programa. El mensaje dice en qué renglón. Mirá los dos puntos y los espacios del comienzo. |
| `Tu programa se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
