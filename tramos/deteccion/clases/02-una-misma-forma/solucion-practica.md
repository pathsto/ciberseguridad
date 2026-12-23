# Solución: tres registros, una tabla

Las salidas de esta página son reales. Se obtuvieron el 23 de diciembre de 2026 corriendo estos programas con Python 3.14 y SQLite 3.53 en macOS, y el laboratorio las vuelve a comparar en Ubuntu 24.04 cada vez que cambia. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

Tu lector no tiene que ser igual a este. Importa qué queda en las tablas.

## 1. Cuatro campos de Elastic

| Campo de ECS | Qué guarda | Nuestra columna | En qué se diferencian |
| --- | --- | --- | --- |
| `@timestamp` | Cuándo se originó el evento, por lo general según la fuente | `hora` | Si la fuente no trae la hora, ECS suele poner la primera vez que se recibió |
| `event.ingested` | Cuándo llegó al lugar central donde se guarda | `hora_llegada` | La nuestra viene escrita en la línea por quien la recibe. ECS tiene además `event.created`, cuando la leyó por primera vez el programa que la recoge |
| `event.outcome` | Si fue un éxito o un fallo, según quien produjo el evento | `resultado` | ECS admite `success`, `failure` y `unknown` |
| `event.original` | El texto completo, sin partir | `original` | Guardan lo mismo |

- Sin la hora del hecho, ECS suele usar la de llegada; nuestro programa rechaza la línea. ECS conserva el evento a la vista, con una hora que puede estar lejos de la real. El nuestro no guarda horas dudosas, pero obliga a mirar `rechazados`. Las dos elecciones valen si están escritas.
- No se completa cuando un resultado no tiene sentido para el evento, como en una métrica. En nuestra tabla, las señales.
- No. En ECS, `unknown` es para cuando **la fuente** no sabe cómo salió: por ejemplo, anotó un pedido y no la respuesta. Nuestro `desconocido` dice que **nosotros** no sabemos qué quiso decir la fuente.
- Una frase posible: `hora` dice cuándo pasó según el reloj del equipo, y `hora_llegada`, desde cuándo se podía encontrar en la carpeta común.

## 2. Siete líneas a mano

| Línea | Destino | Lo que había que decidir |
| --- | --- | --- |
| `ingresos.log:1` | Evento | `hora` `2026-11-10T02:40:00Z`: cambia el día. `objeto` es `respaldar --destino=/srv/copias`, con su `=`. `origen` en NULL |
| `ingresos.log:8` | Evento | `resultado` es `desconocido`: la ficha no nombra `vencido` |
| `ingresos.log:10` | Rechazada | Se cortó dentro de las comillas |
| `ingresos.log:16` | Rechazada | Se cortó en la dirección: no hay `resultado` |
| `ingresos.log:20` | Evento | `hora` `2026-11-10T12:07:19Z`, llegada `2026-11-10T13:10:00Z`. `repite` es `ingresos.log:14` |
| `catalogo.csv:4` | Rechazada | Hora sin zona, y la ficha dice `null` |
| `agente.jsonl:4` | Evento | `resultado` es `fallo`: `denegado` está en la ficha. `actor` es `asistente-catalogo` y `en_nombre_de`, `rocio.vera` |

En todas, `en_nombre_de` queda en NULL salvo en la del agente. La cuenta `mostrador` de la línea 20 es compartida: `actor` guarda ese nombre, y quién la usó no se sabe con esa línea.

## 3. Los dos lectores que ya están

- `a_utc` prueba primero con la zona que trae la línea. Si no hay, mira la ficha. Si la ficha tampoco dice, rechaza. Un texto que no es una hora se rechaza antes de mirar la ficha.
- `ficha["resultados"].get(resultado, "desconocido")`: si la palabra no está en la ficha, `get` devuelve lo segundo.
- Una señal no tiene resultado, y pedírselo mandaría todas las señales a `rechazados`.
- Los valores de la línea salvo el primero, que es la llegada. Sirve para encontrar líneas repetidas aunque hayan llegado a otra hora.

El corte por comas parte el título en dos y deja las comillas adentro:

```text
['irene.paz', 'alta', '"Mapas', ' postales y otros papeles"', 'ok']
['irene.paz', 'alta', 'Mapas, postales y otros papeles', 'ok']
```

La carga, con el lector de texto sin completar:

```text
ingresos.log: falta completar su lector
catalogo.csv: eventos nuevos 8, rechazados nuevos 2
agente.jsonl: eventos nuevos 7, rechazados nuevos 1
```

```text
id | motivo
catalogo.csv:4 | hora sin zona, y la ficha no dice cuál es
catalogo.csv:7 | CSV mal formado: unexpected end of data
agente.jsonl:5 | JSON mal formado: Unterminated string starting at
```

`catalogo.csv:10` repite a la 8, con casi cincuenta minutos entre una llegada y otra. `agente.jsonl:7` quedó en `desconocido`: `parcial` no está en la ficha.

`agente.jsonl:3` y `catalogo.csv:3` son dos fuentes que vieron el mismo cambio, y `repite` compara dentro de una sola. Con las dos sabés que el agente dice haberlo hecho **y** que el catálogo lo registró; y a pedido de quién, que solo está en una.

**Demuestra** qué dijo cada fuente. **No demuestra** que las fuentes digan la verdad ni que hayan anotado todo.

## 4. El lector de texto

```python
def leer_texto(linea, ficha):
    """<llegada>|<fecha> <hora> <equipo> <accion> [clave=valor ...]"""
    llegada, _, resto = linea.partition("|")
    try:
        palabras = shlex.split(resto)  # corta por espacios y respeta las comillas dobles
    except ValueError:
        raise NoSeEntiende("quedó una comilla sin cerrar")

    if len(palabras) < 4:
        raise NoSeEntiende("faltan la hora, el equipo o la acción")
    fecha, hora, equipo, accion = palabras[:4]
    campos = {}
    for palabra in palabras[4:]:
        clave, _, valor = palabra.partition("=")
        campos[clave] = valor
    if accion != "señal":
        exigir(campos, "usuario", "resultado")
    return evento(ficha, comparar=resto,
                  llegada=llegada, hora=f"{fecha} {hora}", equipo=equipo, accion=accion,
                  actor=campos.get("usuario"), objeto=campos.get("orden"),
                  resultado=campos.get("resultado"), origen=campos.get("desde"))
```

```text
ingresos.log: eventos nuevos 20, rechazados nuevos 2
catalogo.csv: eventos nuevos 8, rechazados nuevos 2
agente.jsonl: eventos nuevos 7, rechazados nuevos 1
```

20 eventos, 2 rechazados y 4 eventos con `repite`: la línea 6 y las tres del lote de las 13:10.

```text
id | hora | hora_llegada | fuente | equipo | actor | en_nombre_de | accion | objeto | resultado | origen | original | repite
ingresos.log:1 | 2026-11-10T02:40:00Z | 2026-11-10T11:00:02Z | ingresos | catalogo-1 | copias | NULL | sudo | respaldar --destino=/srv/copias | éxito | NULL | 2026-11-10T11:00:02Z|2026-11-09 23:40:00 catalogo-1 sudo usuario=copias orden="respaldar --destino=/srv/copias" resultado=aceptado | NULL
ingresos.log:20 | 2026-11-10T12:07:19Z | 2026-11-10T13:10:00Z | ingresos | mostrador-1 | mostrador | NULL | ingreso | NULL | fallo | NULL | 2026-11-10T13:10:00Z|2026-11-10 09:07:19 mostrador-1 ingreso usuario=mostrador resultado=rechazado | ingresos.log:14
ingresos.log:8 | 2026-11-10T11:18:31Z | 2026-11-10T11:18:33Z | ingresos | catalogo-1 | rocio.vera | NULL | ingreso | NULL | desconocido | 10.4.1.23 | 2026-11-10T11:18:33Z|2026-11-10 08:18:31 catalogo-1 ingreso usuario=rocio.vera desde=10.4.1.23 resultado=vencido | NULL
```

```text
id | motivo
ingresos.log:10 | quedó una comilla sin cerrar
ingresos.log:16 | falta resultado
```

```text
id | repite
ingresos.log:6 | ingresos.log:5
ingresos.log:19 | ingresos.log:13
ingresos.log:20 | ingresos.log:14
ingresos.log:21 | ingresos.log:15
```

- Si no borraras `eventos.db`, las filas viejas quedarían como estaban: sus `id` ya existen y el programa no las toca. Un rechazo viejo seguiría rechazado aunque el lector nuevo entienda la línea.
- `ingreso usua` tiene cuatro palabras y una quinta sin `=`. `partition` devuelve un valor vacío, y `exigir` avisa que falta `usuario`. Con `clave, valor = palabra.split("=")` saldría `ValueError`, y el programa se detendría. Cortada en la hora o vacía, faltan palabras.
- Con `split("=")` también se rompería la línea 1, porque su orden tiene otro `=`.
- `desde` no se puede exigir: la línea 4 es un ingreso en el propio mostrador y está completa.

Si te falló el verificador y las tres cuentas dan, es lo esperable: miran cosas distintas.

## 5. Tres cuentas, y lo que no ven

Con `python3 cuentas.py 7` salen siempre estos diez eventos. Sin el número, son otros cada vez:

```text
1. Líneas = eventos + rechazados
   ingresos.log: líneas 22, eventos 20, rechazados 2: da
   catalogo.csv: líneas 10, eventos 8, rechazados 2: da
   agente.jsonl: líneas 8, eventos 7, rechazados 1: da
2. Correrlo otra vez no cambia nada
ingresos.log: eventos nuevos 0, rechazados nuevos 0
catalogo.csv: eventos nuevos 0, rechazados nuevos 0
agente.jsonl: eventos nuevos 0, rechazados nuevos 0
   igual que antes
3. Del evento a su línea
   ingresos.log:15: es la misma línea
   catalogo.csv:2: es la misma línea
   ingresos.log:20: es la misma línea
   agente.jsonl:4: es la misma línea
   agente.jsonl:3: es la misma línea
   ingresos.log:21: es la misma línea
   ingresos.log:12: es la misma línea
   ingresos.log:6: es la misma línea
   catalogo.csv:5: es la misma línea
   ingresos.log:13: es la misma línea
```

Al cambiar `"desconocido"` por `"éxito"`, las tres cuentas **siguen dando**: hay las mismas filas y los mismos originales. El verificador, en cambio, muestra fallas en la columna `resultado`, porque compara con lo que cada línea tendría que dar.

Qué encuentra cada una:

- La primera, una línea que no fue a ninguna tabla: por ejemplo, una línea en blanco que el lector se salteó. Si el archivo no tiene ninguna, como los de esta práctica, ese error no se nota.
- La segunda, un `id` que cambia en cada carga.
- La tercera, un número de línea corrido en uno.

Si alguien edita una línea ya cargada, la carga misma se detiene, porque no coincide con `original`.

Pasarían las tres: guardar la llegada en `hora`, poner la `Z` sin convertir, tomar por éxito lo que no se conoce, dejar un texto vacío donde va NULL o rechazar todo.

**«Afiches repetidos».** En `eventos`:

```text
id | hora | actor | accion | resultado
agente.jsonl:4 | 2026-11-10T11:21:09Z | asistente-catalogo | baja | fallo
```

En `rechazados`:

```text
id | motivo | original
catalogo.csv:4 | hora sin zona, y la ficha no dice cuál es | 2026-11-10T11:24:09Z,2026-11-10T08:24:08,catalogo-1,rocio.vera,baja,Afiches repetidos,ok,10.4.1.23
```

Con la primera sola se diría: «lo intentó el agente y no pudo; nadie lo dio de baja». El registro del catálogo dice otra cosa: hay una baja con `ok`, hecha con la cuenta `rocio.vera`. Está en `rechazados` porque no trae la zona.

- **Se sabe:** el registro del catálogo dice que esa cuenta la dio de baja y salió bien. La línea llegó a las 11:24:09Z.
- **No se sabe:** la hora exacta. Si la zona es `-03:00`, fue a las 11:24:08Z, un segundo antes de llegar. Es lo más probable, pero esa fuente también manda líneas atrasadas. Tampoco se sabe quién usaba la cuenta.
- **A quién preguntarle:** a quien mantiene el catálogo, por qué esa línea salió sin zona y qué reloj la escribió. Con esa respuesta se corrige la ficha y se carga de nuevo.

## 6. El refugio de montaña

| `id` | `hora` | `resultado` | `repite` |
| --- | --- | --- | --- |
| `alquileres.txt:1` | `2026-08-02T12:00:00Z` | NULL | NULL |
| `alquileres.txt:2` | `2026-08-02T12:10:07Z` | `éxito` | NULL |
| `alquileres.txt:3` | `2026-08-02T12:10:29Z` | `éxito` | NULL |
| `alquileres.txt:4` | `2026-08-02T12:40:00Z` | `éxito` | NULL |
| `alquileres.txt:5` | `2026-08-02T12:52:10Z` | `desconocido` | NULL |
| `alquileres.txt:6` | Rechazada: tiene 5 campos y van 6 | | |
| `alquileres.txt:7` | `2026-08-02T12:10:29Z` | `éxito` | `alquileres.txt:3` |

1. **La cuenta es cierta; la conclusión no se sigue.** Seis más uno da siete. Eso dice que no se perdió ninguna línea, no que las columnas estén bien. Las frases 3 y 4 muestran dos que no lo están.
2. **No se puede afirmar.** Hay dos seguros, las líneas 2 y 3. La 7 repite a la 3: son dos o tres. Además, la línea 6 es una acción cortada que podría ser otro alquiler, y la 5 terminó «a medias».
3. **Equivocada.** La línea 4 trae su propia zona, la `Z`, y vale la de la línea: 12:40:00Z. La ficha se usa cuando la línea no dice nada. La llegada, tres segundos después, es coherente con eso.
4. **No se sabe.** `a medias` no está en la ficha: `desconocido`.
5. **El dato es cierto; las dos conclusiones, no.** La demora hace pensar en un reenvío, pero también pudo haber dos alquileres en el mismo segundo y una línea que llegó tarde. No se borra: se marca y se cuenta de las dos formas.

La primera pregunta puede ser cualquiera de estas, si decís qué cambia. «¿El puesto reenvía líneas cuando vuelve la conexión?»: si no lo hace, los alquileres pasan a ser tres; si lo hace, la copia es lo más probable, y falta otra fuente para asegurarlo. «¿Qué quiere decir “a medias”?»: la línea 5 pasa a `éxito` o a `fallo`. «¿Por qué una línea trae `Z` y las demás no?»: si la `Z` está mal puesta, la hora de la devolución cambia tres horas.
