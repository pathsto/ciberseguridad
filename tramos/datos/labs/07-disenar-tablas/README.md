# Diseñar tablas · práctica local

Para la clase 7 de Datos y bases de datos. Corre en tu computadora, sin red y con tu usuario común. Hacen falta la consola `sqlite3` y Python 3.9 o más nuevo. Los datos son ficticios.

| Archivo | Qué es |
| --- | --- |
| `club.sql` y `ventas.sql` | Las dos planillas, cada una en una tabla llamada `planilla` |
| `preparar.sh` | Crea `trabajo/` con `partir-club.sql` y `partir-ventas.sql`, para completar |
| `comparar-club.sql` y `comparar-ventas.sql` | Comparan la planilla con tu vista `unida`: las cuentas, lo que falta y lo que sobra |
| `check.sh` y `revisar.py` | Revisan tu archivo |

```sh
bash preparar.sh
sqlite3 -bail trabajo/club.db ".read club.sql"
sqlite3 -bail trabajo/club.db ".read trabajo/partir-club.sql"
sqlite3 -bail trabajo/club.db ".read comparar-club.sql"
bash check.sh          # revisa partir-club.sql; sale con 0 si está bien
bash check.sh ventas   # lo mismo con partir-ventas.sql
```

Sin Bash: `python3 revisar.py preparar`, `python3 revisar.py comprobar club` y `python3 revisar.py comprobar ventas`.

Para empezar de nuevo una base, borrá su archivo `.db` de `trabajo/`. `check.sh` no la usa: corre tu archivo en una base en memoria.

## Qué revisa `check.sh`

1. Que al unir tus tablas salgan las mismas filas de la planilla.
2. Que pase lo mismo con otras 30 planillas, inventadas en cada corrida, que cumplen las mismas reglas. Ahí se nota una columna puesta en un lugar que hoy da bien por casualidad.
3. Que cada tabla tenga su clave, que ningún dato dependa de otra cosa que la clave y que no haya filas que la planilla no decía.

Lee los nombres de las columnas de la planilla. Si agregás columnas propias, como un código para cada sitio, no puede revisar el diseño: eso no quiere decir que esté mal. Sirve para practicar, no para demostrar quién lo escribió.

## Mantenimiento

`bash probar.sh`, con un usuario común, provoca los tres problemas, resuelve las dos planillas con la consola y prueba que el verificador rechace varios diseños equivocados.
