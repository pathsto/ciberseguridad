# La semana número 15

La práctica suma 180 minutos en siete partes. Podés cortar al terminar cualquiera. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3, con los casos ya ordenados.

**Ayuda permitida: documentación.** Los textos del tramo, tus apuntes, el README del laboratorio y los manuales de SQLite y Python. Sirve para buscar cómo se escribe algo, no para que te den la consulta ni la conclusión. Todo es gratis y sin cuenta.

**Esta vez no hay pasos escritos.** Cada parte dice qué tiene que quedar hecho; qué mirar y con qué consulta lo decidís vos. Antes de cada una, escribí en `trabajo/antes.md` qué esperás ver. Después, qué salió.

Necesitás Linux o macOS, con Bash y Python 3.9 o posterior. En Windows sirve WSL. Si no podés usar una computadora así, seguí las salidas de la solución y anotá «leído», no «ejecutado».

**Si algo falla, no sigas con la parte siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si te trabás más de quince minutos en una parte, escribí qué sabés y qué te falta, y volvé a la lectura del paso.

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en un ómnibus. Trabajan Irene Paz, Tomás Luna y Rocío Vera. Hay una cuenta compartida, `mostrador`; un servicio de copias, `copias`; y un agente de IA que ordena el catálogo, `asistente-catalogo`. Te toca revisar una semana de registros. El README explica las tablas, las reglas de la biblioteca y la ficha de cada regla de detección.

## 1. El recorrido, con el nombre que le da el NIST (15 min)

1. Releé en inglés **DE.AE**, con todas sus partes, en la tabla 3 de la guía [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf): son las páginas 25 y 26 del documento. Las partes son DE.AE-02, 03, 04, 06, 07 y 08; la guía no trae ni 01 ni 05. *CTI* es información sobre amenazas. *SIEM* y *SOAR* son programas que juntan registros y automatizan respuestas. Si la guía no abre, el texto de esas partes, sin las recomendaciones, está en español en el [CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf).
2. Al lado de cada parte, anotá en cuál de los siete pasos de la primera lectura la vas a hacer. Una puede ir en más de un paso.
3. ¿Qué paso tuyo no pide ninguna de esas partes en forma directa? ¿Qué parte **no** vas a poder hacer con esta semana de datos?
4. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; la carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/15-repaso-integrador
   python3 --version
   bash preparar.sh 15
   python3 semana.py consulta "SELECT * FROM esperadas"
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. El 15 es el número de la semana: con el mismo, a todos les sale igual. **No abras los otros programas:** tienen las respuestas.
5. Leé el README entero, sobre todo las fichas de las tres reglas.

**Para retomar:** guardá tu tabla de DE.AE.

## 2. Qué hay y de quién es (35 min)

Tiene que quedar hecho:

- **`trabajo/fuentes.csv`**, con cada tramo de la semana en que una fuente de un equipo no mandó datos. Tené a mano la consulta que lo muestra.
- **`trabajo/unir.sql`**, con la identidad de cada evento que no es señal. Comprobá vos que salgan tantas filas como eventos hay.

Anotá también si alguna fuente llegó tarde, y qué cambia eso.

**Para retomar:** guardá `trabajo/`.

## 3. De las alertas a una cola (25 min)

1. **Antes de ver las alertas**, escribí en `antes.md` tu criterio para ordenar casos.
2. Corré las reglas. Las tres, como vinieron:

   ```sh
   python3 semana.py alertas
   python3 semana.py probar
   ```

3. Tiene que quedar hecho **`trabajo/casos.csv`**: cada alerta en un solo caso, los casos en orden y un motivo por cada lugar. Si tu criterio te da un orden que no te convence, cambiá el criterio, no el lugar, y anotá por qué.

**Para retomar:** guardá `trabajo/`. Este es el mejor lugar para cortar.

## 4. Investigar (30 min)

Empezá por el primero de tu cola. Si lo cerrás como actividad permitida, o si no se puede determinar, seguí con el siguiente, hasta encontrar un **problema real**. Es posible que ya sea el primero.

Para cada caso, escribí dos explicaciones o más antes de consultar, y elegí la consulta que mejor las separa. Mirá qué hizo esa cuenta y esa dirección **antes y después** de la alerta, en todas las fuentes.

Tiene que quedar hecho **`trabajo/cierres.csv`**, con un renglón por cada caso que cerraste. En `citas` del problema real van el evento que muestra qué se hizo con los datos de socios y lo que pasó después.

**Para retomar:** guardá `trabajo/` y tus explicaciones.

## 5. Contarlo (30 min)

Tiene que quedar hecho:

- **`trabajo/linea.csv`**, con el caso del problema real: del primer rastro al último, con las horas corregidas y ordenadas por ellas. Si hubo muchos fallos o muchas lecturas seguidas, alcanza con la primera y la última. Incluí el cierre de la sesión.
- **`trabajo/preguntas.csv`**, con las cuatro preguntas que te hace Irene. Se ven con `python3 semana.py preguntas`.
- **`trabajo/nota.md`**, para quien siga el caso sin haber visto nada. Tiene que decir si se escala y por qué criterio.

Después, una pregunta más por cada renglón de la línea de tiempo: según su ficha, ¿qué regla tenía que avisar por esto? **Una calló.** Escribí cuál, por qué evento y qué parte de la consulta creés que falla. Todavía no la toques.

**Para retomar:** guardá `trabajo/` y tu diagnóstico.

## 6. Comparar con la respuesta (15 min)

1. Mirá primero que los archivos se puedan leer. Esto no dice si están bien:

   ```sh
   bash check.sh forma
   ```

2. **Escribí en cuál de las seis partes confiás menos**, y por qué. Después:

   ```sh
   bash check.sh
   ```

   Compara fuentes, unión, casos, cierres, línea de tiempo y preguntas. Si algo falta, dice qué mirar. Corregí y anotá qué te había hecho equivocar.
3. Pedí la respuesta entera:

   ```sh
   python3 semana.py respuesta
   ```

4. Contestá: ¿qué encontraste? ¿Qué se te escapó? ¿El hueco quedó dicho como hueco, en las preguntas **y en la nota**? ¿Tu diagnóstico de la regla era ese?

**Para retomar:** guardá tus cuatro respuestas.

## 7. Corregir la regla (30 min)

1. Agregá a `trabajo/pruebas.csv` el caso que se escapó, lo más corto que puedas. Mirá los que ya están para ver la forma, y no borres ninguno.
2. **Predecí** qué va a salir y corré las pruebas. El caso nuevo tiene que fallar. Si pasa, no muestra la causa:

   ```sh
   python3 semana.py probar
   ```

3. Corregí la consulta en `trabajo/reglas/`. Cambiá solo lo que contradice la ficha.
4. Corré de nuevo todas las pruebas, y después las reglas sobre la semana. Antes, escribí cuántas alertas nuevas esperás:

   ```sh
   python3 semana.py probar
   python3 semana.py alertas
   ```

5. Comprobá el arreglo con pruebas que no viste:

   ```sh
   bash check.sh regla
   ```

   Se acepta cualquier consulta que cumpla la ficha.
6. Escribí en dos frases qué sabés ahora de esa regla y qué no.

**Para retomar:** cambiale el nombre a la carpeta, con `mv trabajo semana-15`. La vas a necesitar para comparar cuando hagas la otra semana.
