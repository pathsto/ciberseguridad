# Solución: el informe de los índices

Las equivocadas son la **2**, la **5** y la **7**. Las pruebas se corrieron en `labs/11-indices`, con SQLite 3.53.4.

## Las tres equivocadas

**2. Nombra un índice, pero es un SCAN.** Recorre el índice **entero**: septiembre está repartido entre los 20 000 pases. Lo usa en lugar de la tabla porque trae la única columna que hace falta y es más chico. **Prueba mínima:** contar los pasos de `SELECT count(*) FROM pasadas WHERE momento >= '2026-09-01 00:00:00'`. Dio 970 034: más de tres por cada una de las 300 000 filas. Si fuera al lugar, la cuenta dependería solo de las filas de septiembre. **Qué hacía falta:** leer la primera palabra del plan, no el nombre que viene después.

**5. Sale por hora, y nada lo garantiza.** Es una consecuencia del camino que eligió hoy SQLite. La documentación dice que sin `ORDER BY` el orden no está definido. **Prueba mínima:** con el índice puesto, poner `PRAGMA reverse_unordered_selects = ON;` delante de la consulta A, en la misma orden. Es un [ajuste de SQLite](https://www.sqlite.org/pragma.html#pragma_reverse_unordered_selects) para descubrir programas que confían en un orden que no pidieron. El plan sigue usando el índice, y el listado sale al revés: empieza el 20 de septiembre. También sirve borrar el índice en una copia: muestra que el orden dependía del camino. Si el informe necesita ese orden, lo tiene que pedir. **Qué hacía falta:** separar «salió así» de «está prometido». Con `ORDER BY momento`, además, el plan sigue igual, porque las filas ya vienen en ese orden: dejarlo no le agrega a SQLite el trabajo de ordenar.

**7. SEARCH no quiere decir «una parte chica».** `paso` está en 291 146 de las 300 000 filas: 97 de cada 100. **Prueba mínima:** contar los pasos con el índice y sin él; `resultado.sql` trae las cuatro consultas. Dio 2 038 036 con el índice y 2 064 625 sin él: casi lo mismo. En esa corrida, además, tardó más. **Qué hacía falta:** la cuenta de filas, que está al comienzo del informe.

## Las correctas que se les parecen

- **8** es correcta y se parece a la 7: el mismo índice y la misma palabra, SEARCH. Lo que cambia es cuántas filas quedan en la parte que se lee. Con `rechazado` dio 61 991 pasos contra 935 429.
- **1** es correcta y se parece a la 2: ninguna de las dos puede ir al lugar, por la misma razón. La 1 lo dice; la 2 se deja llevar por el nombre del índice.
- **6** es correcta y se parece a la 5: las dos hablan de lo que sale. La 6 compara filas sin depender del orden, y habla solo de las cinco consultas que probó.
- **3** es correcta: es la regla de la izquierda, y lo dice el §1.6 de «Query Planning».
- **4** es correcta: el plan dice `SEARCH … USING INTEGER PRIMARY KEY` antes y después, y los pasos son los mismos.
- **9** es correcta: insertar tarda más con el índice, y una consulta no lo modifica. El espacio, en cambio, está ocupado siempre.

La **7** es la que más conviene recordar: el plan dice por dónde va, y los datos dicen cuánto camino es.
