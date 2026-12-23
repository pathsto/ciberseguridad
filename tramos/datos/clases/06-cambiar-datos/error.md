# Las notas de la utilería

Caso ficticio. Quien cargaba la utilería de la compañía dejó estas notas para la próxima persona. La tabla es `utileria`, la de las lecturas, con sus seis filas como al principio. Está en `trabajo/ejemplo.db`. Cada nota parte de esa base sin cambios.

**Tres de las nueve notas están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una o dos instrucciones sobre una copia de `ejemplo.db`. Decí qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué las sostiene.

> **Notas**
>
> 1. `UPDATE utileria SET caja = 2 WHERE obra = 'Luna' RETURNING *;` devuelve dos filas, y al comparar con la copia hay una sola distinta. No falló nada.
> 2. Después de ese cambio, si alguien pregunta en qué caja estaba antes el balde de Luna, la respuesta está en lo que devolvió `RETURNING`.
> 3. Si se saca el aro con `DELETE` y `RETURNING *`, en la salida están todos los datos que hacen falta para volver a cargarlo.
> 4. `UPDATE utileria SET caja = 1 WHERE objeto = 'valija' RETURNING *;` no muestra nada y tampoco da un error. Hay que leerlo como «cero filas».
> 5. Se corrió `UPDATE utileria SET caja = 5 WHERE caja = 3;` y después `SELECT * FROM utileria WHERE caja = 3;` no mostró ninguna fila. El cambio no se hizo.
> 6. `UPDATE utileria SET cantidad = cantidad + 1 WHERE id = 5 RETURNING *;` suma uno a la cantidad de aros. Si se corre dos veces, cada vez devuelve una sola fila y al final hay dos aros de más.
> 7. Para vaciar la caja 3 sin tocar otras filas, primero se corre `SELECT * FROM utileria WHERE caja = 3;`. Muestra dos filas, y esas son las que va a borrar un `DELETE` con el mismo `WHERE`.
> 8. Un objeto que entró después de hacer la copia aparece en `main` menos `original`, y no en `original` menos `main`.
> 9. Si se carga una soga sin cantidad y después se corre `DELETE FROM utileria WHERE cantidad <> 1;`, la soga también se va: su cantidad no es 1.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
