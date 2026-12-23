# Quién escribe el registro

## Que anote la base

La página de la guardería podría anotar cada cambio que hace. Pero el agente tendría que hacerlo también, y cualquier programa nuevo. Con que uno se olvide, falta una anotación.

PostgreSQL puede anotar solo, con dos piezas:

- una **función**, que dice qué escribir en `cambios`;
- un **trigger**, que dice cuándo llamarla.

Este es el trigger de la guardería:

```sql
CREATE TRIGGER anotar_cambio
AFTER INSERT OR UPDATE OR DELETE ON arboles
FOR EACH ROW EXECUTE FUNCTION anotar_cambio();
```

Se lee casi como una frase: después de agregar, cambiar o borrar en `arboles`, por cada fila, ejecutar la función. Y esta es la parte de la función que se ocupa de un `UPDATE`, recortada:

```sql
INSERT INTO public.cambios (rol, operacion, arbol, riego_antes, riego_despues)
VALUES (session_user, TG_OP, OLD.id, OLD.riego, NEW.riego);
```

`OLD` es la fila como estaba y `NEW`, como quedó. `TG_OP` es el nombre de la operación. `public` es el **esquema**, algo así como la carpeta donde está la tabla. A `session_user` volvemos enseguida.

## Con qué permisos escribe

En PostgreSQL, un rol puede hacer solo lo que le dieron con `GRANT`, además de lo que puede con lo suyo. `app` puede cambiar `arboles`, y no tiene ningún permiso sobre `cambios`. Si la función no dice nada más, corre con los permisos de quien hizo el cambio. Probemos como `app` (el mensaje está recortado):

```text
UPDATE arboles SET riego = 2 WHERE id = 3;
ERROR:  permission denied for table cambios
```

No falló solo la anotación. El cambio en `arboles` tampoco quedó: la orden y su trigger se hacen juntos o no se hacen. La guardería dejó de funcionar.

**Arreglo 1: darle a `app` permiso para agregar en `cambios`.** El `UPDATE` anda. Pero ahora `app` también puede hacer esto, sin tocar ningún árbol:

```sql
INSERT INTO cambios (rol, operacion, arbol, riego_antes, riego_despues, telefono_cambio)
VALUES ('agente', 'UPDATE', 3, 2, 12, false);
```

```text
 id |  rol   | operacion | arbol | riego_antes | riego_despues 
----+--------+-----------+-------+-------------+---------------
  1 | app    | UPDATE    |     3 |           3 |             2
  2 | agente | UPDATE    |     3 |           2 |            12
(2 rows)
```

La 1 es verdadera: es el `UPDATE` de recién. La 2 es inventada, y el árbol 3 sigue en 2. El registro culpa al agente de algo que no hizo, y nada en esa fila la distingue de una verdadera.

**Arreglo 2: que la función corra con los permisos de su dueña.** Es lo que hace `SECURITY DEFINER`. `app` sigue sin permisos sobre `cambios`: la única forma que tiene de que aparezca una fila es hacer un cambio en `arboles`, y entonces la escribe la función.

**Un registro sirve de prueba en la medida en que quien cambia los datos no pueda cambiar el registro.** Por eso la clase usa el segundo.

## Quién está del otro lado

Con `SECURITY DEFINER` aparece una trampa. PostgreSQL tiene dos nombres para «quién»:

- `current_user` es el rol cuyos permisos valen en este momento;
- `session_user` es, normalmente, el rol con el que se abrió la conexión.

Adentro de la función valen los permisos de `duena`. Si se guarda `current_user`, un cambio hecho por `app` queda así:

```text
 id |  rol  | operacion | arbol | riego_antes | riego_despues 
----+-------+-----------+-------+-------------+---------------
  1 | duena | UPDATE    |     3 |           3 |             2
(1 row)
```

Todos los cambios figuran a nombre de `duena`. No hay ningún error a la vista, y la columna que tenía que decir quién fue no sirve. El ejemplo de la documentación usa `current_user` y está bien, porque no usa `SECURITY DEFINER`. Al juntar las dos cosas hay que guardar `session_user`.

## Dos cerrojos más

Una función que corre con permisos ajenos es delicada. En `registro.sql`, el archivo de la práctica, hay dos líneas para eso:

- `SET search_path = pg_catalog, pg_temp` fija dónde busca los nombres la función, y `public.cambios` dice de qué esquema es la tabla. Sin esos dos cuidados, alguien podría crear una tabla temporal que se llame `cambios` y desviar lo que se anota.
- `REVOKE ALL ON FUNCTION anotar_cambio() FROM PUBLIC` le saca a los demás el permiso de usarla, que PostgreSQL da a todos al crearla. Si no, `app` podría colgarla de una tabla propia y fabricar anotaciones.

> **Fuentes:** adaptado del ejemplo 41.4 de [Trigger Functions](https://www.postgresql.org/docs/17/plpgsql-trigger.html) y de «Writing SECURITY DEFINER Functions Safely» en [CREATE FUNCTION](https://www.postgresql.org/docs/17/sql-createfunction.html). Los dos nombres de «quién», de la nota del §9.27 en [System Information Functions](https://www.postgresql.org/docs/17/functions-info.html); que solo se puede lo que se da, de [Privileges](https://www.postgresql.org/docs/17/ddl-priv.html). Todo es documentación de PostgreSQL 17, en inglés, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: otro caso, el valor anterior y `session_user`. Las salidas son de PostgreSQL 16, con los archivos del laboratorio.
