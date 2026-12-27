# Un evaluador de políticas

Un caso inventado. Predecís si un pedido se permite, completás un programa que contesta lo mismo y comparás las dos respuestas. Las políticas son archivos en el formato de AWS: el programa no se conecta a nada ni necesita una cuenta.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `red/` | Las cinco políticas y los diez pedidos de la Red de Bibliotecas Populares Calafate. |
| `trampas/`, `caso/`, `vivero/` | Lo mismo para las cuatro trampas, la imprenta y el error plantado. |
| `adjuntas.json`, en cada carpeta | Dónde está puesta cada política: una identidad o un depósito. |
| `piezas.py` | Lo que ya viene hecho para tu evaluador. Se puede leer. |
| `evaluar.py` | Prepara la práctica, arma las tablas y evalúa un pedido suelto. |
| `revisar.py` | Revisa lo que escribiste. Tiene los casos con su respuesta: abrilo después de terminar. |
| `inicial/` | El evaluador con los cuatro huecos. |
| `solucion/` | El evaluador completo y las tres tablas. Para después. |

`preparar` crea `trabajo/`, con `evaluador.py`, `diez.csv`, `trampas.csv` y `caso.csv` para completar. `python3 evaluar.py preparar en` los prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 evaluar.py preparar
python3 revisar.py evaluador
python3 evaluar.py tabla diez
python3 evaluar.py tabla trampas
python3 evaluar.py tabla caso
python3 revisar.py
```

El último comando revisa todo. Con Bash también sirven `bash preparar.sh` y `bash check.sh`. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

Para evaluar un pedido suelto: carpeta, quién, acción, recurso y, si hace falta, los datos que trae.

```sh
python3 evaluar.py pedir red role/asistente-consultas s3:GetObject \
  red-calafate-catalogo/fichas/0457.json s3:ExistingObjectTag/estado=publicado
```

Con `--con-permiso` al final, contesta como si a la política de esa identidad le hubieran sumado un `Allow` para justo ese pedido.

## Las tablas

- `previsto` lleva uno de estos cuatro: `permitido`, `está prohibido`, `no hay permiso` o `no lo puedo evaluar`.
- `linea` lleva un solo `Sid`, el de la línea que decide. Si no hay permiso o no se puede evaluar, puede ir vacía o decir lo que quieras.
- `explicacion` va solo donde tu predicción difiera. Una predicción equivocada y explicada está bien: no la cambies.

Se separan con coma o con punto y coma. Si un texto lleva comas, va entre comillas dobles.

## Qué lee el evaluador, y qué no

Lee `Effect`, `Principal`, `Action` y `Resource` con `*` y `?`, y las condiciones `StringEquals`, `StringLike` y `StringNotEquals`, sobre S3, el servicio de archivos, y dentro de una sola cuenta. Si una política que toca el pedido tiene otra cosa, contesta «no lo puedo evaluar», aunque otra línea alcanzara para decidir. También con acciones de otro servicio, con variables como `${aws:username}` o con un `Principal` que nombra a una cuenta entera.

Es para estudiar. No reemplaza al del proveedor, que mira más tipos de políticas: no lo uses para decidir sobre una cuenta real.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/ ya existe` | Ya lo preparaste. Seguí con esos archivos o cambiale el nombre a la carpeta. |
| `Falta completar el hueco…` | Queda un `raise NotImplementedError` en `trabajo/evaluador.py`. |
| `no se puede cargar` | Hay un error de escritura en `trabajo/evaluador.py`. El mensaje dice en qué renglón. Mirá los dos puntos y los espacios del comienzo. |
| `Tu evaluador se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |
| `falta la línea que decide` | «Permitido» y «está prohibido» llevan un `Sid`. |
| `Aviso: ninguna política…` | En `pedir`, un nombre puede estar mal escrito. |

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
