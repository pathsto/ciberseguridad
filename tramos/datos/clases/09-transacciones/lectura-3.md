# Alguien tiene que decidir cómo termina

## El programa que avisa y sigue

`BEGIN` y `COMMIT` ya están en el programa del taller. Esta es su parte principal. `cambiar` le suma una cantidad a una sede y devuelve `True` si salió bien. Si la base lo rechaza, muestra un aviso y devuelve `False`:

```python
con.execute("BEGIN")
cambiar("galpon", -6)
cambiar("plaza", 6)
con.execute("COMMIT")
print("Traslado terminado.")
```

La salida:

```text
La base rechazó el cambio en plaza: CHECK constraint failed: entran_en_el_tablero
Traslado terminado.
```

Faltan 6 gubias. El programa se enteró del error, lo mostró y siguió hasta el `COMMIT`. La transacción hizo lo que le pidieron. Lo que falta es una decisión: mirar cómo salió **cada** paso antes de elegir entre `COMMIT` y `ROLLBACK`.

La consola tiene el mismo problema. Si le das un archivo con una instrucción por línea, después de un error sigue con la siguiente, y si la última es `COMMIT`, guarda la mitad. Con la opción `-bail` se detiene en el primer error, no llega al `COMMIT` y, al cerrarse, deshace.

## El error que no aparece

Ahora alguien escribe mal la sede de destino:

```sql
UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plasa';
```

No hay ningún mensaje. Para la base, el pedido se cumplió: cambió todas las filas donde la sede es `plasa`, que son cero. Si el programa solo atiende errores, llega al `COMMIT` y se pierden 4 gubias.

Por eso conviene mirar también **cuántas filas cambió** cada instrucción. En Python lo dice `rowcount`. En un traslado, cada `UPDATE` tiene que cambiar una. Si no fue una, `ROLLBACK`.

## Qué control te avisa

La suma de las sedes sirve para detectar medio traslado: tiene que dar 30 antes y después. Pero mirá qué contesta: «no se perdió ni apareció ninguna gubia». No contesta «el traslado se hizo». Si se deshizo entero, la suma también da 30. Y si el traslado lleva un tercer paso, como anotarlo en una lista, la suma no se entera de que falta.

Antes de elegir un control, preguntate qué falla dejaría igual.

## Qué queda afuera

La transacción cubre los cambios en **esa** base. Si en el medio el programa mandó un correo, `ROLLBACK` no lo trae de vuelta. Tampoco mueve gubias de verdad: la base puede decir 14 y en el tablero puede haber 13.

Tampoco sabe qué cosas van juntas. Eso lo decide quien escribe el programa, y se puede errar para los dos lados: si agrupa de menos, queda algo a medias; si agrupa de más, un error en un traslado deshace otros que estaban bien.

## Para decidir sin ayuda

Caso ficticio. Un programa le cambia el turno a una persona: borra su turno del martes, le anota uno el jueves y le manda un mensaje con la nueva fecha. El jueves puede estar completo, y entonces la base rechaza la fila.

Antes del chequeo, escribí en qué orden harías las cosas, dónde abrirías y cerrarías la transacción, qué mirarías antes de cerrarla y qué queda en la base si se corta en cada lugar. La lectura no lo resuelve.

## Para llevarte

- Sin `BEGIN`, cada instrucción se guarda sola. Con `BEGIN`, nada queda guardado hasta el `COMMIT`.
- En SQLite, una restricción que falla deshace solo su instrucción. La transacción sigue abierta, y `COMMIT` guardaría la mitad.
- Quien decide es el programa: `COMMIT` si todos los pasos salieron bien, `ROLLBACK` si alguno no.
- Cambiar cero filas no es un error para la base. Puede serlo para vos.

> **Fuente:** que la consola sigue después de un error salvo que se active `.bail`, del §2 de [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), del proyecto SQLite, de dominio público. `rowcount`, de la documentación del [módulo sqlite3 de Python](https://docs.python.org/es/3/library/sqlite3.html), que solo se enlaza. El programa, el caso y las salidas son propios, del laboratorio de esta clase.
