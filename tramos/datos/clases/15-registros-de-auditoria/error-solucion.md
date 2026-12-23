# Solución: las notas del registro

Las equivocadas son la **3**, la **4** y la **6**. Las pruebas se corrieron con los archivos del laboratorio.

## Las tres equivocadas

**3. Da `duena`.** La función tiene `SECURITY DEFINER` y es de `duena`: adentro valen sus permisos, y `current_user` dice eso. **Evidencia:** en `guardado/variantes.txt`, con la función cambiada a `current_user`, el `UPDATE` de `app` queda a nombre de `duena`. **Prueba mínima:** entrar con `bash base.sh entrar postgres` y correr esto. `SET SESSION AUTHORIZATION` cambia también `session_user`, como si se hubiera conectado ese rol. Se espera `duena` adentro y `app` afuera.

```sql
BEGIN;
SET SESSION AUTHORIZATION duena;
CREATE FUNCTION quien() RETURNS text LANGUAGE sql SECURITY DEFINER
AS 'SELECT current_user::text';
SET SESSION AUTHORIZATION app;
SELECT quien() AS adentro, current_user AS afuera;
ROLLBACK;
```

**Qué hacía falta:** preguntarse de quién son los permisos adentro de la función. Afuera, con `app` conectado, `current_user` sí da `app`: por eso la frase suena bien.

**4. El número 3 se gastó en un cambio deshecho.** **Evidencia:** en `pasos/1-app.sql`, el tercer cambio es el del árbol 4, entre `BEGIN` y `ROLLBACK`. Se deshizo con su anotación, y el número no se reutiliza. Nadie borró nada. **Prueba mínima:** como `app`, un `UPDATE` seguido de `ROLLBACK` y después otro que quede. Como `duena`, mirar los dos últimos números: hay un salto nuevo, sin que nadie haya borrado. **Qué hacía falta:** buscar otra causa posible antes de elegir la más grave. En otro registro, un salto podría ser un borrado; el número solo no lo dice.

**6. No queda ninguna.** El trigger salta con `INSERT`, `UPDATE` y `DELETE`, por cada fila. `TRUNCATE` es otra operación. **Evidencia:** en `pasos/5-duena.sql`, prueba c, la cantidad de anotaciones es la misma antes y después de vaciar la tabla. **Prueba mínima:** esa misma, como `duena` y entre `BEGIN` y `ROLLBACK`. **Qué hacía falta:** leer con qué operaciones salta el trigger. Con `DELETE FROM arboles`, en cambio, sí habría una por árbol.

## Las correctas que se les parecen

- **1** es correcta: el ejemplo usa `NEW.*` en un `UPDATE`. El valor anterior habría que buscarlo en la anotación previa, si existe.
- **2** es correcta y habla de la misma función que la 3. La anotación la escribe la función con los permisos de `duena`.
- **5** es correcta y se parece a la 6. Es el intento 7: `permission denied for table arboles`. `TRUNCATE` es un permiso aparte y nadie se lo dio. Que `duena` pueda hacerlo sin dejar rastro es justamente por qué no conviene darlo.
- **7** es correcta: la base contestó `UPDATE 0`. Un trigger por fila no salta si no hay filas.
- **8** es correcta, aunque parezca lo contrario de la 7. Ahí sí hay una fila, y la base la escribe de nuevo con el mismo valor. El trigger no compara. Queda una anotación de 2 a 2, con `telefono_cambio` en falso.
- **9** es correcta. Con el trigger apagado se puede cambiar un valor y devolverlo, y todo encaja. Que algo no encaje prueba un problema; que encaje no prueba que no lo haya.
