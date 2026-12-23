# Las notas de la base de pianos

Caso ficticio. Irma le pidió a un asistente que escribiera notas para la persona que va a cuidar su base. Las tablas son las de las lecturas y están completas en `ejemplo.sql`, en la carpeta del laboratorio:

```sql
CREATE TABLE piano (
  codigo   TEXT PRIMARY KEY,
  lugar    TEXT NOT NULL,
  serie    TEXT UNIQUE
) STRICT;

CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL REFERENCES piano (codigo),
  dia      TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240),
  UNIQUE (piano, dia)
) STRICT;
```

**Tres de las nueve afirmaciones están equivocadas.**

Para cada una, decidí si es correcta. Si la marcás como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una o dos órdenes y qué esperás que conteste la base. Si es correcta, escribí qué la sostiene.

Primero hacelo en papel. Después podés probar en una base de ensayo. Para empezar de nuevo, cambiá el nombre del archivo:

```sh
sqlite3 trabajo/pianos.db ".read ejemplo.sql"
sqlite3 trabajo/pianos.db
```

> **Notas para cuidar la base**
>
> 1. Una visita cargada sin número entra igual, y la base le pone uno. No es una falla: la columna es `INTEGER PRIMARY KEY`.
> 2. Una visita con `minutos` en `NULL` también entra, porque el `CHECK` no la frena. Sirve para anotar las que todavía no se hicieron.
> 3. Si al cargar un piano sale `UNIQUE constraint failed: piano.codigo`, está repetido el número de serie, que es la columna `UNIQUE` de esa tabla.
> 4. Con las claves foráneas activadas, borrar el piano `P-01` da error mientras tenga visitas.
> 5. A un piano cargado sin código la base también le pone uno, porque esa columna es la clave primaria.
> 6. Cargar los minutos entre comillas, `'90'`, no molesta aunque la tabla sea `STRICT`: queda guardado el número 90.
> 7. Las reglas valen también para los cambios. Pasar a 300 minutos una visita que ya estaba da error, igual que cargarla así.
> 8. El lunes activé las claves foráneas en mi consola y `foreign_key_check` no mostró nada. Con eso alcanza: desde entonces, el programa de la noche, que no activa nada al conectarse, tampoco puede cargar visitas a pianos que no existen.
> 9. La regla «no más de tres visitas por día» no se puede escribir en un `CHECK` de esta tabla. Habría que contar las otras filas, y un `CHECK` no puede tener adentro una consulta. Hay que cuidarla en otro lado, por ejemplo en el programa que carga las visitas.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
