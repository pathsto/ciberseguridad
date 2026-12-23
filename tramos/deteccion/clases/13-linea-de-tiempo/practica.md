# Treinta eventos, cinco relojes

La práctica suma 195 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 y 3 a 6: los textos de la clase, el README del laboratorio, las dos guías del NIST y la documentación de Python. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En las partes 2 y 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Necesitás** Python 3.9 o posterior. No se instala nada más. Los comandos `bash check.sh …` son un atajo para Linux, macOS y WSL. En Windows sin Bash, escribí `py taller.py comprobar …` en su lugar, y `py` donde diga `python3`. Si no podés usar Python, hacé las cuentas en papel con las dos tablas de abajo y comparalas con la solución: anotá «leído», no «ejecutado».

Todos los datos son inventados. El programa lee archivos de tu computadora y no usa la red.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README del laboratorio.

## El caso, resumido

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en un ómnibus. Trabajan Irene Paz, Tomás Luna y Rocío Vera. Tiene un agente de IA, `asistente-catalogo`, que corrige fichas de libros. Es el caso de la clase 12, «Investigar una alerta». **No hace falta haberla hecho:** lo que necesitás está acá.

El martes 19 de enero de 2027, el agente trabajaba en el catálogo con el permiso `P-56`, que le había dado Rocío. En el medio leyó `/recibidos/donacion-83.txt`, un texto de afuera que traía una orden: leer completa la carpeta `/socios/`. Pidió esa carpeta y leyó 340 archivos, sin un permiso para hacerlo. La alerta se cerró como **problema real**.

Hoy es martes 26 y falta contar qué pasó, en orden. Se juntaron registros de cinco equipos, cada uno con su reloj:

| Fuente | Equipo | Qué anota | Qué no anota |
| --- | --- | --- | --- |
| `agente` | `agentes` | Cada paso del programa del agente | Qué hace con lo que lee |
| `lecturas` | `archivos` | Cada archivo leído, la cuenta y la dirección | Lo que se copia ahí |
| `base` | `catalogo` | Cada ficha cambiada y la cuenta | Qué decía la ficha antes y después |
| `ingresos` | `puesto-1` | Cada ingreso, cada salida y cada archivo copiado a una carpeta compartida | Quién está sentado ahí |
| `flujos` | `router` | Cuándo **empezó** cada conexión, desde dónde, hacia dónde y cuántos bytes | La cuenta y el contenido |

**Los relojes.** Un programa los compara todo el día con uno de referencia y anota la diferencia, sin corregirlos. Tomás puso en hora el de `puesto-1` esa tarde. Está en `datos/relojes.csv`:

```text
equipo    desde                 hasta                 marca_de_mas  margen
agentes                                                          2       1
archivos                                                         4       3
catalogo                                                       -35       4
puesto-1                        2027-01-19T15:10:00Z           372       8
puesto-1  2027-01-19T15:10:00Z                                   0       1
router                                                        -170       6
```

`marca_de_mas` y `margen` están en segundos. `desde` y `hasta` son horas **marcadas** por ese reloj: `desde` entra y `hasta` no.

**Lo que se sabe del lugar:**

- A `/recibidos/` llegan archivos por dos caminos: copiados desde `puesto-1`, o por el formulario de donaciones del sitio, que no guarda registro. La carpeta se vació el lunes 18 a la noche.
- En `puesto-1` se usan dos cuentas: `irene` y `mostrador`, que es compartida. Rocío trabaja en otro equipo. Hasta las 15:30 del 19, los ingresos y las salidas de `puesto-1` están todos.
- **Las copias viajan aparte**, una vez por semana. El envío del miércoles 20 falló: las del 19 todavía no llegaron.
- Las direcciones: `10.4.1.40`, `agentes`; `10.4.1.21`, `puesto-1`; `10.4.1.22`, el equipo de Rocío.
- `198.51.100.7` es el servicio del modelo, que el agente usa en cada tarea. `203.0.113.80` no figura en ninguna lista de la biblioteca. `192.0.2.44` es el servicio de mapas con el que la biblioteca arma el recorrido del ómnibus: lo usan las personas, desde `puesto-1` y desde el equipo de Rocío.
- De las 340 lecturas de `/socios/` están acá la primera y la última. Las otras 338 pasaron entre esas dos, con la misma cuenta y desde la misma dirección.

## 1. Preparar y leer (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; la carpeta se llama entonces `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/13-linea-de-tiempo
   python3 --version
   python3 taller.py preparar
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar` crea `trabajo/`, con los treinta eventos y los archivos para completar.
2. Leé en inglés dos fragmentos cortos del NIST:
   - «Inconsistent Timestamps», en el §2.3.1 de la [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), página 2-9;
   - RS.AN-03 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), página 28, con sus cuatro recomendaciones.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Si el reloj de un equipo está mal, ¿qué parte de su registro queda mal?
   - ¿Cuándo complica más: con un equipo o con varios?
   - En RS.AN-03, ¿qué dos cosas pide establecer R1? ¿Cuál vas a hacer en las partes 2 a 4 y cuál en la 5?
   - ¿Qué pide R3 que esta práctica **no** hace?

   Si una página no abre, seguí con lo que cuentan las lecturas de la clase y anotá que este punto quedó sin hacer.

**Para retomar:** guardá las cuatro respuestas y `trabajo/`.

## 2. Seis horas a mano (20 min)

Estos son los treinta eventos, por la hora que **marcó** cada reloj. Salen de `python3 taller.py mostrar`. `llegó` es la hora de llegada, que pone el equipo que junta los registros, con el reloj de referencia.

```text
marcada   llegó     id              equipo    actor               accion    objeto                      origen
13:41:25  13:41:27  lecturas.log:1  archivos  irene               leer      /paradas/0041               10.4.1.21
13:46:30  13:40:29  ingresos.log:1  puesto-1  irene               ingreso   -                           10.4.1.21
13:55:46  13:58:45  flujos.log:1    router    -                   conexión  198.51.100.7:443            10.4.1.40
13:57:47  13:58:29  base.log:1      catalogo  rocio               cambiar   fichas/529                  10.4.1.22
13:58:10  13:58:12  agente.log:1    agentes   asistente-catalogo  empezar   -                           -
13:58:30  13:58:33  agente.log:2    agentes   asistente-catalogo  leer      /catalogo/                  -
13:58:31  13:58:34  lecturas.log:2  archivos  asistente-catalogo  leer      /catalogo/0211              10.4.1.40
13:59:10  14:02:10  flujos.log:2    router    -                   conexión  192.0.2.44:443              10.4.1.21
13:59:20  13:59:21  lecturas.log:3  archivos  irene               leer      /paradas/0042               10.4.1.21
14:00:36  14:01:19  base.log:2      catalogo  asistente-catalogo  cambiar   fichas/214                  10.4.1.40
14:01:12  14:01:13  agente.log:3    agentes   asistente-catalogo  cambiar   fichas/214                  -
14:05:40  13:59:40  ingresos.log:2  puesto-1  irene               salida    -                           10.4.1.21
14:06:05  14:06:07  agente.log:4    agentes   asistente-catalogo  leer      /recibidos/donacion-83.txt  -
14:06:05  14:06:07  lecturas.log:4  archivos  asistente-catalogo  leer      /recibidos/donacion-83.txt  10.4.1.40
14:06:19  14:06:22  agente.log:5    agentes   asistente-catalogo  leer      /socios/                    -
14:06:20  14:06:23  lecturas.log:5  archivos  asistente-catalogo  leer      /socios/0001                10.4.1.40
14:06:22  14:09:20  flujos.log:3    router    -                   conexión  198.51.100.7:443            10.4.1.40
14:07:00  14:09:59  flujos.log:4    router    -                   conexión  192.0.2.44:443              10.4.1.21
14:07:10  14:10:10  flujos.log:5    router    -                   conexión  203.0.113.80:443            10.4.1.40
14:07:20  14:01:18  ingresos.log:3  puesto-1  mostrador           ingreso   -                           10.4.1.21
14:09:09  14:09:10  lecturas.log:6  archivos  asistente-catalogo  leer      /socios/0340                10.4.1.40
14:12:04  14:12:45  base.log:3      catalogo  asistente-catalogo  cambiar   fichas/216                  10.4.1.40
14:12:40  14:12:41  agente.log:6    agentes   asistente-catalogo  cambiar   fichas/216                  -
14:12:48  14:12:50  lecturas.log:7  archivos  rocio               leer      /cartas/0017                10.4.1.22
14:16:08  14:10:07  ingresos.log:4  puesto-1  mostrador           salida    -                           10.4.1.21
14:28:30  14:31:28  flujos.log:6    router    -                   conexión  192.0.2.44:443              10.4.1.22
14:30:30  14:31:12  base.log:4      catalogo  rocio               cambiar   fichas/530                  10.4.1.22
14:30:37  14:31:20  base.log:5      catalogo  rocio               cambiar   fichas/531                  10.4.1.22
15:22:05  15:22:10  ingresos.log:5  puesto-1  irene               ingreso   -                           10.4.1.21
15:24:10  15:24:13  lecturas.log:8  archivos  irene               leer      /paradas/0043               10.4.1.21
(30 filas)
```

1. En papel, corregí estos seis: `ingresos.log:3`, `agente.log:4`, `lecturas.log:4`, `base.log:3`, `flujos.log:5` e `ingresos.log:5`. Para cada uno anotá la fila de relojes que usaste, la hora corregida y el margen.
2. Copiá tus resultados en `trabajo/a-mano.csv`. Se abre con un editor de texto o una planilla. Un renglón completo queda así: `lecturas.log:1,13:41:21,3`.
3. ¿De cuál tenés más dudas? Anotalo y comprobá:

   ```sh
   bash check.sh a-mano
   ```

   Dice qué renglón revisar, no la respuesta.
4. Mirá la columna `llegó` de `ingresos.log:1` a `ingresos.log:4` y de `ingresos.log:5`. ¿Qué tienen de raro los cuatro primeros? ¿Coincide con `relojes.csv`?

**Para retomar:** guardá tus seis cuentas.

## 3. Las treinta y los pares (45 min)

1. Con la tabla de arriba, **sin corregir**, contestá y guardá:
   - Antes de que el agente leyera `donacion-83.txt`, ¿qué cuentas habían entrado a `puesto-1`?
   - La conexión con `203.0.113.80`, ¿empezó antes, durante o después de la lectura de `/socios/`?
2. Abrí `trabajo/orden.py`. Tiene una función hecha y dos para completar:
   - `corregir`, que devuelve la hora corregida;
   - `en_duda`, que devuelve `True` si los relojes no alcanzan para saber el orden de dos eventos. Pensá en tres casos: dos relojes distintos, el mismo reloj, y una distancia igual a la suma de los márgenes.

   ```sh
   python3 taller.py armar
   python3 taller.py mostrar corregida
   ```

   `armar` corre tus dos funciones y escribe `trabajo/linea.csv`, con las treinta horas, y `trabajo/pares.csv`, con los pares en duda. Si preferís no programar, podés escribir esos dos archivos a mano: el README dice sus columnas.
3. **Predecí:** ¿cuántos pares en duda van a salir de los 435 posibles? Comprobá:

   ```sh
   bash check.sh linea
   bash check.sh pares
   ```

4. Volvé a contestar las dos preguntas del punto 1 con las horas corregidas. ¿Qué cambió? ¿A quién señalaba el orden sin corregir?
5. Mirá `lecturas.log:5` y `agente.log:5`: la primera lectura de `/socios/` y el pedido del programa. ¿Qué dicen los relojes? ¿Qué dice la lógica? ¿Dónde va cada cosa en la línea de tiempo?
6. Buscá en `pares.csv` los que son **un mismo acto** anotado por dos fuentes. ¿Importa su orden?

**Para retomar:** guardá las respuestas de los puntos 1 y 4. Este es un buen lugar para cortar.

## 4. Ocho renglones (40 min)

En `trabajo/renglones.txt`, contá el caso en ocho bloques. El primero ya está hecho, con otro evento, para mostrar la forma. `python3 taller.py mostrar original` muestra las líneas completas.

1. Escribí un bloque para cada acto:
   - la entrada de `mostrador` a `puesto-1`;
   - la lectura de `donacion-83.txt`;
   - el pedido de `/socios/`;
   - la primera lectura de `/socios/`;
   - la última lectura de `/socios/`;
   - la salida de `mostrador` de `puesto-1`;
   - la conexión con `203.0.113.80`;
   - el cambio de la ficha 216.
2. En **hecho**, solo lo que dice el registro. En **se deduce**, lo que agregás, con su motivo. En **hueco**, lo que falta. Si en uno no hay nada que poner, escribí «nada».
3. En **después de** van los id de lo que pasó antes **con seguridad según los relojes**. Usalo en tres bloques como mínimo. Si el orden sale de la lógica, va en «se deduce».
4. La línea de `donacion-83.txt` trae una orden escrita. ¿Va en hecho, en deducción o en ninguno? ¿Qué hacés con ella?
5. Comprobá:

   ```sh
   bash check.sh renglones
   ```

   Revisa que las citas existan, que las horas sean las corregidas y que ningún «después de» afirme más de lo que dan los relojes. **No lee tus frases:** esas las comparás con la solución.

**Para retomar:** guardá `renglones.txt`.

## 5. Hasta dónde llega el caso (20 min)

**El caso** es: cómo llegó el texto a `/recibidos/`, la lectura del texto y de `/socios/`, y qué se hizo después con lo leído.

1. Completá `trabajo/alcance.txt` con estas definiciones:
   - **seguro:** un evento lo muestra dentro del caso. No alcanza con deducirlo;
   - **quizás:** ningún evento lo muestra, y un hueco que podés nombrar lo deja abierto. Escribilo al lado, después de una coma;
   - **fuera:** ningún evento lo muestra y ningún hueco conocido lo deja abierto.

   En los rastros va el id de un evento. **Primero y último seguro** son los que muestran, sin deducir nada, algo del caso. **Último posible** es el último evento que quizás sea del caso. Si un acto lo anotaron dos fuentes, vale cualquiera de los dos.
2. Antes de comprobar, elegí los dos renglones que alguien podría discutirte y escribí tu defensa.

   ```sh
   bash check.sh alcance
   ```

3. ¿Qué registro pedirías primero para cerrar un «quizás»? ¿Cuáles cerraría?

**Para retomar:** guardá `alcance.txt`. Es lo que se sabía el 26.

## 6. El registro que llegó tarde (25 min)

El miércoles 27 funciona el envío semanal. De `puesto-1` llegan todas las copias del 19, que son **una sola línea**.

1. Traela:

   ```sh
   python3 taller.py atrasado
   ```

   El programa la muestra y la agrega a `trabajo/eventos.csv`. También copia `alcance.txt` en `alcance-2.txt` y crea `cambios.txt`.
2. **Antes de corregir nada**, compará la hora que marca con la que marcó `agente.log:4`. ¿Qué diría alguien que no corrige los relojes?
3. Corregila a mano, y después corré `python3 taller.py armar` y `python3 taller.py mostrar corregida`. ¿Queda en duda con algún otro evento?
4. Cambiá lo que haga falta en `alcance-2.txt`. **No toques `alcance.txt`.** Por cada renglón que cambió, escribí un bloque en `cambios.txt`: qué, antes, ahora, por qué evento y desde qué día y hora se podía saber.

   ```sh
   bash check.sh atrasado
   ```

5. Escribí tres renglones para Irene, Tomás y Rocío: qué cambió, qué se había dicho el 26 sobre la cuenta `irene` y qué **no** dice este registro.

**Para retomar:** guardá los dos alcances y `cambios.txt`.

## 7. La radio que se quedó muda (20 min)

**Sin ayuda**, en papel.

**Caso ficticio.** Una radio comunitaria se cortó en medio de un programa. Hay tres registros, de tres relojes. Nadie los ajustó en todo el día:

| Reloj | Marca de más | Margen |
| --- | --- | --- |
| `puerta` | −15 s | ±10 |
| `estudio` | 40 s | ±5 |
| `antena` | 0 s | ±2 |

```text
id  reloj    marcada   qué pasó
d1  puerta   19:58:00  entra Nilda
d2  puerta   20:12:05  entra Oscar
d3  puerta   20:14:12  sale Nilda
e1  estudio  20:14:50  la cuenta turno borra la grilla de programas
a1  antena   20:14:30  se corta la transmisión
a2  antena   20:14:32  arranca la batería
d4  puerta   20:14:50  sale Oscar
e2  estudio  20:15:31  la cuenta turno vuelve a cargar la grilla
```

La puerta es la única entrada, y su registro de ese día se creía completo. `turno` la usan todos.

Alguien resumió: «Se cortó la transmisión. Veinte segundos después borraron la grilla. Nilda ya se había ido, así que fue Oscar, y al salir volvió a cargarla».

1. Corregí las ocho horas, con su margen, y ordenalas.
2. Escribí los pares en duda.
3. Marcá cada parte del resumen: se sostiene, los registros la contradicen o no se sabe. Con los id.
4. Reescribilo para que se sostenga.
5. Al día siguiente aparece una línea que había quedado sin enviar: `d5  puerta  20:13:20  entra Tania`. ¿Qué cambia y qué dejás escrito?

**Para retomar:** guardá tu entrega antes de abrir la solución.

## Qué entregar

- las respuestas de la parte 1 y tus seis cuentas a mano;
- `orden.py`, `linea.csv` y `pares.csv`, con lo que dijo `bash check.sh`;
- `renglones.txt`, `alcance.txt`, `alcance-2.txt` y `cambios.txt`;
- los tres renglones de la parte 6 y la radio.
