# Solución: las notas de la base de pianos

Las equivocadas son la **3**, la **5** y la **8**. Las salidas son de SQLite 3.51.0, con `ejemplo.sql`.

## Las tres equivocadas

**3. El mensaje nombra otra columna.** Dice `piano.codigo`, no `piano.serie`. Lo repetido es el código. SQLite escribe `UNIQUE` también cuando se repite una clave primaria. **Prueba mínima:** un piano con el código usado y otra serie, y después al revés.

```text
sqlite> INSERT INTO piano (codigo, lugar, serie) VALUES ('P-01', 'Iglesia', NULL);
Runtime error: UNIQUE constraint failed: piano.codigo (19)
sqlite> INSERT INTO piano (codigo, lugar, serie) VALUES ('P-04', 'Iglesia', '40118');
Runtime error: UNIQUE constraint failed: piano.serie (19)
```

**Qué hacía falta:** leer el nombre de la columna antes que la palabra `UNIQUE`. Quien siga la nota va a buscar un número de serie que está bien.

**5. Solo pasa con `INTEGER PRIMARY KEY`.** `codigo` es `TEXT` y la tabla es `STRICT`: la base no inventa un código y tampoco acepta que falte.

```text
sqlite> INSERT INTO piano (codigo, lugar, serie) VALUES (NULL, 'Iglesia', NULL);
Runtime error: NOT NULL constraint failed: piano.codigo (19)
```

**Qué hacía falta:** mirar el tipo de la columna, no solo que sea clave primaria. Si la tabla no fuera `STRICT`, la nota también estaría mal, de otra manera: el piano entraría sin código.

**8. Se activan por conexión.** Lo que Irma activó valió para su consola, hasta que la cerró. Y `foreign_key_check` dice que ese lunes no había visitas a pianos inexistentes, no que no vayan a entrar. **Prueba mínima:** abrir la base de nuevo, sin activar nada.

```text
sqlite> PRAGMA foreign_keys;
0
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-99', '2027-04-07', 60);
sqlite>
```

Entró. Esta consola hace lo mismo que el programa de la noche: se conecta y no activa nada. **Qué hacía falta:** que el programa active las claves cada vez que se conecta, y comprobarlo desde ese programa, en una copia.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 5. La diferencia es el tipo: `INTEGER PRIMARY KEY` completa el número que falta y `TEXT PRIMARY KEY` no.
- **2** es correcta. `NULL BETWEEN 30 AND 240` no da falso, y el `CHECK` solo frena lo falso. Si Irma cargara las visitas después de hacerlas, faltaría un `NOT NULL`.
- **4** es correcta, y a diferencia de la 8 dice la condición: con las claves activadas.
- **6** es correcta. `STRICT` convierte el texto si no se pierde nada; `SELECT typeof(minutos) FROM visita;` muestra `integer`. Con `'un rato'` no hay conversión posible y da error.
- **7** es correcta: las restricciones se revisan al agregar y al cambiar.
- **9** es correcta: con estas columnas hay que contar filas. Si se agregara una columna `orden`, con `NOT NULL`, `CHECK (orden IN (1, 2, 3))` y `UNIQUE (dia, orden)`, la regla entraría. Es otra tabla, no otro `CHECK`.
