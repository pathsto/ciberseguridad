# El mostrador de los telescopios

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase y la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En las partes 5 y 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día.

**Qué necesitás.** Una terminal y Python 3.10 o posterior, en cualquier sistema. SQLite ya viene adentro de Python. Fijate las dos versiones:

```sh
python3 -c "import sys, sqlite3; print(sys.version.split()[0], sqlite3.sqlite_version)"
```

SQLite tiene que ser 3.37 o posterior. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

**Los archivos.** Bajá el repositorio y copiá los programas iniciales a una carpeta nueva, por ejemplo `datos12`:

```sh
git clone https://github.com/pathsto/ciberseguridad
mkdir datos12
cp ciberseguridad/tramos/datos/labs/12-consultar-desde-un-programa/inicial/* datos12/
cd datos12
python3 crear_base.py
```

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. El caso y los datos son ficticios.

| Archivo | Qué hace |
| --- | --- |
| `crear_base.py` | Arma `agrupacion.db` de cero. Correlo cada vez que quieras volver al principio |
| `estado.py` | Muestra los equipos y los préstamos **guardados**, desde otra conexión |
| `pegado.py` | Busca pegando el texto en la consulta. Está mal a propósito |
| `prestamos.py` | El comienzo de tu programa, con partes para completar |
| `casos.py` | Prueba tu programa con ocho casos. Le falta una parte |
| `a_medias.py` | Registra un préstamo con un error a propósito |
| `columna.py` | Prueba un `?` en el lugar de una columna |

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `no such table`: no estás en la carpeta `datos12` o falta correr `crear_base.py`. Si quedó un `agrupacion.db` vacío en otro lado, borralo.
- `NameError: name '____' is not defined` o `no such column: ____`: quedó un hueco sin completar.
- `SyntaxError` o `IndentationError`: mirá la línea que indica y la anterior. El hueco del `with` también da ese error.
- `Incorrect number of bindings supplied`: contá los `?` y los valores. Si hay un solo valor, mirá la coma.
- `database is locked`: otro programa dejó un cambio sin terminar. Cerrá las otras ventanas de Python.

**Si no podés correr Python,** escribí igual el programa y las predicciones, y compará con las salidas que trae la solución. Anotá «leído», no «ejecutado».

## 1. Leer la guía (25 min)

Abrí la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), que tiene algunos párrafos en inglés, y buscá dos secciones: «Cómo usar marcadores de posición para vincular valores en consultas SQL» y «Como usar la conexión con un administrador de contexto». Contestá con tus palabras y copiá la frase corta en la que te apoyás:

1. ¿Qué dos estilos de marcador hay, y qué tipo de dato lleva cada uno?
2. ¿Qué pasa si la cantidad de valores no coincide con la de `?`?
3. ¿En qué dos situaciones se deshace la transacción al salir de `with con`?
4. ¿Qué **no** hace `with con` al entrar y al salir?

Después leé `crear_base.py`. Anotá qué restricciones tiene cada tabla y qué préstamo ya está cargado. Para leerlo: `INSERT` agrega filas y `UPDATE` cambia las que ya están. `PRIMARY KEY` marca la columna que identifica cada fila, sin repetidos. `NOT NULL` no admite que falte el valor. `STRICT` hace que cada columna acepte solo su tipo. En `'D''Angelo'`, las dos comillas seguidas son un apóstrofo dentro del texto.

Si la página no abre, contestá con las lecturas 1 y 2 y anotá que no lo cotejaste con la guía.

## 2. Un apellido que rompe la búsqueda (25 min)

1. **Predicción.** ¿Qué va a mostrar cada uno? Escribí también cómo queda la consulta.

   ```sh
   python3 pegado.py "Luna"
   python3 pegado.py "D'Angelo"
   python3 pegado.py ""
   ```

2. Comprobalo. En el que falla, marcá en la consulta dónde termina el texto según SQLite.
3. Completá los dos huecos de `buscar_socio` en `prestamos.py`.
4. **Predicción.** Con tu función, ¿qué devuelve cada uno de los tres textos? ¿Y un apellido que no está, como `Quiroga`? Comprobalo en la consola de Python, que se abre con `python3` y se cierra con `exit()`:

   ```python
   from prestamos import abrir, buscar_socio
   con = abrir("agrupacion.db")
   buscar_socio(con, "D'Angelo")
   ```

5. Sin cerrar la consola, corré `con.execute("SELECT * FROM socios WHERE apellido = ?", ("Luna"))`. Explicá el número que aparece en el error.

**Para retomar:** guardá `prestamos.py` y las salidas.

## 3. Todo o nada (40 min)

1. Copiá `registrar_prestamo`, de la lectura 2, al final de `prestamos.py` y completá sus cinco huecos.
2. Abrí `casos.py`. Completá los dos huecos de `probar`: qué excepción se atrapa y cómo se llama a tu función. ¿Por qué el `try` está acá y no adentro de `registrar_prestamo`?
3. **Predicción.** Los casos corren en orden sobre una base recién creada. Completá la tabla antes de probar:

   | Caso | Socio | Equipo | Nota | ¿Se registra? Si no, ¿qué regla lo frena? | ¿Qué escritura alcanzó a hacerse antes de la falla? |
   | --- | --- | --- | --- | --- | --- |
   | A | 2 | 2 | texto vacío | … | … |
   | B | 99 | 1 | `de noche` | … | … |
   | C | 1 | 2 | `de noche` | … | … |
   | D | 1 | 1 | `para el eclipse` | … | … |

   Anotá también qué va a mostrar `estado.py` al final: cuántas unidades de cada equipo y cuántos préstamos.
4. Comprobalo:

   ```sh
   python3 crear_base.py
   python3 casos.py
   python3 estado.py
   ```

5. Hacé una cuenta de control. En esta base nadie devuelve nada, así que, para cada equipo, las unidades disponibles más sus préstamos tienen que dar lo mismo antes y después. ¿Da?
6. ¿Cuál de los cuatro casos prueba que se deshizo algo? ¿Por qué el B, solo, no lo probaría?
7. Leé `a_medias.py`: hace las mismas dos escrituras, para un equipo sin unidades. **Predicción:** qué escribe y qué queda guardado. Corré `crear_base.py`, `a_medias.py` y `estado.py`, y repetí la cuenta de control. ¿Qué línea moverías, y adónde?

**Para retomar:** guardá la tabla y las salidas de los pasos 4 y 7.

## 4. Solo consulta, y un nombre que no es un valor (35 min)

1. Agregá a `prestamos.py` la función `abrir_solo_lectura(ruta)`, de la lectura 3, con su `import` arriba de todo.
2. Escribí `equipos_disponibles(ruta, minimo)`, la función para el agente. Recibe la ruta de la base y un número. Devuelve el nombre y las unidades disponibles de los equipos que tienen al menos `minimo`, ordenados por nombre. Usa `abrir_solo_lectura` y cierra la conexión.
3. Escribí `lectura.py`, que tiene que hacer esto sobre una base recién creada:
   - mostrar `equipos_disponibles("agrupacion.db", 1)`;
   - el **control**: con `abrir`, intentar un `INSERT` en `prestamos` para el socio 4 y el equipo 1, escribir que funcionó y deshacerlo con `con.rollback()`;
   - con `abrir_solo_lectura`, intentar el mismo `INSERT` con los mismos valores, atrapar `sqlite3.OperationalError` y mostrar el mensaje;
   - con esa misma conexión, leer el correo del socio 4.
4. **Predicción.** Escribí qué línea va a mostrar cada punto y qué va a decir `estado.py` después. Comprobalo.
5. Si en el control hubieras usado el socio 99, ¿qué parte de la prueba perdería valor?
6. ¿Qué demuestra el último punto sobre darle esa conexión al agente, en lugar de la función?
7. **Predicción.** Leé `columna.py` y escribí qué va a mostrar cada línea. Correlo. Explicá con tus palabras por qué el nombre de una columna no se puede pasar como parámetro, y por qué el programa no da un error.

**Para retomar:** guardá `prestamos.py`, `lectura.py` y las salidas.

## 5. Sin ayuda: que elijan el orden (20 min)

Agregá a `prestamos.py` la función `socios_ordenados(con, columna)`:

- devuelve `id`, `nombre` y `apellido` de todos los socios;
- acepta `"nombre"` y `"apellido"`, y ordena por esa columna; si hay empate, por `id`;
- con cualquier otro texto lanza `ValueError`.

Antes de probar, escribí en qué orden salen los cuatro socios con cada columna. Después comprobalo a mano y con el verificador, desde la carpeta `datos12`:

```sh
sh ../ciberseguridad/tramos/datos/labs/12-consultar-desde-un-programa/check.sh .
```

En Windows: `py ..\ciberseguridad\tramos\datos\labs\12-consultar-desde-un-programa\comprobar.py .`

El verificador usa sus propias bases, en una carpeta temporal, y revisa todas las funciones de `prestamos.py`. Si dejaste líneas sueltas fuera de las funciones, sacalas antes: también se ejecutan. Un «Todo bien» no dice que tus predicciones y tus explicaciones estén bien.

**Para retomar:** guardá tu programa y la salida del verificador.

## 6. Sin ayuda: las duchas del camping (25 min)

En papel. Caso ficticio. En un camping, cada ducha cuesta una ficha. Este es el programa que las descuenta. La conexión `con` tiene las claves foráneas activadas.

```python
def descontar(visitante_id):
    with con:
        con.execute("UPDATE visitantes SET fichas = fichas - 1 WHERE id = ?", (visitante_id,))

def anotar(visitante_id, ducha_id):
    with con:
        con.execute("INSERT INTO usos (visitante_id, ducha_id) VALUES (?, ?)", (visitante_id, ducha_id))

def usar_ducha(visitante_id, ducha_id):
    descontar(visitante_id)
    anotar(visitante_id, ducha_id)
```

Las tablas:

- `visitantes`: Iris (1) tiene 3 fichas y Teo (2) tiene 0. Hay un `CHECK (fichas >= 0)`.
- `duchas`: la 1 y la 2.
- `usos`: vacía. `visitante_id` y `ducha_id` son claves foráneas.

Se hacen cuatro llamadas, en este orden. Cada una está dentro de un `try` que atrapa `IntegrityError`:

```text
usar_ducha(1, 1)
usar_ducha(1, 9)
usar_ducha(2, 1)
usar_ducha(7, 1)
```

Alguien revisó el programa y anotó: «Todas las consultas usan `?` y todas las escrituras están en un `with con`. No hay nada que corregir». Entregá:

- qué pasa en cada llamada, qué escritura falla y qué queda guardado al final en las dos tablas;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- la corrección, escrita, y la prueba mínima que la distingue de la versión original;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
