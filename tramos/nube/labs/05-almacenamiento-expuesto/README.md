# ¿A quién le llega este archivo?

Un caso inventado. Predecís si un archivo guardado en la nube le llega a alguien de afuera, completás una función que contesta lo mismo, corregís los depósitos que sobran y armás un enlace firmado. Las políticas y las listas de acceso son archivos en el formato de AWS: el programa no se conecta a nada ni necesita una cuenta.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `red/` | Los ocho depósitos de la Red de Bibliotecas Populares Calafate. |
| `teatro/`, `radio/` | Los del caso nuevo y los del error plantado. |
| `cuentas.json`, en cada carpeta | Las cuentas y si su bloqueo general está prendido. |
| `piezas.py` | Lo que ya viene hecho para tus programas. Se puede leer. |
| `evaluar.py` | Prepara la práctica, arma las tablas y prueba un depósito o un enlace suelto. |
| `revisar.py` | Revisa lo que escribiste. Tiene los casos con su respuesta: abrilo después de terminar. |
| `inicial/` | Los dos programas con sus cinco huecos. |
| `solucion/` | Los programas completos, las tablas y los depósitos corregidos. Para después. |

`preparar` crea `trabajo/`, con `publico.py`, `enlaces.py`, `ocho.csv`, `enlaces.csv`, `teatro.csv`, dos claves inventadas en `claves.json` y una copia de los ocho depósitos en `depositos/`. `python3 evaluar.py preparar en` los prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 evaluar.py preparar
python3 revisar.py publico
python3 evaluar.py tabla ocho
python3 revisar.py arreglo
python3 revisar.py enlaces
python3 evaluar.py tabla enlaces
python3 evaluar.py tabla teatro
python3 revisar.py
```

El último comando revisa todo. Con Bash también sirven `bash preparar.sh` y `bash check.sh`. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

Para un depósito suelto, la carpeta y el nombre. Las opciones se pueden juntar:

```sh
python3 evaluar.py mirar red red-calafate-planillas --sin-bloqueo
python3 evaluar.py mirar trabajo red-calafate-fotos --etiqueta estado=publicado
python3 evaluar.py mirar trabajo red-calafate-fotos --sin-etiqueta
```

`red`, `teatro` y `radio` son los originales; `trabajo`, tus copias. `tabla` siempre usa los originales.

Para un enlace: un nombre, el archivo y cuándo vence. Después, el nombre y la hora en que se abre.

```sh
python3 evaluar.py armar tallerista red-calafate-planillas/turnos/2027-03.csv 2027-03-15T10:15:00Z
python3 evaluar.py abrir tallerista 2027-03-15T10:05:00Z
python3 evaluar.py retirar enlaces-marzo
```

`armar` usa la primera clave que queda en `claves.json`; con un cuarto dato, `enlaces-abril`, usa esa.

## Las tablas

En `ocho.csv` y `teatro.csv`:

- `previsto` lleva uno de estos cuatro: `cualquiera`, `cualquiera con cuenta`, `nadie de afuera` o `no lo puedo evaluar`.
- `regla` lleva la que decidió, una sola: el `Sid` de una línea, `lista`, `bloqueo` o `ninguna`. Si decidió el bloqueo o un `Deny`, podés nombrar al lado qué lo abriría. Con `no lo puedo evaluar`, poné lo que quieras.
- `sin_bloqueo` lleva lo mismo que `previsto`, o `igual`.

En `enlaces.csv`, `previsto` lleva `entra` o `se rechaza`, y `regla`, solo si se rechaza, `firma`, `vencido` o `clave`.

`explicacion` va solo donde tu predicción difiera. Una predicción equivocada y explicada está bien: no la cambies. Se separan con coma o con punto y coma. Si un texto lleva comas, va entre comillas dobles.

## Qué lee, y qué no

Contesta por alguien de afuera, que no es de la organización `o-ejemplo2027`, cuando pide leer un archivo. Lee la política del depósito, con las condiciones `StringEquals`, `StringLike` y `StringNotEquals` sobre una etiqueta del archivo, y las dos de igualdad sobre `aws:PrincipalOrgID`; los grupos de la lista de acceso de ese archivo; y el bloqueo general, como si fuera un solo interruptor. Ante otra cosa contesta «no lo puedo evaluar».

Es para estudiar. No reemplaza a las herramientas del proveedor: no lo uses para decidir sobre una cuenta real. Los enlaces tampoco usan el formato de ningún proveedor, y las claves están a la vista porque son inventadas.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `python3: command not found` | Probá con `python` o `py`. Si tampoco, falta instalar Python 3. |
| `can't open file` | No estás en esta carpeta. Entrá con `cd` y repetí. |
| `trabajo/ ya existe` | Ya lo preparaste. Seguí con esos archivos o cambiale el nombre a la carpeta. |
| `Falta completar el hueco…` | Queda un `raise NotImplementedError` en el archivo que nombra. |
| `no se puede cargar` | Hay un error de escritura en tu programa. El mensaje dice en qué renglón. Mirá los dos puntos y los espacios del comienzo. |
| `Tu programa se cortó en el renglón…` | El programa empezó y falló ahí. Lo que sigue es el mensaje de Python. |
| `no se puede leer como JSON` | Al corregir un depósito quedó una coma de más o de menos, o una llave sin cerrar. El mensaje dice en qué renglón. Si no lo encontrás, copiá de nuevo ese archivo desde `red/`. |
| `no lo puedo evaluar, por…` | Tu arreglo usa algo que la clase no lee. Buscá otra manera. |
| `La clave «enlaces-marzo» no está` | Ya la retiraste. Volvé a escribirla en `claves.json` como está acá abajo. |

`claves.json` empieza así:

```json
{
  "enlaces-marzo": "clave-inventada-para-la-clase",
  "enlaces-abril": "otra-clave-inventada"
}
```

Si no lo resolvés, compará tu archivo con el de `solucion/`: anotá qué renglón cambió y seguí.
