# Un incidente en La Percha Andariega

**Ayuda permitida: documentación** en las partes 1 a 8: los textos de la etapa, las dos fichas, las dos guías enlazadas, la norma de tu país y la documentación de Python y SQLite. No le des los registros a un asistente para que te diga qué pasó: eso es lo que vas a practicar. En la parte 9, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 505 minutos en nueve partes y no entra en una sesión. Los dos mejores lugares para cortar son después de la parte 3, con la línea de tiempo, y después de la 6, antes de recuperar.

El caso es ficticio y los registros son inventados. **La autorización de la ficha vale solo para la carpeta del caso, en tu computadora.** Acá se investiga y se defiende: no hace falta repetir lo que hizo quien entró, ni conectarse a su dirección.

**Qué necesitás de antes.** Tu carpeta `proyecto` de la etapa 1, con Git. La Percha Andariega es una organización ficticia que presta vestuario; tu copia no se toca, porque el incidente se arma en otra carpeta. La norma de la etapa 2 y las reglas de la 7 ayudan, y si no las tenés cada parte dice qué hacer.

## 1. Leer cinco partes de dos guías (40 min)

Las dos están en inglés.

**[SP 800-61r3, del NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf).** En la tabla 3, leé las filas que empiezan con RS.AN, analizar, en las páginas 28 a 30; RS.MI, contener y erradicar, en las 32 y 33; y RC.RP, recuperar, en la 34. Son los números impresos al pie.

1. ¿Qué dos cosas pide guardar RS.AN-06 y RS.AN-07, además de la conclusión? Si nadie va a ir a juicio, ¿los registros juntados siguen siendo evidencia?
2. ¿Qué diferencia hay entre *containment*, RS.MI-01, y *eradication*, RS.MI-02? Poné un ejemplo de cada una en La Percha.
3. ¿Qué pide RC.RP-03 antes de usar una copia? ¿Y RC.RP-05 antes de volver a trabajar?

**[SP 800-86, del NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf).** Leé las secciones 3.3, *Analysis*, y 3.4, *Reporting*, en las páginas 3-6 y 3-7.

4. ¿Con qué dos resultados puede terminar un análisis bien hecho?
5. ¿Qué hay que hacer cuando un hecho tiene dos explicaciones posibles?
6. ¿Por qué el mismo informe no le sirve a Simón y a un grupo de teatro?

**Si algo no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. Guardar la evidencia antes de tocar nada (40 min)

1. Entrá en la carpeta `proyecto`, actualizá el repositorio, guardá en una variable la carpeta del laboratorio y copiá los archivos de la entrega. Si cerrás la terminal, repetí solo el renglón de `LAB`:

   ```sh
   git -C ../ciberseguridad pull
   LAB=../ciberseguridad/tramos/proyecto-final/labs/08-investigar-contener-y-recuperar
   cp -R "$LAB/plantillas/es" etapa-8
   printf 'caso/\nevidencia/\nsin-*/\n' >> .gitignore
   ```

   El último renglón le dice a Git que no guarde esas carpetas: se pueden volver a armar. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

2. Leé `ficha.md`, en la carpeta del laboratorio. Trae las palabras exactas que van en las tablas.

3. Armá el incidente. Con el número 27 vas a ver los mismos datos que la solución. Con otro, el caso cambia:

   ```sh
   python3 "$LAB/armar.py" --numero 27 --destino caso
   ```

   No abras `caso/respuesta.cerrada`, `armar.py` ni `resumen.py`, y no corras `respuesta.py` todavía: tienen la respuesta. Tampoco leas aún `caso/resumen.md`. Conviene que mires los registros antes que la opinión de otro.

4. **Antes de abrir ningún archivo de `caso/percha`**, copiá la carpeta entera y calculá la huella de cada archivo:

   ```sh
   cp -R caso/percha evidencia
   python3 "$LAB/huellas.py" evidencia > etapa-8/huellas.txt
   python3 "$LAB/huellas.py" caso/percha --comparar etapa-8/huellas.txt
   git add .
   git commit -m "Etapa 8: huellas de la evidencia, antes de tocar nada"
   ```

   Una **huella**, o hash, es un número que sale del contenido del archivo. Acá se usa SHA-256. Si el contenido cambia, la huella sale distinta. El tercer comando compara el original con la lista, y tiene que decir que coinciden los 37 archivos. El commit deja anotado cuándo las calculaste.

   En un sistema de verdad la web estaría encendida y escribiendo. Acá está apagada, así que la copia sale completa.

5. **Predicción:** si a un registro le sumás un renglón vacío, ¿cuántas huellas cambian? Probalo en un duplicado, no en `evidencia`:

   ```sh
   cp -R evidencia sin-cuidado
   echo >> sin-cuidado/registros/ingresos.txt
   python3 "$LAB/huellas.py" sin-cuidado --comparar etapa-8/huellas.txt
   ```

6. Desde acá hay dos carpetas con dos usos:
   - **`evidencia/` se lee y no se cambia.** Mirá las bases con `consultar.py`, que trabaja sobre un duplicado. Abrirlas con otro programa puede dejar archivos nuevos al lado.
   - **`caso/percha/` es la que se arregla**, en las partes 6 y 7.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `can't open file`: no estás en `proyecto`, o `LAB` quedó vacía. `echo "$LAB"` muestra su valor.
- `caso ya existe`: ya lo habías armado. Si tocaste algo sin copiarlo antes, sumá `--forzar`, borrá `evidencia` y repetí el paso 4.
- `NO COINCIDE`: algo cambió entre la copia y la comparación. Armá todo de nuevo.
- **No tenés Git.** Volvé a bajar el ZIP del repositorio, seguí sin los comandos de Git y anotá la fecha y la hora en que calculaste las huellas.

**Para retomar:** quedó el commit de las huellas.

## 3. La línea de tiempo (110 min)

1. Antes de buscar lo que pasó, mirá qué fuentes estaban anotando:

   ```sh
   python3 "$LAB/juntar.py" evidencia --horas
   ```

   Si a una le faltan horas, escribí ya esa fila en `etapa-8/linea.csv`, con `no se sabe` y el nombre del archivo. Es más fácil hacerlo ahora que acordarse después.

2. Empezá por lo único que te contaron: hay un reclamo. Leé los mensajes y buscá ese préstamo:

   ```sh
   python3 "$LAB/consultar.py" evidencia/base.db "SELECT id, grupo_id, texto, recibido FROM mensajes"
   python3 "$LAB/consultar.py" evidencia/base.db "SELECT prestamos.id AS prestamo, prestamos.estado, pedidos.id AS pedido, grupos.nombre FROM prestamos JOIN pedidos ON pedidos.id = pedido_id JOIN grupos ON grupos.id = grupo_id"
   ```

   Anotá el número del pedido: no es igual al del préstamo.

3. `juntar.py` pone los cinco registros en orden, y adelante de cada renglón escribe el archivo y el número, como `base.csv:12`. Ese dato es la cita. Buscá quién canceló ese pedido, y cambiá la `N` por su número:

   ```sh
   python3 "$LAB/juntar.py" evidencia --con cancelar --con pedidos/N
   ```

   Vas a ver una traza. Buscá la traza con `--con`: aparece en las otras fuentes, y alguna dice desde qué dirección. Después buscá la dirección, primero en toda la semana. Si son muchos renglones, achicá el rato con `--desde` y `--hasta`, por ejemplo `--desde 2026-11-25T14:00 --hasta 2026-11-25T17:00`, con las horas de tu caso.

   Si el renglón está solo en `base.csv` y en `red.csv`, mirá la hora: puede ser de cuando otra fuente no anotaba.

4. **Predicción:** ¿ese es el único préstamo que se canceló así? Buscá todas las cancelaciones de la semana con `--con cancelar`. Para cada una contestá: ¿con qué cuenta?, ¿desde qué dirección?, ¿alguien la había pedido? Dos cancelaciones pueden dejar casi el mismo renglón y tener motivos distintos.

5. Mirá qué más hizo esa dirección antes de cancelar. ¿Qué páginas abrió? Una de ellas muestra datos de una persona. Y en las horas en las que falta una fuente, ¿qué se ve en las demás?

6. Completá `etapa-8/linea.csv`, en orden. Van al menos ocho filas:

   | Columna | Qué va |
   | --- | --- |
   | `desde`, `hasta` | El momento, en UTC, como `2026-11-25T14:30:05Z` o más corto. Si es uno solo, `hasta` va con `-` |
   | `que_paso` | Qué se ve, sin decir más que el renglón |
   | `fuente` | El archivo y el renglón. Si son varios, separados con `;`. Lo que sale de una tabla, como de qué grupo es un préstamo, se cita con `base.db` |
   | `certeza` | `hecho`, `inferencia` o `no se sabe`, como los explica la ficha |

   Dos filas de ejemplo, de otro caso:

   ```text
   2026-11-10T11:02:14Z,-,Con la cuenta pilar se abre el informe,web.jsonl:31,hecho
   2026-11-10T13:00,2026-11-10T14:59,Quién ingresó: ese registro no tiene ningún renglón,ingresos.txt,no se sabe
   ```

   Si un texto lleva comas, va entre comillas dobles. Escribí lo que pasó antes, durante y después: la actividad que se parece al problema y está permitida también va en la línea.

7. Releé la columna `que_paso`. Donde diga el nombre de una persona, preguntate si el renglón muestra a la persona o a su cuenta.

**Si algo falla:**

- `no such column`: revisá las comillas de la consulta. Los nombres de las tablas están en `evidencia/base.sql`.
- Una búsqueda da cero: probá con menos texto. `--con` distingue mayúsculas de minúsculas.
- El número de renglón no coincide con tu editor: algunos cuentan desde cero. Usá el de `juntar.py`.

**Para retomar:** guardá un commit. Es un buen lugar para cortar.

## 4. Tres explicaciones, y qué las contradice (50 min)

1. Escribí **al menos tres** explicaciones de las cancelaciones que nadie pidió. Que sean distintas de verdad:
   - una en la que alguien usó una cuenta ajena;
   - una sin nadie con mala intención;
   - una en la que lo hizo otra parte del sistema, o en la que se entró por otro camino.

   Para la última, leé `evidencia/web/sesiones.py`: muestra con qué se arma una sesión y qué hace falta para tener una.

2. **Predicción.** Antes de volver a los registros, escribí para cada una qué renglones tendrían que estar si fuera cierta. Va en `esperaba_ver`.

3. Ahora buscá lo que **no** encaja. Completá `etapa-8/explicaciones.csv`:

   | Columna | Qué va |
   | --- | --- |
   | `id` | `E1`, `E2`, `E3`… |
   | `explicacion` | Qué habría pasado, en una frase |
   | `esperaba_ver` | Qué rastro dejaría |
   | `en_contra` | Lo que la contradice, con su renglón. Si no hay nada, decilo |
   | `estado` | `se sostiene`, `contradicha` o `no se puede decidir` |

4. Si dos explicaciones dejan el mismo rastro, los registros no las separan. Escribí qué haría falta: preguntarle a alguien, por ejemplo.

5. **Si hiciste la etapa 7**, corré tus reglas sobre la evidencia:

   ```sh
   python3 "$LAB/../07-vigilar-y-saber-cuando-no-se-ve/vigilar.py" evidencia etapa-7 > etapa-8/mis-reglas.txt
   ```

   Anotá al final del archivo qué vieron y qué no. **Que no vean nada también es un resultado:** dice qué le falta mirar a tu vigilancia. Si no la hiciste, seguí de largo.

**Para retomar:** guardá las explicaciones.

## 5. El resumen del asistente (50 min)

1. Ahora sí, leé `caso/resumen.md`. Tiene un tono muy seguro. Algunas frases son ciertas, otras no, y de otras no se puede saber.

2. Completá `etapa-8/afirmaciones.csv`, una fila por cada frase numerada:

   | Columna | Qué va |
   | --- | --- |
   | `n` | El número de la frase |
   | `veredicto` | `probada`, `contradicha` o `sin sustento` |
   | `evidencia` | El archivo y el renglón. Para `sin sustento` puede ir `-` o lo que miraste |
   | `por_que` | Una frase |

   - Para decir **contradicha** necesitás algo que no pueda ser cierto junto con la frase. Que no aparezca en los registros no alcanza.
   - Si una frase habla de las copias, comprobala con `consultar.py`. Si habla de cómo anda la web, leé el código.
   - Fijate en las palabras chicas: «todas», «nadie», «antes».

3. ¿Alguna frase te hace volver a la línea de tiempo? Corregila y anotá qué cambió.

**Para retomar:** guardá un commit.

## 6. Qué se corta primero (55 min)

1. **Decidí antes de tocar.** Completá `etapa-8/decisiones.csv`, en el orden en que lo harías, con dos filas o más:

   | Columna | Qué va |
   | --- | --- |
   | `orden` | `1`, `2`, `3`… |
   | `que_se_corta` | El acceso o el servicio |
   | `que_frena` | Qué deja de poder hacer quien entró |
   | `que_se_pierde` | A quién le molesta y cuánto. Todo corte tiene un costo |
   | `quien_autoriza` | Según la ficha |
   | `hasta` | Cuándo se levanta o cómo se sabe que ya alcanzó |

   Preguntate con qué se entró, y si queda otra puerta que se abra con lo mismo. Si decidís no cortar algo, también es una decisión.

2. Probá si lo de antes todavía sirve. El comando abre la web de un duplicado en `127.0.0.1` y la cierra. Cambiá `CUENTA` por la que se usó. Si fueron dos, probá con cada una:

   ```sh
   python3 "$LAB/cortar.py" caso/percha probar CUENTA --evidencia evidencia
   ```

3. **Predicción:** después de cambiar solo la clave de esa cuenta, ¿qué va a decir la prueba? Escribilo y hacé tus cortes. Estos son los dos que trae el laboratorio. Después de cada uno, repetí la prueba:

   ```sh
   python3 "$LAB/cortar.py" caso/percha clave CUENTA
   python3 "$LAB/cortar.py" caso/percha secreto
   ```

   El **secreto** es el texto con el que la web firma cada sesión. Si cambia, todas las sesiones abiertas dejan de valer.

4. ¿El secreto viejo está escrito en algún otro lugar? Leelo en `evidencia/web/ajustes.json` y buscá en qué archivos aparece. En Windows, buscalo con tu editor:

   ```sh
   grep -rl "EL SECRETO" evidencia
   ```

   Decidí qué hacer con esa nota y, si hace falta, cambiala a mano en `caso/percha`.

5. Pegá los comandos y sus salidas en `etapa-8/recuperacion.txt`, con la prueba de antes y la de después.

**Si algo falla:**

- `la web de esa copia no arrancó`: mirá si cambiaste algo más en `caso/percha/web`. `evidencia/web` tiene los archivos como estaban.
- La sesión vieja sigue entrando: mirá con qué se firma, en `sesiones.py`.

**Para retomar:** guardá un commit. Es el otro buen lugar para cortar: lo que se usó para entrar ya no sirve.

## 7. Recuperar solo lo que hace falta (65 min)

1. Hay cinco copias en `evidencia/copias`. Las tres de noviembre son de esa semana. Comprobá cada una, por ejemplo:

   ```sh
   python3 "$LAB/consultar.py" evidencia/copias/base-2026-11-25.db
   ```

   Que una copia se abra no alcanza. ¿Es de antes o de después del daño? Consultá en ella los préstamos afectados, con el `SELECT` de la parte 3.

2. **Predicción:** si reemplazaras `base.db` por la copia sana más nueva de antes del daño, ¿qué trabajo de los días siguientes se perdería? Buscá al menos dos cambios en `base.csv`.

3. Escribí en `etapa-8/recuperacion.csv` **solo** lo que hay que volver a su estado:

   | Columna | Qué va |
   | --- | --- |
   | `tabla` | `prestamos` o `pedidos` |
   | `id` | El número en esa tabla |
   | `estado` | El que tenía que tener. La ficha dice cuál va con cuál |
   | `de_donde` | La copia o el renglón que lo muestra |

   Cada préstamo va con su pedido: son dos filas. Si algo no está en ninguna copia sana de antes del daño, buscá en qué registro quedó.

4. Primero, el ensayo. Leé cada renglón y recién después corrélo sin `--ensayo`:

   ```sh
   python3 "$LAB/recuperar.py" caso/percha etapa-8/recuperacion.csv --ensayo
   python3 "$LAB/recuperar.py" caso/percha etapa-8/recuperacion.csv
   ```

   Los cambios quedan anotados en la tabla `cambios`, con la acción `recuperar`. Las cancelaciones también siguen ahí: no se borra lo que pasó.

5. Sumá a `recuperacion.txt` lo que contestaron las copias, el ensayo y la recuperación.

6. Corré el verificador. Va a decir `FALLA` en el aviso, que todavía no escribiste. Al final corre las diez tareas del uso normal, sobre un duplicado:

   ```sh
   sh "$LAB/check.sh" caso evidencia etapa-8
   ```

   Sin `sh`, por ejemplo en Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\08-investigar-contener-y-recuperar\comprobar.py caso evidencia etapa-8`.

**Si algo falla:**

- `NO SIRVE`: esa copia no se puede usar. Anotalo y seguí con otra.
- `No cambié nada`: una fila no se pudo. Van todas juntas o ninguna.
- **Recuperaste algo de más.** En `recuperacion.csv`, poné en esa fila el estado que tenía en la evidencia y corré `recuperar.py` otra vez. La fila queda: muestra que lo corregiste.
- El uso normal no pasa: leé qué tarea falla. No sigas con el aviso hasta que pase.

**Para retomar:** guardá un commit.

## 8. El aviso y la lista (70 min)

1. Completá `etapa-8/aviso.md`, con sus cuatro partes. Usá la norma que elegiste en la etapa 2. Si no la hiciste, buscá en un sitio oficial la norma de datos personales de tu país, y en ella qué dice sobre incidentes: a quién hay que avisar y en cuánto tiempo.
   - **Si tu norma no dice nada sobre avisar**, escribilo. La decisión es tuya igual: ¿a esas personas les sirve enterarse?
   - **Si decidís no avisar a alguien**, la parte 3 lleva la razón, con lo que la sostiene.
   - El texto es para una persona de un grupo de teatro: qué pasó, qué datos suyos se vieron, qué hicieron ustedes, qué puede hacer ella y con quién habla. Sin siglas y sin calmar de más.

   Es un ejercicio y no reemplaza a alguien que conozca la ley. No le mandes el aviso a nadie: las personas del caso no existen.

2. Pasá otra vez el verificador, hasta que no diga `FALLA`.

3. Marcá esta lista solo si podés señalar dónde está:

   - [ ] Los hashes de la evidencia coinciden, y son de antes de tocar nada.
   - [ ] Cada hecho cita su fuente.
   - [ ] Lo que cae en el hueco dice «no se sabe».
   - [ ] La actividad permitida no quedó acusada.
   - [ ] Lo recuperado coincide con lo que esperabas, y el uso normal pasa.

   Si preferís validarla con tu agente, el pedido para copiar está en la descripción del proyecto. Como consigna, en lugar de toda esta práctica, pegale esto y después la ficha de la etapa, tus cinco tablas, `recuperacion.txt`, `aviso.md`, `caso/resumen.md`, los renglones que citás y la salida del verificador:

   ```text
   Validá solo esta lista:
   - Los hashes de la evidencia coinciden y se calcularon antes de tocar nada. Vale la salida del verificador. La fecha la muestra mi historia de Git: si no la pegué, decime qué buscar y no lo cuentes como falta.
   - Cada hecho de la línea de tiempo cita un renglón o un archivo, y no dice más de lo que ahí se ve. Un nombre de cuenta no prueba qué persona fue.
   - Las horas en las que una fuente no anotó dicen «no se sabe». Lo que otra fuente sí muestra en esas horas puede ser un hecho.
   - La actividad permitida que se parece al problema está explicada con lo que la justifica, y no figura como parte del incidente ni entre lo recuperado. Una fila que la deja cancelada, para corregir un error, vale.
   - Hay tres explicaciones o más, y para cada una está escrito qué la contradice, o que no encontré nada. Vale terminar con una que se sostiene, con dos que no se pueden separar o con ninguna segura, si está dicho qué falta para decidir.
   - Cada afirmación del resumen tiene su veredicto según las definiciones de la ficha, y las probadas y las contradichas citan evidencia. No me digas cuáles son las correctas: decime si lo que cito muestra lo que digo.
   - Las decisiones dicen qué frena cada corte, qué se pierde y quién autoriza. Hay una prueba de antes y otra de después. Otro orden también vale si está explicado.
   - Lo recuperado es solo lo afectado, dice de dónde salió cada estado y el uso normal pasa.
   - El aviso nombra la norma con su enlace, dice a quién se avisa y a quién no y por qué, y separa lo que se sabe de lo que no. No avisar también vale si la razón se apoya en la norma y en la evidencia.
   No opines sobre si entendí bien el caso: eso lo comparo después con la respuesta cerrada.
   ```

4. Guardá todo **antes de abrir la respuesta**:

   ```sh
   git add .
   git commit -m "Etapa 8: investigar, contener y recuperar"
   ```

5. Recién entonces, comparala:

   ```sh
   python3 "$LAB/respuesta.py" caso etapa-8 > etapa-8/comparacion.txt
   ```

   Leé `comparacion.txt`. Donde diga `mirá`, volvé primero al renglón que lo explica. Si corregís algo, hacelo en otro commit y escribí al final del archivo qué te había hecho creer lo anterior.

   La respuesta sabe cosas que los registros no muestran, porque la escribió quien armó el caso. Si algo está ahí y vos pusiste «no se sabe», fijate si había un renglón que lo mostrara. Si no lo había, tu respuesta es la buena.

   Al terminar, guardá también eso:

   ```sh
   git add .
   git commit -m "Etapa 8: comparación con la respuesta"
   ```

**Para retomar:** quedó guardada la entrega. Falta la parte 9.

## 9. Sin ayuda: tres mensajes de un viernes (25 min)

En papel. Caso ficticio, otro incidente, un mes después:

> **De Simón, 10:20.** «Entraron con la cuenta de Pilar. Para no perder tiempo ya le cambié la clave y borré la carpeta de registros, que estaba llena de basura del que entró. ¿Ahora qué miro?».

> **De Teo, 12:40.** «Encontré la copia de anoche. La pongo entera y listo: recuperamos todo de una».

> **De Olga, 16:05.** «El registro de la web estuvo apagado de 2 a 6. En ese rato no hay nada, así que pongo en el aviso que no vieron los teléfonos de nadie. ¿Está bien?».

Para cada uno entregá:

- qué contestás, en dos o tres frases;
- qué se puede afirmar y qué no, y con qué lo mirarías;
- qué se hace primero y qué se pierde al hacerlo.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Para profundizar: leer sin ejecutar

Optativa, si hiciste la clase Malware. El incidente se resuelve sin esto, y no suma a los 505 minutos.

En `para-profundizar/encontrado.txt`, dentro del laboratorio, hay un texto que imita un programa sospechoso. Está escrito en un lenguaje inventado: ninguna computadora lo puede ejecutar. Leelo y escribí, en `etapa-8/encontrado.md`:

1. qué haría, renglón por renglón, en una frase cada uno;
2. qué rastro dejaría en los cinco registros, en la carpeta y en las huellas, y qué parte no dejaría ninguno;
3. qué no se puede saber leyéndolo.

La regla que se practica es una sola: **un archivo sospechoso se lee como texto y no se abre para ver qué hace.** Este es inerte. Con uno de verdad, también se trabaja en una copia y en una máquina aparte.
