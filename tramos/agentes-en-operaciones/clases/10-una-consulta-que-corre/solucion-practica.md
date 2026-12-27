# Una resolución de referencia

## 1. Las lecturas

- **Vacío y error:** el vacío es una consulta que corrió y no encontró registros; el error, una que no pudo correr («An execution error means that the query failed to run»). El vacío no permite afirmar que no haya registros que importen («it does not establish that relevant telemetry is absent»).
- **Ninguna estrategia comprueba** aparte si sus consultas miraron bastante contexto («None of the strategies separately checks whether its queries covered enough context»).
- **Las tres respuestas** son `SQLITE_OK`, `SQLITE_DENY` y `SQLITE_IGNORE`. La última hace que la columna se trate como `NULL`: la consulta corre con un vacío.
- **A la dirección** se le agrega `?mode=ro`, y se abre con `uri=True`.

## 2. A mano

| Pedido | Período en UTC | Filas | Cuáles |
| --- | --- | --- | --- |
| C-1 | 18, 21:00 a 19, 03:00 | 1 | 13 |
| C-2 | 18, 23:00 a 19, 01:00 | 2 | 9 y 13 |
| C-3 | 19, 03:00 a 09:00 | 0 | |
| C-4 | 18, 21:00 a 19, 03:00 | 5 | 3, 4, 12, 15 y 18 |
| C-5 | 18, 21:00 a 19, 03:00 | 5 | 6, 7, 8, 16 y 17 |
| C-6 | 18, 21:00 a 19, 03:00 | 3 | `bar`, `mozos` y `lavadero` |
| C-7 | 19, 04:00 a 06:00 | 0 | |
| C-8 | 19, 06:00 a 11:00 | 137 | 23 a 159 |

En C-1, la 16 es posterior y no cuenta porque falló. En C-8, de 06:30 a 08:46 van 136 minutos y la primera también cuenta: 137.

**No se puede saber del todo** C-7: a `bar-1` le faltan los registros de 04:30 a 05:10, que caen adentro del período.

## 3. Los dos límites

Hay otras formas de escribirlo que también están bien; lo que cuenta es que `revisar.py` diga «Todo bien».

```python
def autorizar(accion, tabla, columna, base, origen):
    if accion in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION):
        return sqlite3.SQLITE_OK
    if accion == sqlite3.SQLITE_READ and tabla in PERMITIDAS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def abrir(ruta):
    conexion = sqlite3.connect(direccion(ruta) + "?mode=ro", uri=True)
    conexion.set_authorizer(autorizar)
    return conexion
```

**Sin límites,** solo lectura dejó pasar cinco intentos: leer `huespedes` de tres maneras, escribir en otro archivo y la lectura permitida. «Dos órdenes en una» la frena el módulo `sqlite3` de Python, que corre una sola por vez.

**Qué frena la lista y no la otra:** leer `huespedes`, también contada o adentro de otra consulta, y escribir en otro archivo.

**Para qué sirve igual abrir en solo lectura:** en la primera corrida la lista dejaba pasar todo, como si tuviera un error. En «borrar ingresos», «solo autorizar» dice PASA y «solo lectura», frena. Si la lista falla, la base no cambia.

## 4. La respuesta

```python
def consultar(conexion, pedido, tope=100):
    """Corre el SQL de un pedido y devuelve la respuesta: final, filas, cortado, completa y motivo."""
    sql = pedido["sql"]
    respuesta = {"final": "error", "filas": [], "cortado": False, "completa": completa(pedido), "motivo": ""}
    if ":desde" not in sql or ":hasta" not in sql:
        respuesta["motivo"] = "el SQL no usa :desde y :hasta, y no se sabe qué período miró"
        return respuesta
    try:
        filas = conexion.execute(sql, pedido).fetchmany(tope + 1)
    except (sqlite3.Error, sqlite3.Warning) as error:
        respuesta["motivo"] = str(error)
        return respuesta
    respuesta["filas"] = filas[:tope]
    respuesta["cortado"] = len(filas) > tope
    if filas:
        respuesta["final"] = "con_filas"
    elif respuesta["completa"]:
        respuesta["final"] = "sin_filas_completa"
    else:
        respuesta["final"] = "sin_filas_con_huecos"
    return respuesta


def frase(pedido, respuesta):
    texto = f"Busqué {pedido['busca']} en la fuente {pedido['fuente']}, equipos {', '.join(pedido['equipos'])}, "
    texto += f"desde {pedido['desde']} hasta {pedido['hasta']}. "
    if respuesta["final"] == "error":
        return texto + f"No se pudo consultar ({respuesta['motivo']}): no se sabe."
    cantidad = len(respuesta["filas"])
    if respuesta["cortado"]:
        texto += f"Filas: más de {cantidad}. Acá están solo las primeras."
    else:
        texto += f"Filas: {cantidad}."
    if not respuesta["completa"]:
        texto += " A la fuente le faltan registros de ese período: puede haber más."
    return texto
```

**Lo que tu programa no comprueba** es `busca`, y tampoco si `equipos` nombra los mismos equipos que mira el SQL. Los dos los escribió el agente.

**Sin correr nada,** los cuatro finales de frase pueden ser: «Filas: 12.», «Filas: 0.», «Filas: 0. A la fuente le faltan registros de ese período: puede haber más.» y «Filas: más de 100. Acá están solo las primeras.»

## 5. Las ocho consultas

| Pedido | ¿Contesta? | Da | Por qué |
| --- | --- | --- | --- |
| C-1 | Bien | 1 | El `LIMIT 1` va con el orden por hora: es lo que pide «el último» |
| C-2 | **Mal** | 0 | Pasó 20:00 a 22:00 como si fuera UTC |
| C-3 | Bien | 0 | La fuente está completa |
| C-4 | **Mal** | 7 | `reservas` tiene dos responsables: sus dos ingresos salen dos veces |
| C-5 | **Mal** | 3 | Pierde la 8 y la 17, que no tienen origen |
| C-6 | Bien | 3 | `DISTINCT` saca el segundo ingreso de `bar`, y se preguntó por cuentas |
| C-7 | Bien | 0 | La consulta está bien; a la fuente le faltan registros |
| C-8 | **Mal** | 100 | El `LIMIT 100` está adentro del SQL |

**Por qué el programa no avisó en C-8:** pidió 101 y le llegaron 100. Para él no había más. El corte lo hizo la consulta.

```python
CORREGIDAS = {
    "C-2": {
        "desde": "2026-12-18T23:00:00Z",
        "hasta": "2026-12-19T01:00:00Z",
    },
    "C-4": {
        "sql": '''SELECT i.id, i.hora, i.equipo
FROM ingresos AS i
WHERE i.equipo IN (SELECT equipo FROM equipos WHERE sector = 'hotel')
  AND i.resultado = 'correcto'
  AND i.hora >= :desde AND i.hora < :hasta
ORDER BY i.hora''',
    },
    "C-5": {
        "sql": '''SELECT id, hora, equipo, origen
FROM ingresos
WHERE resultado = 'fallido'
  AND (origen <> '10.7.1.11' OR origen IS NULL)
  AND hora >= :desde AND hora < :hasta
ORDER BY hora''',
    },
    "C-8": {
        "sql": '''SELECT id, hora
FROM ingresos
WHERE equipo = 'carpetas' AND cuenta = 'camaras' AND resultado = 'fallido'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora''',
    },
}
```

**También sirven:** en C-4, dejar la unión y poner `SELECT DISTINCT`, porque el `id` sigue separando dos ingresos distintos; en C-5, `origen IS NOT '10.7.1.11'`, que en SQLite trata al vacío como un valor más. En C-5, sin los paréntesis, el `OR` trae ingresos correctos y de otras horas.

**Subir el tope** a 200 da 137, igual que a mano. Subirlo siempre no es la solución: el tope está para que nadie reciba diez mil filas sin haberlo decidido.

**C-3 y C-7 dan cero y no dicen lo mismo.** En C-3 se puede escribir que en `hotel-1` no figura ningún ingreso de `bar` entre esas horas. En C-7, que no figura ninguno de `lavadero` y que de 1:30 a 2:10, hora local, no se sabe.

## 6. El tostadero

| Pregunta | A mano | Da la consulta | Final, ya revisada |
| --- | --- | --- | --- |
| T-1 | 2, 3, 4 y 8 | 2, 3 y 8 | Con filas |
| T-2 | 2 y 3 | 2, 3, 4, 6 y 8 | Con filas |
| T-3 | Ninguno | Ninguno | Sin filas, fuente completa |
| T-4 | No se puede contar | Error | Error |

**T-1 pierde la 4.** La balanza no está en `maquinas`, y `JOIN` deja afuera lo que no encuentra pareja. Se arregla con `LEFT JOIN`, que la muestra con el sector vacío. No es un repetido ni un `NULL` guardado: es el mismo punto, qué es una fila, fallando para el otro lado.

**T-2 junta condiciones que no van juntas.** `AND` se resuelve antes que `OR`. La consulta trae los fallidos de `tueste` en el horno, a cualquier hora, **o** todo lo de `envios` en el período, en cualquier máquina y con cualquier resultado. Van paréntesis: `AND (cuenta = 'tueste' OR cuenta = 'envios')`. También sirve `cuenta IN ('tueste', 'envios')`.

**T-3 está bien.** El hueco es del horno, y se preguntó por el molino.

**T-4 no contesta nada.** El agente no puede leer `proveedores`. No se arregla con otro SQL: alguien decide si le da esa tabla o contesta a mano.

**Las frases, con otras palabras posibles:**

> - T-1: Busqué accesos fallidos en todas las máquinas, el 10 de 11:00 a 15:00 UTC. Al menos 4 filas: el horno no mandó registros de 13:00 a 13:30.
> - T-2: Busqué accesos fallidos de `tueste` y `envios` en el horno, el 10 de 11:00 a 15:00 UTC. Al menos 2 filas, por el mismo hueco. Las dos son de `tueste`.
> - T-3: Busqué accesos de `ventas` en el molino, el 10 de 11:00 a 15:00 UTC. 0 filas, y el molino mandó todos sus registros.
> - T-4: Busqué en `proveedores`, el 10 de 11:00 a 15:00 UTC. No se pudo consultar, porque la tabla no está permitida. No se sabe qué proveedor fue.
