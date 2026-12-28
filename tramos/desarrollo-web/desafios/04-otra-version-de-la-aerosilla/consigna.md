Una aplicación que anda todos los días tiene que cambiar tres cosas: una biblioteca, la manera de arrancar y una tabla con datos. Decidís cada paso, lo escribís y preparás cómo volver atrás si algo sale mal.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 13, la 14 y la 15. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: documentación.** Valen las clases 13 a 15 y la documentación de lo que usan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio. **Los programas y las salidas están preparados:** los escribimos para el desafío, con errores puestos a propósito. Las fechas y las sillas son inventadas.

Un cerro tiene una aerosilla de 64 sillas. Una aplicación hecha con Flask, SQLite y Waitress dice cuáles están en uso y cuáles en el taller. Corre en una computadora del cerro, tiene la base en la **versión 2** y anda todos los días. Hay que instalarla en una segunda computadora, actualizar una biblioteca y sumar un dato nuevo: cuándo se revisó cada silla.

### Los paquetes

`aerofila`, `tablerito` y `fechacorta` son paquetes inventados para este caso. En `requirements.txt` hay dos. Acá los hashes están abreviados; en el archivo están enteros:

```text
aerofila==2.0.4 \
    --hash=sha256:1f0c…9a
tablerito==1.7.0
```

Lo que muestra `python -m pip show aerofila tablerito fechacorta` en la computadora de quien programa, donde la aplicación anda. Es un resumen:

```text
Name: aerofila     Version: 2.0.4   Requires: fechacorta
Name: tablerito    Version: 1.7.0   Requires:
Name: fechacorta   Version: 0.9.2   Requires:
```

De `aerofila`, la aplicación usa `leer_fecha`, para guardar cada parada de la aerosilla en la tabla `paradas`, y `exportar(filas)`, para bajar un archivo. La lista de paradas sale con `ORDER BY fecha DESC`:

```python
base.execute("INSERT INTO paradas (fecha, motivo) VALUES (?, ?)", (leer_fecha(texto), motivo))
```

Las notas de `aerofila` 2.1.0:

> 1. `leer_fecha("5/4/2027")` devuelve `"05/04/2027"`. Antes devolvía `"2027-04-05"`.
> 2. `exportar` acepta `separador`. Si no se dice, sigue siendo la coma.
> 3. Se quitó `informe_viejo`.

Hay dos pruebas. Una pide la lista de paradas con la tabla vacía y espera un 200. La otra exporta dos sillas y compara el archivo entero.

### Cómo se pone en marcha hoy

En `servir.py`, después de los `import`:

```python
app.config["DATABASE"] = "aerosilla.db"
app.config["AVISOS"] = bool(os.environ.get("SILLAS_AVISOS"))


@app.get("/estado")
def estado():
    conexion().execute("SELECT 1")
    return "bien"


serve(app, port=8050)
```

`python servir.py` es lo que arranca la aplicación. Si `AVISOS` está prendido, manda un correo por cada silla que entra al taller. En `.gitignore` están `.venv/` y `aerosilla.db`. El repositorio tiene además `crear_base.py`, que crea las tablas de la versión 2 en la base que use la aplicación. Este es el `README`, entero:

```text
1. git clone /srv/repos/aerosilla aerosilla
2. cd aerosilla
3. python -m pip install -r requirements.txt
4. python servir.py
```

**Lo que se quiere:** tres variables de entorno. Si una está mal, la aplicación no arranca y dice cuál.

| Variable | ¿Puede faltar? | Se acepta |
| --- | --- | --- |
| `SILLAS_DATABASE` | No | Una ruta completa |
| `SILLAS_PUERTO` | Sí: 8050 | Un entero de 1 a 65535 |
| `SILLAS_AVISOS` | Sí: apagados | `true` o `false`, así escritos |

Solo tiene que contestarle a programas de la misma computadora.

### La base y la migración 3

La tabla en la versión 2, con 64 filas:

```sql
CREATE TABLE sillas (
    id      INTEGER PRIMARY KEY,
    numero  INTEGER NOT NULL,
    estado  TEXT NOT NULL
);
```

Nadie sabe cuándo se revisó cada silla antes de abril: no se anotaba. Esta es la migración que se escribió. Python abre las transacciones como viene de fábrica:

```python
def migrar(ruta):
    con = sqlite3.connect(ruta)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 3:
        return
    with con:
        con.execute(
            "ALTER TABLE sillas ADD COLUMN"
            " revisada_en TEXT NOT NULL DEFAULT '2027-04-01'"
        )
    con.execute("VACUUM INTO 'copia.db'")
    con.execute("PRAGMA user_version = 3")
```

Lo que hacen los dos programas:

| | Consulta |
| --- | --- |
| Código viejo, mostrar | `SELECT id, numero, estado FROM sillas ORDER BY numero` |
| Código viejo, agregar una silla | `INSERT INTO sillas VALUES (NULL, ?, ?)` |
| Código viejo, cambiar el estado | `UPDATE sillas SET estado = ? WHERE id = ?` |
| Código nuevo, mostrar | `SELECT id, numero, estado, revisada_en FROM sillas ORDER BY numero` |

### Cuatro días después

La migración corregida se corrió el 5 de abril a las 7, con la aplicación cerrada. La copia de antes está guardada. Hoy es 9 de abril y el cerro usa el código nuevo desde aquel día. Estas son **todas** las filas que no son iguales en la copia y en la base de hoy. En las otras, `revisada_en` está vacía:

| `id` | En la copia | Hoy |
| --- | --- | --- |
| 12 | silla 12, en uso | silla 12, en el taller, revisada el 2027-04-08 |
| 30 | silla 30, en uso | silla 30, en uso, revisada el 2027-04-09 |
| 65 | no está | silla 65, en uso, sin fecha |
| 66 | no está | silla 66, en el taller, sin fecha |

## Qué tenés que hacer

1. **Los paquetes.**
   - **a.** ¿Qué hace `pip install -r requirements.txt` en un entorno vacío, con la lista como está? ¿Por qué? Escribí qué le falta a la lista, paquete por paquete.
   - **b.** Quien programa corre esa lista en su computadora, ve `Requirement already satisfied` y dice: «Los hashes coinciden y `aerofila` es segura». Contestá las dos partes de la frase.
   - **c.** Con cada una de las tres notas de `aerofila` 2.1.0: ¿la aplicación usa eso?, ¿qué se vería distinto?, ¿alguna prueba de las que hay lo mira?
   - **d.** Escribí qué prueba sumarías antes de actualizar: qué manda y qué espera encontrar. Decidí qué hacés con la actualización y qué entra en ese commit. Si después volvés a `main` con `git switch main`, ¿qué versión de `aerofila` queda instalada?
2. **La puesta en marcha.**
   - **a.** Escribí `leer(entorno)`, que recibe las variables como un diccionario y devuelve la configuración o frena.
   - **b.** Con tu función, ¿arranca o no cada uno de estos? Si arranca, con qué puerto y con los avisos prendidos o apagados. Si no, qué variable nombra.

     | | Variables puestas |
     | --- | --- |
     | 1 | Ninguna |
     | 2 | `SILLAS_DATABASE=aerosilla.db` |
     | 3 | `SILLAS_DATABASE=/srv/cerro/aerosilla.db` |
     | 4 | La base como en 3, y `SILLAS_PUERTO=ocho` |
     | 5 | La base como en 3, y `SILLAS_AVISOS=False` |
     | 6 | La base como en 3, y `SILLAS_AVISOS=false` |

     ¿Qué hace **hoy** la aplicación con las variables del 6?
   - **c.** Escribí cómo quedan `/estado` y `serve`. ¿Qué contesta hoy `/estado` si el archivo de la base está vacío?
   - **d.** Alguien sigue el `README` al pie de la letra en la segunda computadora, con una terminal nueva y sin nada más que Python y Git. La carpeta `/srv/cerro` ya existe y puede escribir ahí. ¿Qué pasos le faltan para que la aplicación ande con tu versión de `servir.py`? Escribilos donde van.
3. **La migración.**
   - **a.** Se corta la luz. Decí cómo queda la base (si está la columna y qué dice `user_version`), qué copia hay y qué pasa al correrla otra vez. Hacelo para dos momentos de la migración de hoy: justo después del `ALTER TABLE` y justo después del `VACUUM INTO`.
   - **b.** ¿Qué dirían las 64 filas con ese `DEFAULT`, y por qué está mal? ¿Qué ponés en su lugar?
   - **c.** Escribí `migrar` corregida. Podés usar `nombre_nuevo(ruta)`, que da la ruta de un archivo que todavía no existe. ¿Qué queda ahora si se corta después del `ALTER TABLE`?
   - **d.** Con la base ya migrada, ¿qué pasa con cada consulta del código viejo? ¿Y con la del código nuevo si la base sigue en la versión 2?
   - **e.** Escribí el plan en orden, desde que la aplicación está abierta con el código viejo hasta que está abierta con el nuevo. Incluí qué comparás. ¿Se puede reabrir con el código viejo entre la migración y el código nuevo?
4. **El camino de vuelta.** Hoy, 9 de abril.
   - **a.** Si se volviera a la copia, ¿qué se perdería? Nombrá cada dato. ¿Cuánto de eso se ve comparando solo la cantidad de filas?
   - **b.** La página nueva muestra las fechas corridas un día. En la base están bien. ¿Volvés a la copia, volvés al código viejo o hacés otra cosa? Tené en cuenta qué pasaría con cada opción.
   - **c.** Otra historia: la migración terminó y, con la aplicación todavía cerrada, la comparación muestra que `estado` quedó vacío en las 64 filas. ¿Qué hacés, con qué código reabrís y qué se pierde? ¿Qué hacés con la base que quedó mal?

## Qué entregás

Un solo texto con las cuatro partes. Las funciones `leer` y `migrar` van en Python; para lo demás alcanza con decir qué cambia. Un error de tipeo no importa si se entiende qué hace la línea.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae la lista de paquetes completa, las funciones corregidas, qué queda después de cada corte y qué se pierde con cada vuelta.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un arranque:** pasá las variables por tu función, `if` por `if`.
   - **Un corte:** fijate qué se había confirmado hasta ese renglón. Lo que no, no está.
   - **Una vuelta:** compará fila por fila, no solo cuántas hay.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede creer que hay una transacción donde no la hay, inventar datos sobre los paquetes o dar por bueno un plan sin seguirlo. No le creas sin mirar:

- Pedile un caso concreto: qué se corre, dónde se corta y qué queda en la base. Hacelo también cuando diga «logrado».
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa exigencias, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu computadora, si querés

Es optativo. Python trae SQLite: podés crear la tabla en una carpeta nueva, con filas inventadas, y correr tu `migrar` ahí. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés qué hace pip con una lista a medias.** Buscá qué pasa cuando aparece un solo hash. Volvé a la [lectura 2 de la clase 13](../../clases/13-dependencias/lectura-2.md).
- **No sabés si una nota te alcanza.** Hacé las tres preguntas con un dato concreto. Volvé a la [lectura 3 de la clase 13](../../clases/13-dependencias/lectura-3.md).
- **Un «no» prende los avisos.** Pensá qué valor tiene, para Python, un texto que no está vacío. Volvé a la [lectura 1](../../clases/14-configuracion-y-puesta-en-marcha/lectura-1.md) y a la [lectura 2 de la clase 14](../../clases/14-configuracion-y-puesta-en-marcha/lectura-2.md).
- **No sabés qué quedó después del corte.** Anotá, renglón por renglón, si hay una transacción abierta en ese momento. Volvé a la [lectura 2 de la clase 15](../../clases/15-cambiar-la-base/lectura-2.md).
- **No sabés a qué volver.** Preguntate primero qué está mal: ¿los datos o la página? Volvé a la [lectura 3 de la clase 15](../../clases/15-cambiar-la-base/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los paquetes y los programas son propios. Que un solo hash obliga a todos, de «[Hash-checking Mode](https://pip.pypa.io/en/stable/topics/secure-installs/#hash-checking-mode)», en la documentación de pip. Qué hace `VACUUM INTO`, de [VACUUM](https://www.sqlite.org/lang_vacuum.html), y qué permite agregar una columna, de [ALTER TABLE](https://www.sqlite.org/lang_altertable.html), en la de SQLite. Guardar la configuración en el entorno, de [The Twelve-Factor App](https://12factor.net/config). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
