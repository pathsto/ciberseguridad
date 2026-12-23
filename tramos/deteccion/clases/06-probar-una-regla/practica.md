# Una regla para la lista de socios

La práctica suma 190 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den la regla hecha. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Linux o macOS, con Bash y Python 3.9 o posterior. En Windows sirve WSL, el Linux que se instala dentro de Windows. No se instala nada más: SQLite viene adentro de Python, y Sigma se escribe y se lee, no se corre. Si no podés usar una computadora así, hacé los casos en papel y seguí las salidas de la solución; anotá «leído», no «ejecutado».

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en un ómnibus. Trabajan Irene Paz, Tomás Luna y Rocío Vera, con las cuentas `irene`, `tomas` y `rocio`. Hay una cuenta que comparten, `mostrador`; un servicio que copia los datos, `copias`; y un agente de IA que ordena el catálogo, `asistente-catalogo`. La base está en el equipo `servidor`, y el ómnibus lleva una copia en `pc-camion`.

**La hipótesis ya está escrita:**

> Alguien usa permisos de administración para llevarse la lista de socios. Se vería un `sudo` con éxito (fuente `ingresos`) y después, **en el mismo equipo**, una exportación de `socios` con éxito (fuente `base`). Entre los dos pasan de 0 a 600 segundos, con los dos bordes adentro. Si caen en el mismo segundo no se sabe cuál fue primero; acá se decidió avisar igual. No importa si las cuentas son distintas: con `sudo` se puede pasar a otra. Las exportaciones que se sabe que hizo `copias` son habituales y no avisan. Una línea repetida no es otra exportación.

## 1. Conseguir los archivos y leer Sigma (25 min)

1. Si no tenés el laboratorio: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; en ese caso la carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/06-probar-una-regla
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir. **No abras `rotas/` ni `revisar.py` hasta la parte 4:** tienen las respuestas.
2. Leé en inglés tres partes de la [especificación de Sigma](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html): «LogSource», «Detection» (alcanza con «General», «Lists» y «Maps») y «Special Field Values». Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Para qué sirve `definition` dentro de `logsource`? ¿Lo usa el conversor?
   - Dos condiciones en un mismo mapa, ¿se unen con «y» o con «o»? ¿Y dos valores en una lista?
   - ¿Qué dice sobre `null`, y quién decide qué efecto tiene?
3. Copiá la hipótesis y marcale las cinco partes: qué hecho se busca, qué tuvo que pasar cerca, qué los une, en qué plazo y qué se exceptúa.

**Para retomar:** guardá tus respuestas y la carpeta `trabajo/`.

## 2. Ocho eventos, antes que la regla (35 min)

Todas las pruebas parten de un solo `sudo` con éxito, de `irene`, en `servidor`, a las **14:00:00**. Vos escribís la exportación que viene después, o antes, y si la regla tiene que avisar.

1. En papel, hacé una tabla de ocho eventos: por lo menos dos que avisan y tres parecidos que no. Entre los ocho tiene que haber uno justo en el borde del plazo y uno con el actor vacío. En los que no avisan, cambiá una sola cosa. Al lado de cada uno, escribí qué error de la regla descubriría.
2. Pasalos a `trabajo/casos.csv`, uno por renglón:

   ```sh
   nano trabajo/casos.csv
   ```

   En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. El archivo ya trae el primero, que cuenta como uno de los ocho:

   ```text
   nombre,hora,equipo,actor,accion,objeto,resultado,avisa
   a los cinco minutos,14:05:00,servidor,tomas,exportar,socios,éxito,sí
   ```

   Un dato vacío son dos comas seguidas. En `resultado` va `éxito`, `fallo` o `desconocido`. Todos los eventos son de la fuente `base`.
3. Antes de comprobar, anotá cuál te hace dudar y por qué. Después:

   ```sh
   bash check.sh casos
   ```

   Compara tu columna `avisa` con la hipótesis. Si un renglón no coincide, releé la hipótesis con ese evento adelante. No mira si tus casos son buenos: eso se ve en la parte 4.
4. Abrí `trabajo/test_regla.py`. Usa `unittest`, el módulo de Python para escribir pruebas:
   - Cada método que empieza con `test_` es una prueba. `setUp` corre antes de cada una y arma una base nueva, con el `sudo` de las 14:00:00.
   - `test_casos` recorre tus ocho renglones. `subTest` hace que, si uno falla, los demás se prueben igual.
   - `agregar` carga un evento y `avisos` corre la regla y devuelve los `id` por los que avisa. `assertEqual` compara eso con lo esperado.
5. Falta una prueba que no entra en un renglón, porque necesita dos exportaciones. Escribí `test_repetida` donde dice el comentario, con la sangría de los otros métodos:
   - Agregá la exportación `E1` de las 14:05:00. Copiá la forma de `agregar` que está en `test_casos`, con los valores escritos.
   - Agregá `E2` igual, con `hora_llegada="14:40:00"` y `repite="E1"`. En la tabla, `repite` guarda el `id` de la primera línea igual.
   - Comprobá que sale un solo aviso, `["E1"]`.

**Para retomar:** guardá `trabajo/`. La regla todavía no existe y las pruebas van a fallar: está bien.

## 3. La regla en SQL, y una excepción que calla de más (45 min)

1. Completá los cuatro huecos `____` de `trabajo/regla.sql`. `e` es la exportación y `s`, el `sudo`.
2. En el renglón de la excepción, escribí **esta versión**, aunque sospeches de ella:

   ```sql
     AND NOT e.actor = 'copias'
   ```

3. **Predecí** cuáles de tus casos van a fallar. Después corré las pruebas desde `trabajo/`:

   ```sh
   cd trabajo
   python3 -m unittest
   cd ..
   ```

   Si pasan todas, dice `OK`. Si no, por cada falla muestra el caso, lo que salió y lo que se esperaba. `Lists differ: [] != ['E1']` quiere decir que la regla calló y tenía que avisar. Si pasan todas, tu caso del actor vacío calla también por otra cosa: cargá uno que solo cambie el actor.
4. Buscá la causa. Esta orden abre SQLite en memoria y le pregunta por tres actores. Antes de correrla, completá en papel una tabla de tres renglones y dos columnas:

   ```sh
   python3 -c "
   import sqlite3
   con = sqlite3.connect(':memory:')
   for actor in ('copias', 'tomas', None):
       print(actor, con.execute('SELECT NOT ? = ?, ? IS NOT ?', (actor, 'copias', actor, 'copias')).fetchone())
   "
   ```

   `1` es verdadero, `0` es falso y `None` es `NULL`. La primera columna es la excepción que escribiste.
5. Explicá en dos frases por qué la regla callaba con el actor vacío, y qué decía la hipótesis sobre ese caso. Corregí la excepción y volvé a correr las pruebas.
6. Comprobá la regla con situaciones que no están entre tus casos:

   ```sh
   bash check.sh regla
   ```

   Si falta algo, dice en qué situación y si calló o avisó de más. Se acepta cualquier consulta que cumpla la hipótesis, devuelva una columna `id` y traiga una sola fila por exportación.

**Para retomar:** guardá `trabajo/`, tu tabla y tus dos frases. Este es un buen lugar para cortar.

## 4. Al revés: romper la regla (20 min)

1. Hacé una copia y rompela vos. Sacá la condición de las líneas repetidas:

   ```sh
   grep -v repite trabajo/regla.sql > trabajo/sin-repite.sql
   cd trabajo
   REGLA=sin-repite.sql python3 -m unittest
   cd ..
   ```

   `grep -v` copia todo menos los renglones que dicen `repite`. `REGLA=` les dice a las pruebas qué archivo usar, solo en esa orden. **Predecí** qué prueba falla y qué lista muestra. Si pasa todo, revisá `test_repetida`.
2. La carpeta `rotas/` trae cuatro versiones, cada una con un error distinto. Sin abrirlas, anotá cuántas creés que tus pruebas van a descubrir. Después:

   ```sh
   bash check.sh rotas
   ```

   Primero corre tus pruebas con una regla que cumple la hipótesis: tienen que pasar. Después, con cada versión rota: tiene que fallar al menos una.
3. Si una versión pasa todas tus pruebas, abrila, compará renglón por renglón con tu regla y agregá el caso que faltaba. Repetí hasta que las descubras a todas.
4. Abrí las cuatro. Para cada una escribí qué cambió, qué caso tuyo la descubrió y qué se perdería en la biblioteca: ¿calla de más o avisa de más?

**Para retomar:** guardá `trabajo/` y tus cuatro frases.

## 5. Un día de registros (20 min)

1. Mirá el día 12 de noviembre, de 13:00 a 17:00 UTC:

   ```sh
   python3 correr.py ver
   python3 correr.py senales
   ```

   El primero muestra los eventos; un guion es un dato vacío. El segundo, las señales: cada fuente de cada equipo manda una al empezar la hora, aunque no pase nada. Si la señal falta, de esa hora no hay datos.
2. **Marcá a mano** qué exportaciones tienen que avisar. Recién entonces corré la regla:

   ```sh
   python3 correr.py
   ```

3. ¿Qué aviso se habría perdido con `NOT e.actor = 'copias'`? Probalo en una copia de la regla, `trabajo/con-not.sql`, y corré `python3 correr.py trabajo/con-not.sql`.
4. A las 15:20 el `sudo` es de `copias` y a las 15:26 exporta `asistente-catalogo`, a pedido de `tomas`. La regla avisa. ¿Cumple la hipótesis? ¿Muestra que el agente usó `sudo`? Escribí qué mirarías primero.
5. A las 16:15 hay un `sudo` de `rocio` en `servidor`, y ningún aviso. ¿Se puede escribir «después de ese `sudo` nadie exportó la lista»? Apoyate en las señales.

**Para retomar:** guardá tus respuestas.

## 6. La regla en Sigma y su ficha (25 min)

1. Completá `trabajo/regla.yml`: los huecos, la excepción y qué hacer si no hay actor. Usá espacios, no tabulaciones. Una pista: poné `actor: null` en un grupo aparte. Adentro de `seleccion` se uniría con «y», y la pieza solo miraría exportaciones sin actor.
2. Ningún programa la revisa. Controlala con esta lista:
   - Dice las dos fuentes, cada una en su pieza.
   - `group-by` nombra lo que une los dos hechos, y `timespan`, el plazo.
   - Los nombres de `rules` son los `name` de las piezas, en el orden en que pasan.
   - Leé tu `condition` en voz alta con tres actores: `copias`, `tomas` y ninguno. Avisa en los dos últimos.
   - `falsepositives` tiene un caso concreto, no «puede haber».
3. Completá `trabajo/ficha.md`. Para «qué no ve», recorré las cinco partes de la regla y buscá por lo menos tres hechos parecidos que pasarían sin aviso. En «cómo se probó», poné cuántos casos, qué versiones rotas descubren y sobre qué datos.
4. Probá la ficha: elegí el aviso de las 14:40 y seguí tu «primer paso» con los datos del día. Si no llegás a saber qué mirar después, cambialo.

**Para retomar:** guardá `trabajo/`.

## 7. Un caso nuevo, sin ayuda (20 min)

**Caso ficticio.** Un taller de barriletes guarda sus registros en una tabla parecida. Quiere saber si alguien entra y borra planos enseguida:

> Alguien ingresa con éxito y, de 0 a 600 segundos después, la misma cuenta borra `planos`. Los borrados que se sabe que hizo `limpieza` no avisan. Si el borrado no dice quién lo hizo, avisa cuando hubo cualquier ingreso con éxito en ese plazo.

La regla:

```sql
SELECT b.id
FROM eventos AS b
WHERE b.accion = 'borrar' AND b.objeto = 'planos' AND b.repite IS NULL
  AND (b.actor <> 'limpieza' OR b.actor IS NULL)
  AND EXISTS (
      SELECT 1 FROM eventos AS i
      WHERE i.accion = 'ingreso' AND i.resultado = 'éxito'
        AND i.actor = b.actor
        AND strftime('%s', b.hora) - strftime('%s', i.hora) BETWEEN 0 AND 600
  );
```

Y un rato de registros, completo:

```text
id  hora      actor     accion   objeto  resultado
I1  10:00:00  ana       ingreso  taller  éxito
B1  10:04:00  ana       borrar   planos  éxito
B2  10:05:00  -         borrar   planos  éxito
I2  10:06:00  limpieza  ingreso  taller  éxito
B3  10:07:00  limpieza  borrar   planos  éxito
B4  10:10:00  ana       borrar   planos  éxito
I3  10:20:00  beto      ingreso  taller  fallo
B5  10:21:00  beto      borrar   planos  éxito
```

En papel, sin correr nada:

1. Para cada borrado, ¿qué hace la regla y qué pide la hipótesis?
2. Hay una diferencia. ¿Qué condición la causa?
3. Corregí la regla.
4. Escribí dos casos de prueba: uno que falle con la regla de antes y pase con la tuya, y otro que vigile que tu arreglo no avise de más.
5. Nombrá algo permitido que la regla corregida va a avisar.
