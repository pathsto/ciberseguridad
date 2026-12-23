# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh`. El texto de un error puede cambiar con la versión de SQLite; los números, no. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Lo que dicen dos manuales

- **Sin `BEGIN`:** las dos tratan cada instrucción como una transacción propia. PostgreSQL: «each individual statement has an implicit BEGIN and (if successful) COMMIT wrapped around it». SQLite: «Automatically started transactions are committed when the last SQL statement finishes».
- **Qué más la termina en SQLite:** que se cierre la base, o un error si se había pedido que los errores deshagan todo: «a transaction will also ROLLBACK if the database is closed or if an error occurs and the ROLLBACK conflict resolution algorithm is specified». Ojo con la segunda mitad: vale solo si se pidió, y nuestro laboratorio no lo pide.
- **Las bibliotecas:** «Some client libraries issue BEGIN and COMMIT commands automatically». Si Python abre una transacción sin avisar, el corte no deja nada a medias y parece que `BEGIN` no hiciera falta.
- **Los cuatro `UPDATE`:** cada uno toca un saldo. Si falta solo el que le suma a la cuenta de Bob, los totales de las sucursales están bien y la suma de las cuentas da 100 de menos. Si falta el de una sucursal, su total no coincide con la suma de sus cuentas.

**Lo que esto no demuestra:** que tu versión haga lo que dice el manual. Eso lo muestran las partes que siguen.

## 2. El corte, sin y con transacción

| | Galpón | Plaza | Suma |
| --- | --- | --- | --- |
| Sin `BEGIN`, sin corte | 16 | 14 | 30 |
| Sin `BEGIN`, con corte | 16 | 10 | **26** |
| Con `BEGIN`, con corte | 20 | 10 | 30 |
| Con `BEGIN`, sin corte | 16 | 14 | 30 |

Faltan 4 y ningún mensaje lo avisa: «Corte entre los dos cambios» lo escribe este programa a propósito. Un corte de verdad no escribe nada.

Después del corte con `BEGIN` aparece `gubias.db-journal`. Es lo que SQLite preparó para poder volver atrás. No hay que borrarlo: con el traslado siguiente se va solo.

**Lo que esto no demuestra:** qué pasa si se corta en otro punto. Se probó uno. La parte 4 los prueba todos.

## 3. Una restricción en el medio

1. El `SELECT` muestra 14 y 10. El error deshizo solo la instrucción que falló, y la resta sigue hecha.
2. `ver` muestra 20 y 10, porque es otra conexión. Guardado está lo que ve `ver`. El 14 todavía no.
3. `cannot start a transaction within a transaction`: la transacción sigue abierta.
4. Con `COMMIT` queda 14 y 10. La suma da 24: faltan las 6.
5. Con `ROLLBACK` queda 20 y 10. El `COMMIT` que sigue da `cannot commit - no transaction is active`: ya no hay nada que cerrar.
6. Con `.quit` también queda 20 y 10: al cerrarse la base, SQLite deshace lo que no se guardó.

**Lo que esto no demuestra:** que otra base haga lo mismo. En PostgreSQL, después del error no habrías podido seguir sin volver atrás.

## 4. Que el programa decida

Con `BEGIN` y `COMMIT`, y sin decidir:

| Pedido | Galpón | Plaza | Suma | Última línea |
| --- | --- | --- | --- | --- |
| `galpon plaza 6` | 14 | 10 | 24 | Traslado terminado. |
| `galpon plasa 4` | 16 | 10 | 26 | Traslado terminado. |
| `plaza galpon 12` | 32 | 10 | **42** | Traslado terminado. |

En el tercero falla el primer cambio, porque la plaza no tiene 12, y el segundo se hace igual. Aparecen 12 gubias que no existen. El segundo pedido no tiene ningún error de la base: cambió cero filas.

**La regla:** `COMMIT` solo si los dos cambios dieron `True`. Si no, `ROLLBACK`.

La parte principal, corregida:

```python
con.execute("BEGIN")
salieron = cambiar(desde, -cuantas)
if cortar:
    print("Corte entre los dos cambios.", flush=True)
    os._exit(9)
llegaron = cambiar(hacia, cuantas)
if salieron and llegaron:
    con.execute("COMMIT")
    print("Traslado terminado.")
else:
    con.execute("ROLLBACK")
    print("Traslado cancelado: no se guardó ningún cambio.")
    sys.exit(1)
```

`sys.exit(1)` es un agregado útil: el código de salida le dice a otro programa que esto no salió. Hay otras maneras correctas, como no intentar el segundo cambio si falló el primero. Si `check.sh` dice «Todo o nada en todas las pruebas», la tuya sirve. Si no escribiste `ROLLBACK`, `check.sh` también pasa, porque al cerrarse la base se deshace todo. Agregalo igual: deja claro qué quiso hacer el programa.

Dos errores comunes: poner `COMMIT` después del `if`, donde se corre siempre, y mirar solo el segundo cambio, que deja pasar el pedido de 12.

Si aparece un error que `cambiar` no atiende, el programa se detiene antes del `COMMIT`, y al cerrarse la base se deshace todo.

**Lo que esto no demuestra:** que el programa ande bien si dos personas lo corren a la vez, ni que rechace un pedido sin sentido, como mover una cantidad negativa.

## 5. El informe de Ramiro

1. **Equivocado.** La suma no se movió porque los dos `UPDATE` salieron bien. Lo que falta es el tercer paso: en `traslados` no hay ninguna fila de 3 gubias. La suma no mira esa tabla.
2. **Equivocado.** La consola siguió después del error y el `COMMIT` guardó lo que había: dos pasos de tres.
3. **Correcto.** El 7 que figura es el de antes, de 5 gubias, y el error nombra la columna.
4. **Equivocado.** El archivo no anota solamente: también mueve. Volvería a restar 3 del galpón (14), y la plaza rechazaría otras 3, porque 13 + 3 = 16 y hay 15 ganchos. La consola seguiría, anotaría el 8 y guardaría: galpón 14, plaza 13, suma 27, con el traslado 8 anotado como si estuviera bien.
5. **Correcto.** Con `-bail` se detiene en la línea 4, no llega al `COMMIT` y, al cerrarse, deshace: 20 y 10, con los traslados 6 y 7.

**Cómo se arregla:** agregar solo lo que falta, con `INSERT INTO traslados VALUES (8, 'galpon', 'plaza', 3);`, si las 3 gubias se movieron de verdad. Es una sola instrucción, así que no necesita `BEGIN`. Si no se movieron, hay que devolver las cantidades a 20 y 10, los dos cambios en una transacción. Se comprueba mirando las dos tablas: 17 y 13, y una fila 8 con 3 gubias.

**Un control que habría avisado:** contar los traslados antes y después, o comparar cuánto cambió cada sede con lo que dicen los traslados anotados. También alcanzaba con leer la primera línea de la salida, o el código de salida de `sqlite3`, que es 1; la consola de Python sale con 0.

**Lo que no se puede saber:** si las gubias están en la plaza, y si entre las 20 y 10 del comienzo y las tablas de ahora alguien más cambió algo.

El error más común es dar por bueno el 1. La suma funcionó en toda la práctica, y este es el caso que no ve.
