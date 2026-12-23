# Tres registros, una tabla

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Linux o macOS, con Bash y Python 3.9 o posterior. SQLite ya viene adentro de Python: no se instala nada. En Windows sirve WSL, el Linux que se instala dentro de Windows, o una máquina virtual.

**Si no podés correr Python,** hacé igual las partes 1, 2 y 6, escribí el lector de la parte 4 en papel y compará con las salidas de la solución. Anotá «leído», no «ejecutado».

El caso y los datos son ficticios. Los programas leen archivos de tu carpeta y nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README del laboratorio.

## 1. Cuatro campos de Elastic (25 min)

**Elastic Common Schema** (ECS) es un esquema público: una lista de nombres de campos para que registros distintos digan lo mismo con la misma palabra. No hay que instalar nada, solo leer. Está en inglés.

1. Abrí [Base fields](https://www.elastic.co/docs/reference/ecs/ecs-base) y leé `@timestamp`. Después, en [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event), leé `event.created`, `event.ingested`, `event.original` y `event.outcome`. Por último, los [valores permitidos de event.outcome](https://www.elastic.co/docs/reference/ecs/ecs-allowed-values-event-outcome).
2. Completá la tabla con tus palabras y copiá la frase corta en la que te apoyás:

   | Campo de ECS | Qué guarda | Nuestra columna | En qué se diferencian |
   | --- | --- | --- | --- |
   | `@timestamp` | … | … | … |
   | `event.ingested` | … | … | … |
   | `event.outcome` | … | … | … |
   | `event.original` | … | … | … |

3. Contestá:
   - Si la fuente no trae la hora del hecho, ¿qué suele poner ECS en `@timestamp`? ¿Qué hace nuestro programa? ¿Qué gana y qué pierde cada uno?
   - ¿Cuándo dice ECS que `event.outcome` no se completa? ¿Qué filas de nuestra tabla están en ese caso?
   - ¿`unknown` y nuestro `desconocido` quieren decir lo mismo?
4. Explicá en **una** frase la diferencia entre `hora` y `hora_llegada`.

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá la tabla y tu frase.

## 2. Siete líneas a mano (30 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; la primera carpeta se va a llamar `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/02-una-misma-forma
   python3 --version
   bash preparar.sh
   cd trabajo
   ```

   `preparar.sh` copia los programas y los datos a `trabajo/`, donde vas a escribir. Todo lo que sigue se corre desde ahí.
2. Leé `datos/fuentes.json`: es la ficha de las tres fuentes. ¿Qué zona dice cada una? ¿Qué palabras de resultado conoce?
3. Mirá estas líneas. `sed -n '5p'` muestra solo la línea 5 de un archivo:

   ```sh
   sed -n -e '1p' -e '8p' -e '10p' -e '16p' -e '20p' datos/ingresos.log
   sed -n '4p' datos/catalogo.csv
   sed -n '4p' datos/agente.jsonl
   ```

4. Para cada una decidí, **en papel y sin correr nada más**, si va a `eventos` o a `rechazados`. Si es un evento, completá las trece columnas; si no, escribí el motivo. En la 20 tenés que buscar en el archivo si hay una línea igual antes.

   En `ingresos.log`, `usuario` es el actor; `orden`, el objeto; y `desde`, el origen.
5. Marcá en cuál confiás menos y por qué.

**Para retomar:** guardá las siete líneas pasadas a mano. Las vas a usar para saber si tu lector entiende bien.

## 3. Los dos lectores que ya están (25 min)

1. Abrí `lectores.py`. Leé `a_utc`, `exigir`, `evento`, `leer_csv` y `leer_json`. No leas todavía `leer_texto`. Contestá:
   - ¿En qué orden prueba `a_utc` las tres reglas de la zona?
   - ¿Qué línea convierte un resultado que la ficha no nombra en `desconocido`?
   - `exigir` no pide `resultado` cuando la acción es `señal`. ¿Por qué?
   - ¿Qué pone `leer_csv` en `comparar`, y para qué se usa?
2. Probá qué hace un corte por comas. Abrí la consola con `python3` y pegá esto; se cierra con `exit()`:

   ```python
   import csv
   linea = 'irene.paz,alta,"Mapas, postales y otros papeles",ok'
   print(linea.split(","))
   print(next(csv.reader([linea])))
   ```

3. **Predicción.** Con los archivos a la vista, anotá cuántos eventos y cuántos rechazados van a dar `catalogo.csv` y `agente.jsonl`, y el motivo de cada rechazo.
4. Comprobalo:

   ```sh
   python3 normalizar.py
   python3 consulta.py "SELECT id, motivo FROM rechazados"
   python3 consulta.py "SELECT id, hora, actor, en_nombre_de, accion, resultado, repite FROM eventos ORDER BY id"
   ```

   `consulta.py` corre una consulta en `eventos.db` sin poder cambiarla. El programa avisa que falta el lector de `ingresos.log`: es lo que vas a escribir.
5. Compará con las dos líneas que pasaste a mano: `catalogo.csv:4` y `agente.jsonl:4`.
6. `agente.jsonl:3` y `catalogo.csv:3` hablan del mismo cambio. ¿Por qué ninguna tiene `repite`? ¿Qué sabés con las dos que no sabrías con una?

**Para retomar:** guardá tus predicciones y las salidas. Este es un buen lugar para cortar.

## 4. El lector de texto (45 min)

1. **Predicción.** `ingresos.log` tiene 22 líneas. ¿Cuántos eventos, cuántos rechazados y cuántos eventos con `repite` van a salir?
2. En `lectores.py`, completá `leer_texto`. Ya está cortada la llegada y ya están separadas las palabras. `shlex.split` corta por espacios y deja junto lo que va entre comillas dobles. Los comentarios dicen los cinco pasos que faltan. El formato es siempre:

   ```text
   <llegada>|<fecha> <hora> <equipo> <accion> [clave=valor ...]
   ```

   En `comparar` va `resto`, que es la línea sin la llegada. No hace falta tocar otra función ni `normalizar.py`.
3. Corré la carga desde cero, y repetí este par de comandos **cada vez que cambies el lector**:

   ```sh
   rm -f eventos.db
   python3 normalizar.py
   ```

   ¿Qué pasaría con las filas viejas si no borraras `eventos.db`?
4. Compará con tu predicción y con las cinco líneas que pasaste a mano:

   ```sh
   python3 consulta.py "SELECT * FROM eventos WHERE id IN ('ingresos.log:1', 'ingresos.log:8', 'ingresos.log:20')"
   python3 consulta.py "SELECT id, motivo FROM rechazados WHERE fuente = 'ingresos'"
   python3 consulta.py "SELECT id, repite FROM eventos WHERE fuente = 'ingresos' AND repite IS NOT NULL"
   ```

   Si una columna no coincide, decidí con la línea y la ficha quién se equivocó: vos o el programa.
5. Una línea se puede cortar en cualquier lado. En la consola de Python, probá tu lector con cortes que no están en el archivo. **Antes** de cada uno, anotá qué tiene que pasar:

   ```python
   import json
   from lectores import leer_texto
   ficha = json.load(open("datos/fuentes.json", encoding="utf-8"))["ingresos.log"]
   leer_texto("2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usua", ficha)
   ```

   Probá también uno cortado en medio de la hora y una línea vacía, `""`. En los tres casos tiene que salir `lectores.NoSeEntiende`. Si sale otra excepción, el programa se detendría entero por una sola línea. Si corregís el lector, cerrá la consola con `exit()` y abrila de nuevo: la que está abierta sigue usando la versión anterior.

   Hay un corte que el lector no puede notar: el que cae dentro del último valor. `resultado=recha` entra como `desconocido`.
6. Corré el verificador. Está una carpeta más arriba:

   ```sh
   bash ../check.sh
   ```

   Arma líneas nuevas al azar, de las que sabe la respuesta, y compara cada columna. Si algo falla, dice qué columna y qué línea mirar. Mira lo que queda en las tablas: tu código puede ser distinto del de la solución, y los motivos los escribís como quieras.

**Para retomar:** guardá `lectores.py` y la salida del verificador.

## 5. Tres cuentas, y lo que no ven (25 min)

1. **Predicción.** ¿Qué van a decir las tres cuentas? Comprobalo:

   ```sh
   python3 cuentas.py
   ```

2. Elegí dos de los diez eventos que salieron y hacé la vuelta a mano, con `sed` y con `consulta.py`.
3. Ahora rompé algo a propósito. En `evento`, dentro de `lectores.py`, cambiá `"desconocido"` por `"éxito"`. **Predecí** qué van a decir las tres cuentas y el verificador. Comprobalo:

   ```sh
   rm -f eventos.db
   python3 normalizar.py
   python3 cuentas.py
   bash ../check.sh
   ```

   Volvé a poner `"desconocido"` y cargá de nuevo desde cero.
4. Para cada cuenta, escribí un error que **sí** encontraría. Después, dos errores que pasarían las tres.
5. Una pregunta de verdad: **¿quién dio de baja «Afiches repetidos»?** Buscá primero en `eventos` y después en `rechazados`:

   ```sh
   python3 consulta.py "SELECT id, hora, actor, accion, resultado FROM eventos WHERE objeto = 'Afiches repetidos'"
   python3 consulta.py "SELECT id, motivo, original FROM rechazados WHERE original LIKE '%Afiches repetidos%'"
   ```

   ¿Qué habrías contestado con la primera consulta sola? ¿Qué contestás ahora, qué no sabés y a quién le preguntarías qué?

**Para retomar:** guardá las salidas y tu respuesta del punto 5.

## 6. Sin ayuda: el refugio de montaña (25 min)

En papel. Caso ficticio, con otra fuente. Un refugio alquila equipos y su registro, `alquileres.txt`, llega a una carpeta común. La ficha dice:

- campos separados por punto y coma: llegada, hora, puesto, quién, acción y resultado;
- la hora es local, zona `-0300`;
- `listo` es `éxito` y `cancelado` es `fallo`.

```text
2026-08-02T12:00:04Z;2026-08-02 09:00:00;caja;;señal;
2026-08-02T12:10:09Z;2026-08-02 09:10:07;caja;lidia;alquiler;listo
2026-08-02T12:10:31Z;2026-08-02 09:10:29;caja;lidia;alquiler;listo
2026-08-02T12:40:03Z;2026-08-02 12:40:00Z;caja;lidia;devolucion;listo
2026-08-02T12:52:11Z;2026-08-02 09:52:10;caja;lidia;alquiler;a medias
2026-08-02T12:55:40Z;2026-08-02 09:55:38;caja;lidia;alqu
2026-08-02T15:40:00Z;2026-08-02 09:10:29;caja;lidia;alquiler;listo
```

Quien armó la tabla dejó este resumen:

1. «Siete líneas, seis eventos y un rechazado: la cuenta da, así que la tabla está bien.»
2. «Hubo tres alquileres listos.»
3. «La devolución fue a las 15:40 en UTC, porque la ficha dice `-0300`.»
4. «El alquiler de las 9:52 falló.»
5. «La última línea es un reenvío, porque llegó tres horas y media después. Se puede borrar.»

Entregá:

- una tabla con las siete líneas: `id`, `hora` en UTC, `resultado` y `repite`, o el motivo del rechazo;
- un dictamen de cada frase: qué parte se sostiene, qué parte no y con qué línea;
- la primera pregunta que le harías a quien mantiene ese sistema, y qué cambiaría en la tabla según lo que conteste.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
