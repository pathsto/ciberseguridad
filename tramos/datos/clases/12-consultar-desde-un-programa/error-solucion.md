# Solución: las notas del programa de préstamos

Las equivocadas son la **4**, la **6** y la **8**.

## Las tres equivocadas

**4. Adentro del `with`, el `try` hace que se guarde la mitad.** Los dos programas escriben «rechazado» y siguen, y por eso parecen iguales. La diferencia está en la base: `with con` deshace solo si la excepción **sale** del bloque. **Evidencia:** `estado.py` después de `a_medias.py`, con dos préstamos del único trípode. **Prueba mínima:** sobre una base nueva, correr `a_medias.py` y después `estado.py`; se espera un préstamo de más y la misma cantidad de unidades. **Qué hacía falta para darse cuenta:** mirar qué quedó guardado, no qué se mostró.

**6. Un `?` lleva un valor, no el nombre de una columna.** La consulta corre y ordena por un texto fijo, igual para todas las filas. **Evidencia:** la segunda línea de `columna.py`: los apellidos no salen ordenados. **Prueba mínima:** pedir el orden por apellido con `ORDER BY ?` y con la columna escrita en la consulta, y comparar. Con otros datos podrían coincidir por casualidad; `SELECT ?` lo muestra siempre, porque repite el texto `apellido` en cada fila. **Qué hacía falta:** no tomar «no dio error» por «hizo lo que quería».

**8. El intento falló por otra cosa.** `FOREIGN KEY constraint failed` dice que el socio 99 no existe. Más aún: muestra que la base llegó a revisar el préstamo. En una conexión de solo lectura, el error es `attempt to write a readonly database`. Con ese mensaje, lo probable es que se haya usado la conexión de `abrir`. **Evidencia:** el mensaje de `lectura.py`. **Prueba mínima:** el mismo `INSERT` con un socio y un equipo que existen, en una conexión común, donde tiene que funcionar, y en la del agente, donde tiene que dar el error de solo lectura. **Qué hacía falta:** leer el motivo del rechazo, no solo que hubo uno.

## Las correctas que se les parecen

- **1** y **2** son correctas las dos: cero filas es un resultado, y un texto vacío es un valor que se compara como cualquier otro.
- **3** habla del mismo bloque que la 4 y tiene lo que a la otra le falta: la excepción sale.
- **5** es correcta. La regla está escrita en la tabla, pero SQLite la controla en las conexiones que la activan. Dice «podría», porque depende de cómo abra ese otro programa.
- **7** es correcta. La coma es la que hace la tupla.
- **9** es correcta y separa dos límites: el modo impide cambios, y la consulta fija decide qué se ve.
