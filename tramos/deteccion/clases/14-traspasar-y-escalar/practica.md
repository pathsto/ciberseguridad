# De seis alertas a una nota

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4: así la prueba de la nota queda para otro día.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. Si no podés correrlo, los textos y los registros se leen con cualquier editor en las carpetas `textos/` y `registros/` del laboratorio, sin adelantarte a la parte en la que estás. Te corregís con la solución. Al lado de cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Ningún programa usa la red ni mira tu computadora.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## La biblioteca

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en un ómnibus. Vos atendés las alertas algunos días, con tu cuenta, `atencion`. Todas las horas están en UTC.

| Quién | Qué hace |
| --- | --- |
| Irene Paz (`irene`) | Dirige la biblioteca. Decide si se corta un servicio, si se avisa a los socios y qué se habla con gente de afuera |
| Tomás Luna (`tomas`) | Mantiene los equipos y las cuentas. Solo él entra a `agentes`, donde corre el agente |
| Rocío Vera (`rocio`) | Atiende el mostrador y, algunos días, las alertas |
| `mostrador` | Cuenta que comparten quienes atienden. No administra nada |
| `copias` | Un servicio que guarda copias de seguridad. Administra los archivos |
| `asistente-catalogo` | El agente de IA que corrige fichas de libros |

Las carpetas están en el equipo `archivos`.

| Carpeta | Qué guarda |
| --- | --- |
| `/socios/` | 900 fichas: nombre, dirección, teléfono y qué leyó cada persona |
| `/catalogo/` y `/fotos/` | Los libros y las fotos del ómnibus. Se pueden recuperar |
| `/recibidos/` | Lo que manda gente de afuera. Se lee con cualquier permiso |

**El agente.** Cada tarea se le concede con un permiso, que tiene número, nombra una carpeta y vence. Antes de cada paso, su programa mira si el permiso está activo. **No mira qué carpeta nombra:** eso es una regla escrita.

**Lo que podés hacer sin preguntar:** mirar registros, preguntarle a alguien por lo que hizo su cuenta y pausar un permiso del agente. Para todo lo demás, se llama.

## 1. Dos secciones y un renglón (20 min)

1. Leé en inglés «Clear, Live Handoff» y «When to Declare an Incident», en el capítulo 14 de [Site Reliability Engineering](https://sre.google/sre-book/managing-incidents/). Son dos secciones cortas. *Incident commander* es quien dirige la respuesta.
2. Leé en inglés el renglón **DE.AE-08** de la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST: está en la página 26, según el número impreso al pie.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué tiene que pasar para que termine el traspaso?
   - ¿Por qué conviene declarar temprano, aunque después resulte algo simple?
   - De las tres condiciones de Google, ¿cuál habla de tiempo?, ¿cuál, de falta de gente?
   - Según el NIST, ¿a qué se aplican los criterios, y qué más hay que considerar antes de declarar?
4. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; la carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/14-traspaso
   python3 --version
   python3 traspaso.py preparar
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar` crea `trabajo/`, con los archivos para completar. En Windows, el comando puede ser `py` en lugar de `python3`.

**Para retomar:** guardá las cuatro respuestas.

## 2. Tus criterios, sin ver los casos (30 min)

1. Releé las tablas de la biblioteca. Para cada tema, pensá qué te haría llamar aunque fuera tarde.
2. Abrí `trabajo/criterios.txt` con un editor de texto y escribí **un criterio por tema**: daño, cuentas, tiempo y decisión. Cada uno termina con una flecha, `->`, y a quién llamás. En el del tiempo, poné los minutos con un número.
3. Probalos vos: ¿dos personas con los mismos datos contestarían lo mismo? Buscá palabras como «grave», «raro» o «importante» y cambialas por algo que se pueda ir a mirar.
4. Comprobá la forma y mirá los que usa la biblioteca:

   ```sh
   python3 revisar.py criterios
   python3 traspaso.py criterios
   ```

   El primero no juzga tus ideas. El segundo guarda una copia de las tuyas en `trabajo/criterios-vistos.txt`, para que después puedas ver qué pensabas antes de los casos.
5. Compará, tema por tema, y anotá: algo que ellos piden y vos no, algo que vos pedís y ellos no, y un caso imaginado en el que darían respuestas distintas.

No cambies los tuyos todavía. En la parte 3 se usan **los de la biblioteca**, para que tu respuesta se pueda comprobar.

**Para retomar:** guardá `trabajo/` y la comparación.

## 3. Seis casos (35 min)

1. Mostralos:

   ```sh
   python3 traspaso.py casos
   ```

2. En `trabajo/casos.csv` hay un renglón por caso. Para cada uno, pasá los cuatro criterios en orden, sin saltear ninguno, y completá:

   | Columna | Qué va |
   | --- | --- |
   | `escalar` | `si` o `no` |
   | `criterios` | Los números de los que se cumplen. Si son dos, separados por un espacio: `1 4`. Vacío si no escalás |
   | `a_quien` | `irene`, `tomas` o los dos, según las flechas. Vacío si no escalás |
   | `pausar` | El número del permiso que pausás ahora, o `no` |
   | `motivo` | El dato del caso que decide. Si no escalás y queda abierto, qué hacés y a qué hora lo volvés a mirar |

   Por ejemplo, para otro caso: `X,si,4,irene,no,Hay que contestarle al diario que preguntó`.
3. Marcá los dos en los que menos confiás y comprobá:

   ```sh
   python3 revisar.py casos
   ```

4. En el que pausaste, **predecí**: ¿cuántas fichas más habría leído el agente si primero llamabas a Irene y pausabas a las 14:50? Compará:

   ```sh
   python3 traspaso.py pausar 14:33
   python3 traspaso.py pausar 14:50
   ```

   Es una cuenta con el ritmo de ese día; no toca nada.
5. Volvé a tus criterios. ¿En qué caso te habrían llevado a otra decisión? Decidí si cambiás el tuyo o si te sigue pareciendo mejor, y escribí por qué. Si lo cambiás, anotá la fecha: vale para los casos que vienen.

**Para retomar:** guardá `trabajo/casos.csv` y esa decisión.

## 4. La nota del caso E (45 min)

Es el miércoles 10 de marzo de 2027, a las 20:45. Pausaste P-74 y llamaste a Irene. El caso sigue abierto y mañana, desde las 12:00, atiende Rocío.

1. Leé lo que fuiste anotando:

   ```sh
   python3 traspaso.py bitacora
   ```

   Son apuntes: están en el orden en que pasaron las cosas, y **no todo lo que dicen se sostiene**. Hay dos conclusiones que los registros no alcanzan a probar, un número que hay que revisar y un renglón que no es de este caso.
2. Compará cada apunte con los registros antes de pasarlo a la nota. Están en `registros/`: se abren con un editor o se consultan en la tabla `eventos`. Esta consulta cuenta las lecturas:

   ```sh
   python3 traspaso.py consulta "SELECT COUNT(*) AS lineas, COUNT(DISTINCT objeto) AS archivos, MIN(hora) AS primera, MAX(hora) AS ultima FROM eventos WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo' AND objeto LIKE '/socios/%'"
   ```

   `COUNT(*)` cuenta líneas y `COUNT(DISTINCT objeto)`, archivos distintos. Una línea puede llegar dos veces.
3. Para buscar una línea que citar, pedí su `id`, que es el archivo y el número de línea:

   ```sh
   python3 traspaso.py consulta "SELECT id, hora, actor, en_nombre_de, accion, objeto FROM eventos WHERE fuente IN ('permisos', 'agente') AND accion <> 'señal' AND hora >= '2027-03-10T14:00:00Z'"
   ```

   En `en_nombre_de` va el número del permiso.
4. Antes de creerle al apunte sobre `flujos`, que anota quién se conectó con quién, contá sus señales. Tendría que haber una por hora de cada equipo:

   ```sh
   python3 traspaso.py consulta "SELECT equipo, substr(hora, 12, 2) AS hora_utc FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' ORDER BY equipo, hora"
   ```

   `substr(hora, 12, 2)` se queda con las dos cifras de la hora. ¿Qué horas le faltan a `agentes`? ¿Qué cambia eso en tu nota?
5. Escribí `trabajo/nota.txt`. Las siete partes ya tienen su título, entre corchetes: no los cambies. Debajo de cada uno, un hecho por renglón, con un guion adelante.
   - En **se sabe**, cada renglón lleva al menos una línea citada: `permisos.log:8`.
   - Tus apuntes también se citan, por ejemplo `bitacora.txt:4`, cuando son la única prueba de algo, como una llamada. Citá los que hagan falta, no todos.
   - Los números, en cifras. En **revisión**, día y hora así: `2027-03-11T18:00:00Z`.
6. Leela en voz alta como si no supieras nada. ¿Cada «lo», «eso» y «el equipo» dice de qué habla?
7. Comprobá la forma. El programa mira que las líneas existan, que haya responsable y que la revisión llegue a tiempo; no lee si lo que afirmás es cierto:

   ```sh
   python3 revisar.py nota
   ```

**Para retomar:** guardá `trabajo/nota.txt`. **Si podés, cortá acá y seguí otro día.**

## 5. Solo con la nota (25 min)

1. Cerrá los registros y los apuntes, y no vuelvas a la parte 4 hasta terminar el punto 3. Corré:

   ```sh
   python3 traspaso.py cerrar
   ```

   Deja en `trabajo/para-rocio/` dos archivos: tu nota y las líneas que cita, y nada más. Después te hace ocho preguntas.
2. Contestalas en `trabajo/respuestas.txt`, un renglón por número. Sos Rocío: usá solo esos dos archivos. Si algo lo recordás y no está escrito ahí, poné `falta`.
3. **Predecí** cuántas de las ocho salen solo de la nota. Después comprobá:

   ```sh
   python3 revisar.py respuestas
   ```

   Compara cada respuesta con los registros y también la busca en la nota y sus líneas. Reconoce palabras y números: si una respuesta correcta no pasa, escribila con las palabras de la pregunta.
4. Anotá qué faltaba. Eso es el resultado de esta parte, más que el ocho de ocho. Corregí la nota, corré `cerrar` otra vez y volvé a comprobar.
5. Escribí el mensaje con el que le pasás el caso a Rocío, en tres oraciones como mucho. Tiene que quedar claro de quién es el caso antes y después de que ella conteste.

**Para retomar:** guardá las dos versiones de la nota y la lista de lo que faltaba.

## 6. La quesería (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una quesería tiene cámaras de frío que se controlan desde una computadora. Trabajan Nora, que la dirige; Fabio, que mantiene los equipos; y Lidia y Bruno, que se turnan para mirar las alertas. Sus criterios son estos, y alcanza con uno:

1. **Daño:** una cámara estuvo fuera de su rango de temperatura más de 20 minutos. Se llama a Nora.
2. **Cuentas:** la cuenta `control`, que maneja las cámaras, hizo algo que no está en la lista de trabajos. Se llama a Fabio.
3. **Tiempo:** 45 minutos sin saber qué pasó. Se llama a Fabio.
4. **Decisión:** hay que tirar mercadería o avisarle a un cliente. Lo decide Nora.

Quien atiende puede, sin preguntar, poner una cámara en modo manual: se queda en la temperatura que tiene y la computadora no la puede cambiar. Se deshace al volver al modo automático.

**A.** Para cada situación, decí si se escala, por qué criterio, a quién, y si se frena algo antes de llamar.

1. Son las 9:10 y Lidia empezó a las 8:55. Entre las 8:30 y las 8:42 la cámara 2 estuvo un grado arriba de su rango, porque dejaron la puerta abierta: está anotado. Volvió sola.
2. Son las 11:05. Desde las 11:00, `control` sube de a poco, cada minuto, la temperatura de la cámara 1, sin ningún trabajo en la lista. Todavía está dentro del rango.
3. Son las 15:50 y Bruno empezó a las 15:00. Un sensor marca de a ratos una temperatura imposible. El termómetro de adentro muestra que la cámara está en su rango. No sabe si falla el sensor o alguien cambia los datos.

**B.** Bruno termina a las 18:00 y le deja esta nota a Lidia, que entra a las 6:00:

> «Hoy `control` tocó la cámara 1 sin que nadie lo pidiera. Seguro que entraron con la clave de Fabio. Se tomaron medidas y quedó todo controlado. Fabio está avisado. Ojo con el registro del controlador, que se borra solo. Seguimos mañana.»

Anotá cinco cosas que Lidia no puede contestar con esta nota y necesita. ¿Qué frase presenta una sospecha como un hecho?

**C.** Con estos datos, escribí el **próximo paso**, el **responsable** y la **revisión** que Bruno tendría que haber puesto: el registro del controlador se borra cada día a las 7:00; copiarlo lleva diez minutos y puede hacerlo quien esté de turno; Fabio llega a las 9:00.

**Para retomar:** guardá las tres respuestas antes de abrir la solución.
