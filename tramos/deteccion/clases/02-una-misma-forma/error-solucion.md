# Solución: las notas de quien cargó la tabla

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. No falta ningún `repite`.** Es el mismo hecho, pero contado por dos fuentes. `repite` marca líneas iguales de **una misma** fuente. **Evidencia:** las dos líneas tienen `fuente` distinta y ni siquiera dicen lo mismo: una nombra a Rocío Vera y la otra no. **Prueba mínima:** `python3 consulta.py "SELECT id, fuente, en_nombre_de, repite FROM eventos WHERE hora = '2026-11-10T11:20:41Z'"`; se esperan dos filas, con dos fuentes y `repite` en NULL. **Qué hacía falta para darse cuenta:** separar «la misma línea dos veces» de «el mismo hecho visto desde dos lugares». Marcar una como repetida la sacaría de las cuentas, y con ella un testigo.

**5. Las cuentas no miran esas columnas.** Cuentan filas y comparan `original` con el archivo. **Evidencia:** con las dos horas cruzadas, las líneas siguen siendo eventos más rechazados, la segunda carga no agrega nada y cada `id` lleva a su línea. **Prueba mínima:** en una copia de `trabajo/`, cruzar `llegada` y `hora` en la llamada a `evento` de `leer_json`, borrar `eventos.db`, cargar y correr `cuentas.py`; se espera que las tres den bien, con `agente.jsonl:1` en las 11:00:01. **Qué hacía falta:** preguntarse qué mira cada prueba. Para esto sirve una línea pasada a mano.

**8. Las filas viejas quedaron como estaban.** El programa saltea los `id` que ya existen, y una fila mal interpretada tiene su `id`. **Evidencia:** la segunda carga escribe `eventos nuevos 0, rechazados nuevos 0`. **Prueba mínima:** cargar con `"desconocido"` cambiado por `"éxito"`, corregirlo, cargar otra vez sin borrar la base y mirar `ingresos.log:8`; se espera que siga en `éxito`. **Qué hacía falta:** leer qué hace el programa con lo que ya está. Se arregla borrando `eventos.db` y cargando desde los archivos.

## Las correctas que se les parecen

- **1** es correcta: las 23:40 del 9, con zona `-0300`, son las 02:40 del 10 en UTC.
- **2** es correcta. La línea no entró en `eventos`, pero nada de lo que dice se perdió.
- **4** es correcta: la línea 8 dice `vencido` y quedó en `desconocido`; la 9 es el ingreso con `éxito`.
- **6** habla de las cuentas, igual que la 5, y acierta: una línea que no está en ninguna tabla es justo lo que la primera cuenta encuentra.
- **7** es correcta. Que lleguen juntas no dice cuál de las dos historias pasó.
- **9** habla del mismo cambio que la 3. Es correcta porque esa línea no nombra a nadie, y unir las fuentes es otro paso.
