# Una regla, cuarenta alertas y treinta casos puestos

La práctica suma 190 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés las cuentas en papel y usás las [salidas guardadas](https://github.com/pathsto/ciberseguridad/tree/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado) de la ronda 16, que se leen en el navegador. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos del laboratorio: ninguno mira tu red, y nada usa la red después de bajarlo.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Las dos definiciones (25 min)

1. Leé en inglés «Alerting Considerations», en el [capítulo 5 de The Site Reliability Workbook](https://sre.google/workbook/alerting-on-slos/). Son cuatro definiciones cortas; alcanza con las dos primeras, *Precision* y *Recall*. Copiá de cada una la parte que dice **por qué número se divide**.
2. Primero hacé la cuenta del paso 3. Después leé en español la introducción y «Concepto» en [Precisión y exhaustividad](https://es.wikipedia.org/w/index.php?title=Precisi%C3%B3n_y_exhaustividad&oldid=165808233), de Wikipedia. Habla de buscar documentos. Hacé la traducción: ¿qué es una alerta?, ¿qué es un problema?
3. La página da un ejemplo: un buscador devuelve 30 páginas, 20 son relevantes y deja 40 relevantes afuera. Calculá la precisión y la sensibilidad antes de abrir la página: la introducción da las dos.
4. Al final de «Exhaustividad», la página dice que, si esa medida da 1, «no se tendrá ni ruido, ni silencio informativo». Ruido es lo que se recuperó sin ser relevante; silencio, lo relevante que no se recuperó. **Una de las dos partes es falsa.** Encontrá cuál con una regla de detección muy simple que tenga sensibilidad 1.

**Para retomar:** guardá las dos frases copiadas, las cuentas y tu contraejemplo.

## 2. Del ensayo a un día común (30 min)

**Caso ficticio.** Una cadena de viveros ensayó una regla con 100 eventos con problema y 100 normales. Avisó en 90 de los primeros y en 2 de los otros: 90 de sus 92 avisos son ciertos. Ahora va a mirar un día con **20.000 eventos y 4 problemas**.

1. **Predecí** dos números: cuántas alertas va a dar ese día y cuántas de cada 100 van a ser ciertas.
2. Hacé la cuenta en papel, en este orden: problemas con aviso, eventos normales, normales con aviso, total y precisión.
3. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/07-medir-una-deteccion
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
4. Abrí `trabajo/cuenta.py` con un editor de texto y completá los tres renglones marcados. `avisa_problema` es la sensibilidad, de 0 a 1, y `avisa_normal`, la parte de los normales en que avisa. Corré el programa:

   ```sh
   python3 trabajo/cuenta.py
   ```

   La primera fila es el ensayo: si no da 92 alertas y 90 útiles, revisá tus renglones antes de seguir.
5. Completá la parte 2 de `trabajo/respuestas.txt` y comprobá:

   ```sh
   bash check.sh dia
   ```

6. Escribí una frase para quien decide si se usa la regla, sin decir «98 %» sin aclarar de dónde sale. ¿Qué tendrías que averiguar del vivero para que la cuenta valga?

**Para retomar:** guardá tu predicción, la cuenta y la frase.

## 3. El criterio, antes del sorteo (30 min)

**Caso ficticio.** La Biblioteca Rodante Amancay lleva libros en un camión. Trabajan Irene Paz, Tomás Luna y Rocío Vera, con las cuentas `irene`, `tomas` y `rocio`. Hay además una cuenta compartida, `mostrador`; el servicio de copias, `copias`; y un agente de IA, `asistente-catalogo`, que corrige fichas a pedido de alguien.

Una regla avisa cuando alguien cambia la base **con la biblioteca cerrada**. De día no mira, porque de día cambiar la base es parte del trabajo. En cuatro semanas dio 400 alertas.

1. Leé `regla.sql` y corré la regla:

   ```sh
   cat regla.sql
   python3 consultar.py regla.sql
   ```

   `actor` es la cuenta que hizo el cambio y `en_nombre_de`, quién se lo pidió al agente. `repite` está vacío, salvo en una línea que llegó dos veces: la copia no cuenta. `hora_llegada` es cuándo llegó el registro, que puede ser bastante después de `hora`, cuándo pasó. Anotá cuántas filas da y, con tus palabras, qué cinco cosas pide la regla.
2. ¿Cuántos cambios hubo en total? Escribí la consulta que los cuenta, sin las copias, y correla con `python3 consultar.py "SELECT ..."`. ¿Qué parte de los cambios dio una alerta?
3. La biblioteca anota en `tareas` el trabajo previsto con el local cerrado. Esta es su regla de trabajo:
   - Un cambio está autorizado si hay **una** tarea que nombra esa cuenta y ese equipo, cubre esa hora y se anotó **antes** del cambio.
   - La hora «desde» entra y la hora «hasta» no.
   - Una tarea vale para la cuenta que nombra. La de una persona no cubre al agente, aunque trabaje a su pedido.
   - Con `mostrador` no se sabe quién fue. Para esta pregunta alcanza con que la tarea nombre a `mostrador`.

   Una alerta es **útil** si el cambio no estaba autorizado.
4. Escribí tu criterio en `trabajo/criterio.txt`: qué hace útil a una alerta, qué tiene que cumplirse para que no lo sea, y qué hacés en el borde y ante una duda.
5. **Probá el criterio** con estas cinco alertas inventadas, de la noche del 10 al 11 de noviembre, en UTC. Decidí `util` o `no` con lo que escribiste, no con lo que recordás:

   | | Hora | Cuenta | Equipo |
   | --- | --- | --- | --- |
   | 1 | 11-11 01:00:00 | `tomas` | `puesto-2` |
   | 2 | 11-11 01:00:00 | `asistente-catalogo`, a pedido de `irene` | `catalogo` |
   | 3 | 11-11 02:40:15 | `rocio` | `puesto-1` |
   | 4 | 11-11 03:20:41 | `asistente-catalogo`, a pedido de `irene` | `catalogo` |
   | 5 | 11-11 08:30:07 | `mostrador` | `catalogo` |

   | Cuenta | Equipo | Desde | Hasta | Anotada |
   | --- | --- | --- | --- | --- |
   | `tomas` | `puesto-2` | 11-10 23:00 | 11-11 01:00 | 11-10 15:02 |
   | `asistente-catalogo` | `catalogo` | 11-11 01:00 | 11-11 03:00 | 11-10 16:20 |
   | `rocio` | `puesto-1` | 11-11 02:00 | 11-11 04:00 | 11-11 13:05 |
   | `irene` | `catalogo` | 11-11 02:00 | 11-11 04:00 | 11-10 17:11 |
   | `mostrador` | `puesto-1` | 11-11 08:00 | 11-11 10:00 | 11-10 14:30 |
   | `mostrador` | `catalogo` | 11-11 08:00 | 11-11 09:00 | 11-10 18:47 |

   Anotá las decisiones en `trabajo/respuestas.txt` y comprobá:

   ```sh
   bash check.sh prueba
   ```

   Si una no coincide, corregí primero el criterio y después la respuesta.

Sin Linux ni macOS: leé [regla.sql](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/regla.sql) en el navegador y usá 400 alertas y 5.600 cambios.

**Para retomar:** guardá `criterio.txt` y `respuestas.txt`. Este es un buen lugar para cortar.

## 4. Cuarenta alertas (45 min)

1. **Predecí** cuántas de las 40 van a ser útiles, y escribilo en `prediccion_muestra`.
2. Sorteá. El programa no te deja si falta el criterio, y sortea una sola vez:

   ```sh
   python3 muestra.py sortear
   ```

   Guarda el número del sorteo en `trabajo/sorteo.txt`, para que cualquiera pueda repetirlo. ¿Por qué no conviene sortear hasta que salga una muestra «linda»?
3. Mirá cada alerta con las tareas anotadas de esa noche. Podés verlas todas o de a una:

   ```sh
   python3 muestra.py ver | less
   python3 muestra.py ver A017
   ```

   En `less`, la barra espaciadora avanza y `q` sale.
4. Decidí las 40 en `trabajo/muestra.csv`: `util`, `no` o `duda`, y en dos o tres palabras por qué. Va así:

   ```text
   A017,util,tarea de otro equipo
   ```

   Si cambiás el criterio a mitad de camino, volvé a decidir todas y anotalo.
5. Contá las útiles y calculá el rango. Este ejemplo es el del taller de la lectura, con 6 útiles en 30 sorteadas de 300:

   ```text
   $ python3 rango.py 6 30 300
   ```

   Con dudas, corré el programa dos veces: con las útiles solas y sumándoles las dudas. Tu rango va del número más bajo al más alto.
6. Escribí el rango en `respuestas.txt` y comprobá:

   ```sh
   bash check.sh muestra
   ```

   Revisa que estén las 40 y que el rango salga de tu muestra. **No dice si decidiste bien:** eso se ve en la parte 6.
7. Escribí dos frases para la biblioteca: qué parte de las alertas sirve, con su rango, y qué quiere decir el 95 %.

Sin Linux ni macOS: las 40 alertas de la ronda 16 están en [fichas.txt](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado/fichas.txt). Para el rango usá esta tabla, para 40 sorteadas de 400:

| Útiles | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rango en las 400 | 18 a 104 | 25 a 116 | 31 a 128 | 39 a 139 | 46 a 150 | 53 a 161 | 61 a 172 |

En este laboratorio, el criterio también se podría escribir en SQL y correr sobre las 400. En el trabajo, decidir suele pedir llamar a alguien o abrir otro registro, y por eso se aprende a hacerlo con una muestra.

**Para retomar:** guardá `muestra.csv`, el rango y las dos frases.

## 5. Lo que se escapa (20 min)

La biblioteca puso 30 cambios de prueba con el local cerrado, en noches, equipos y cuentas distintas, y sin una tarea que los cubriera. Entraron por el mismo camino que los registros de verdad.

1. **Predecí** cuántos de los 30 se le escapan a la regla. Escribilo en `prediccion_puestos`.
2. Corré la regla sobre los casos puestos y contá:

   ```sh
   python3 consultar.py regla.sql ensayo
   ```

3. ¿Hasta qué porcentaje podría escaparse, con ese resultado? Calculalo con la regla del tres, anotalo en `tope`, escribí cuántos avisaron en `puestos_avisados` y comprobá:

   ```sh
   bash check.sh puestos
   ```

4. Mirá la lista de los 30 y escribí **qué tienen en común**. Después releé `regla.sql`, línea por línea, y anotá dos clases de cambio sin permiso que la regla podría no ver. Para cada una: ¿estaba entre los 30 puestos?, ¿el tope dice algo sobre ella?
5. Alguien propone sortear 40 de los cambios que **no** avisaron y revisarlos. Con los 5.600 cambios de la ronda 16, o con los tuyos, ¿qué sabrías si salieran 0 problemas?

Sin Linux ni macOS: [puestos.txt](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado/puestos.txt).

**Para retomar:** guardá el tope y tus dos clases de cambio.

## 6. Abrir la lista (20 min)

Quien armó los datos sabe qué cambios no estaban autorizados. Una vez que la abrís, ya no podés predecir.

1. **Predecí:** ¿tu rango va a contener el valor real? ¿El porcentaje que se escapó de noche va a estar por debajo de tu tope? ¿Y la sensibilidad de todo el mes?
2. Abrila:

   ```sh
   bash check.sh abrir
   ```

3. **Primera estimación: lo que sirve.** Compará tu rango con la cantidad real. Si no la contiene, buscá la causa: ¿decidiste mal algunas, o te tocó uno de esos sorteos que quedan afuera aunque se haga todo bien?
4. Para cada decisión distinta, releé la ficha con `python3 muestra.py ver` y anotá qué parte del criterio faltaba o no miraste.
5. **Segunda estimación: lo que se escapa.** Compará tu tope con lo que se escapó de noche y con lo que se escapó en todo el mes. ¿Por qué el tope vale para uno y no para el otro?
6. Reescribí la medición de la regla con las cinco cosas de la lectura 3: qué, sobre cuántos, de dónde, con qué rango y qué no se midió. Escribila con lo que sabías **antes** de abrir la lista: en el trabajo no hay lista.

Sin Linux ni macOS: [final.txt](https://github.com/pathsto/ciberseguridad/blob/main/tramos/deteccion/labs/07-medir-una-deteccion/guardado/final.txt).

**Para retomar:** guardá la salida y tu medición.

## 7. Los kayaks (20 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Podés usar una calculadora. Caso ficticio.

Una cooperativa que alquila kayaks tiene una regla que avisa cuando alguien exporta la lista de clientes y parece no tener permiso. La regla no cambió en todo este tiempo. Esto es todo lo que se midió:

- **A. Un ensayo.** 50 exportaciones sin permiso y 50 normales, todas desde las computadoras de la oficina. Avisó en 48 de las primeras y en 4 de las otras.
- **B. Octubre.** Hubo 3.000 exportaciones y 265 avisos, uno por exportación. Con un criterio escrito antes, sortearon 60 de los 265 y encontraron 6 útiles. El rango del 95 % va de 12 a 51 útiles en los 265. Los otros 205 avisos no se revisaron.
- **C. Lo demás.** Nadie revisó las 2.735 exportaciones que no avisaron. En octubre también se exportó desde teléfonos, y con teléfonos no se hizo ningún ensayo.

Este es el informe que te pasan:

1. «En el ensayo, 48 de los 52 avisos eran ciertos.»
2. «En octubre, cerca de 9 de cada 10 avisos fueron útiles, igual que en el ensayo.»
3. «En el ensayo, la sensibilidad fue del 96 %.»
4. «Desde la oficina, la regla ve todas las exportaciones sin permiso.»
5. «En octubre hubo como mucho 51 exportaciones sin permiso.»
6. «Desde un teléfono, la regla detecta tan bien como desde la oficina.»
7. «Si en noviembre hay la mitad de exportaciones sin permiso, y ni las normales ni la regla cambian, lo esperable es que una parte menor de los avisos sea útil.»

Entregá:

- un dictamen de cada punto, y con qué dato: **se sostiene** si los datos lo muestran o se calcula con ellos, **está equivocado** si un dato lo contradice, y **falta evidencia** si nada de lo medido lo muestra ni lo contradice;
- el punto 4, reescrito para que se sostenga;
- para el punto 6, qué harías para medirlo y con cuántos casos.

**Para retomar:** guardá tu dictamen antes de abrir la solución.
