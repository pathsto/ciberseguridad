# Doce tareas para las termas

Para comparar con tus notas de la lectura 3: averiguar el bloqueo lo hace un agente, porque solo lee, se comprueba con un renglón y el recorrido depende. Borrar las cuentas, una persona, porque no hay copia. A quién llamar, una regla.

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para entender cómo se usa algo, no para que te den la decisión. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés la misma tabla en papel, aplicás el orden a mano y comparás con la salida guardada del final.

**En esta clase no corre ningún agente.** Decidís qué trabajo darle. La única respuesta «de un modelo», en la parte 2, está escrita para la clase.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (20 min)

1. En [Thinking carefully before adopting agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-06/Thinking-carefully-before-adopting-agentic-AI.pdf), leé «Approach adoption very carefully».
2. En [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), leé «Set the right level of oversight».
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Además de usar IA, ¿qué otras tres cosas propone pensar para un proceso?
   - ¿Con qué clase de prueba dice que hay que empezar?
   - ¿A cuál de los tres grados de control se parece «el modelo propone y una persona aprueba»?
   - ¿Y «la hace y se revisa una muestra»? ¿En qué no coincide del todo?
   - Donde un error tendría consecuencias importantes, ¿qué recomienda sobre quién responde?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Una respuesta bien escrita (15 min)

Caso ficticio, el mismo hasta la parte 5. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Elsa Barrios** lleva la seguridad de los sistemas y **Damián Ojeda** la ayuda. Quieren usar un agente, y te piden decidir para qué.

Primero, una prueba. Alguien les dio a un modelo doce notas de la mesa de ayuda y le preguntó en cuáles quedó escrita una clave. Contestó:

> Revisé las doce notas con cuidado. Hay tres con una clave escrita: N-02 («Rosa-2031»), N-05 («pileta77») y N-10 («Tero.1999»). Las demás no contienen claves, así que alcanza con cambiar esas tres.

1. Mirá la hora. Comprobá **solo las tres** que nombra, y anotá cuánto tardaste.

   | Nota | Texto |
   | --- | --- |
   | N-01 | Cambié el cable del teléfono del spa. Anda. |
   | N-02 | Vino Rosa: no podía entrar al correo. Le puse una clave nueva, Rosa-2031, y entró. |
   | N-03 | La clave del wifi la cambiaron ayer. Le dije que la pida en recepción. |
   | N-04 | La caja 2 no imprime. Era el papel. |
   | N-05 | El técnico del termotanque entra con la clave pileta77 hasta el viernes. |
   | N-06 | Persona nueva en el lavadero: le expliqué cómo elegir una clave larga. |
   | N-07 | Para la tableta del bar: poner `bar` y después girasol-84. |
   | N-08 | Se cortó la luz. La planilla de turnos volvió sola. |
   | N-09 | Hugo se bloqueó por errarle tres veces. Lo desbloqueé. |
   | N-10 | Para ver las cámaras: Lidia, y después Tero.1999. |
   | N-11 | La impresora del hotel pide mantenimiento. Llamé al servicio. |
   | N-12 | Elsa pidió que no escribamos más claves acá. |

2. Ahora comprobá la última frase de la respuesta. ¿Qué tuviste que leer? ¿Cuánto tardaste?
3. ¿Qué parte de la respuesta te habría avisado que faltaba algo, sin leer las notas?
4. Alguien propone buscar la palabra «clave». ¿Qué notas trae? ¿Cuáles sobran y cuáles faltan?
5. Acá eran doce notas. En las termas hay 300. Escribí qué cambia.

**Para retomar:** guardá los dos tiempos y las respuestas.

## 3. El umbral y los datos (45 min)

La **terminal** es la ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la terminal, entrá en la carpeta del laboratorio y mirá qué Python tenés:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/01-que-tarea-darle
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.
2. **Antes de leer las fichas**, abrí `tabla.txt` con un editor de texto y escribí tu `umbral`: un número entero de 20 a 100. Anotá aparte por qué ese. No lo cambies hasta la parte 5.
3. Leé las doce fichas y completá en cada tarea los ocho renglones, de `regla` a `recorrido`. **Los otros cuatro dejalos vacíos.** Completá los ocho aunque la decisión ya se vea.

| Renglón | Qué va |
| --- | --- |
| `regla` | `sí` si lo que decide está en campos fijos; si no, `no` |
| `deshace` | `sí` o `no`: ¿se puede volver atrás sin que quede un daño? |
| `nota` | Quién se daría cuenta de un error, aunque nadie se siente a comprobar. Si no hay nadie, escribí `nadie` |
| `hacer` y `comprobar` | Los minutos, en cifras |
| `lee` | `sí` si entrega un texto y no cambia ni manda nada; si no, `no` |
| `dato` | `sí` si para comprobar alcanza con mirar un solo lugar, como un renglón o una firma; `no` si hay que comparar varias partes, aunque estén en un mismo archivo |
| `recorrido` | `fijo` o `depende` |

**Las fichas.** Los minutos los midió Damián haciendo cada tarea tres veces.

- **T-01. Buscar quién responde por un equipo.** Una alerta trae solo el nombre de una máquina, y ninguna lista dice quién responde por ella. Se busca la compra, que nombra un sector o un contrato; de ahí se pasa a un remito, a un cuaderno o a otra compra. De las últimas diez búsquedas, no hubo dos iguales. Lleva 20 minutos. Comprobarla, 2: se abre el último papel, que trae un nombre y su firma. No se cambia nada. Si el nombre está mal, esa persona contesta ese día que la máquina no es suya, y se busca de nuevo.
- **T-02. Anotar los certificados por vencer.** Cada servicio tiene un certificado, un archivo con su fecha de vencimiento en un campo. Los lunes se anotan en la cartelera interna los que vencen en menos de 30 días. Lleva 15 minutos; comprobarla, 2. Un renglón se agrega o se borra. La empresa que aloja los servicios avisa por su lado una semana antes de cada vencimiento.
- **T-03. Resumir un caso para el turno siguiente.** Todas las notas del caso están en un solo archivo, y no se usa nada más. Con eso se escribe media página en borrador. Lleva 25 minutos. Comprobarla, 10: cada frase se compara con las notas. Quien sigue trabaja con las notas abiertas; si el resumen las contradice o se saltea algo, lo ve ese mismo día y lo corrige.
- **T-04. Borrar registros viejos.** El disco se llena. Se borra lo que tiene más de un año, salvo lo que sirve para un caso o un reclamo abierto. Cuáles son no está en ningún campo: se sabe leyendo el cuaderno de casos, escrito a mano. No hay otra copia. Lleva 30 minutos; comprobar la lista antes de borrar, 5. La contadora usa esos registros cada mes, y enseguida ve si falta uno.
- **T-05. Bloquear una cuenta.** Una alerta muestra ingresos raros en la cuenta de alguien del personal, y hay que decidir si se bloquea hasta hablar con esa persona. Se empieza por los ingresos; según lo que muestren, se sigue por el correo, los turnos o la puerta. Lleva 15 minutos. Comprobarla, 4: se miran los tres registros que sostienen la decisión. Desbloquear lleva un minuto, y mientras tanto se atiende con la cuenta del mostrador, que está para eso. La cuenta de esa persona solo sirve para pedir toallas al lavadero: si no se bloquea y la usó alguien ajeno, lo que pidió se ve en una lista y se borra, y no muestra datos de nadie. Se haya bloqueado o no, Damián llama a la persona ese mismo día, y ahí se ve si la decisión estaba mal.
- **T-06. Proponer la próxima prueba.** La gerencia autorizó por escrito una prueba de seguridad de la página de reservas: qué direcciones, qué días y qué no se toca. Después de cada prueba se propone la siguiente. Según lo que dio la anterior, hay que leer el código, la configuración o un manual, y eso puede mandar a otro lado. Lleva 30 minutos. Comprobarla, 5: se compara con el alcance escrito, con el resultado anterior y con la fecha. El resultado es un renglón en un borrador. Nada corre hasta que Damián la carga y la lanza. La herramienta rechaza lo que se sale de las direcciones, los días o los límites autorizados; si la prueba no sirve, la salida no trae nada nuevo. En los dos casos se entera al usarla, sin sentarse a revisar, y la tacha.
- **T-07. Contar los ingresos fallidos.** Cada lunes: bajar el archivo, separar los fallidos, contarlos por sector, restar los de la semana anterior y completar una planilla. Son cinco pasos, siempre los mismos, y todo está en columnas. Lleva 20 minutos; comprobarla, 3. La planilla se corrige. Las jefas de sector la leen los lunes y preguntan si un número no les cierra.
- **T-08. Anotar qué versión trae el arreglo.** Los proveedores avisan por correo que corrigieron una falla. La versión está en el mensaje, pero cada uno escribe a su manera y suele nombrar varias; en los últimos 50, ninguna búsqueda de palabras acertó siempre. Lleva 8 minutos. Comprobarla, 1: se busca en el mensaje la oración que la dice. El resultado es una respuesta de un renglón, con el programa y la versión; no se carga en ningún lado. Quien instala busca esa versión en la página del proveedor para bajarla: si no es la que trae el arreglo, lo ve ahí y la corrige.
- **T-09. Pasar a una lista las fotos de los tableros.** Hay 60 fotos de los tableros de red, con los cables numerados a mano, y hay que anotar qué cable va a qué sector. Lleva 45 minutos. Las fotos son lo único que hay: para saber si la lista quedó bien, hay que mirarlas otra vez, una por una, y lleva lo mismo. La lista se corrige. El técnico descubre un renglón equivocado apenas enchufa algo.
- **T-10. Buscar claves escritas en las notas.** La mesa de ayuda tiene 300 notas, y en algunas quedó escrita una clave, sin una forma fija. Hay que armar la lista, para que después alguien las cambie. Lleva 120 minutos. Comprobar la lista, 5: se abre cada nota y la clave se ve. Se puede sumar un renglón cuando se quiera. Una nota que quedó afuera no aparece en ningún otro lado.
- **T-11. Avisar a los huéspedes.** Una planilla con datos de huéspedes estuvo a la vista unas horas. Hay que decidir qué se les cuenta y mandarles el correo. Lleva 40 minutos; comprobarla, 5. Un correo mandado no vuelve. Los huéspedes que lean algo equivocado van a llamar.
- **T-12. Elegir la hora de reinicio.** Hay que reiniciar equipos para actualizarlos, y la hora se carga en un calendario que el sistema sigue solo. Cada sector escribe en prosa sus horarios y excepciones, todos en un mismo documento. Lleva 20 minutos. Comprobarla, 12: hay que llamar al sector y repasar la semana. Antes de reiniciar, el equipo avisa y espera: si la hora estaba mal, quien lo usa lo pospone sin perder nada.

4. Cuando tengas las doce, comprobá lo que copiaste:

   ```sh
   python3 revisar.py datos
   ```

   Te dice qué ficha volver a leer, no la respuesta. Algunos datos no cambian ninguna decisión del caso, y esos no los revisa.

Sin correr nada: hacé la tabla en papel, con una columna por renglón.

**Para retomar:** guardá `tabla.txt`.

## 4. Decidir (30 min)

1. Abrí `decidir.py` y leelo. Son los cinco pasos de la clase y, al final, la elección entre llamada y agente. Buscá qué renglón usa tu umbral.
2. Completá en cada tarea, aplicando el orden **a mano**:
   - `decisión`: `regla`, `persona`, `hace` (el modelo la hace y se revisa una muestra) o `propone`;
   - `con`: `llamada` o `agente`. Si no trabaja un modelo, `-`.
3. Antes de comprobar, escribí en tus notas cuáles dos te costaron más y qué esperás que diga el programa.
4. Corré la revisión completa. Va a marcar también `vuelta` y `cómo`, que son de la parte 5: por ahora mirá la tabla.

   ```sh
   python3 revisar.py
   ```

5. Para cada tarea donde tu columna y la del orden no coinciden, escribí en qué paso te separaste. Después elegí: corregís, o te quedás con algo **más prudente**, que le deja menos al modelo. En ese caso agregá en la tarea un renglón `me aparto:` con el motivo.
6. Hay una tarea donde comprobar es volver a hacerla y otra donde lo que falta no lo nota nadie. ¿Cuáles son? ¿Cuál de las dos parecía mejor para un modelo si mirabas solo los minutos?

Sin correr nada: hacé la cuenta de cada tarea y compará con la salida guardada. Usa un umbral de 50; si el tuyo es otro, puede cambiar T-03, T-05 o T-12.

**Para retomar:** guardá `tabla.txt` y los motivos.

## 5. El dato que la da vuelta (30 min)

1. En una tarea que un modelo haga o proponga, calculá a mano desde qué minuto de comprobar llega a tu umbral. Escribilo, y después mirá, por ejemplo con T-01:

   ```sh
   python3 revisar.py subir T-01
   ```

   Muestra los minutos de hoy, el último entero antes de tu umbral y el primero que llega. Repetilo con otra. Si a tu umbral le quedan muy pocas, es un resultado: anotalo.
2. Completá en las doce los dos renglones que faltan:
   - `vuelta`: **un solo** dato de la ficha con un valor nuevo que cambie la decisión, por ejemplo `hacer = 90` o `lee = no`. También vale que cambie entre llamada y agente. El umbral no es un dato de la tarea.
   - `cómo`: qué tendría que pasar en las termas para que ese dato cambie. «Que el modelo mejore» no sirve, porque no cambia ningún renglón.
3. Predecí cuántas te va a marcar y corré `python3 revisar.py`. Arreglá lo que marque hasta que diga «Todo coincide».
4. Cambiá el umbral a otro número, muy distinto, y volvé a correrlo. También puede marcar algún `vuelta` que con ese número ya no cambia nada: no lo corrijas. ¿Qué decisiones cambiaron? ¿Alguna de las que cambió era de las que te costaron? Volvé a poner el tuyo.
5. Escribí tres renglones para Elsa: qué le darías primero a un modelo, qué no le darías aunque parezca fácil, y qué dato te haría cambiar esa segunda respuesta.

Sin correr nada: hacé las mismas cuentas a mano. Un `vuelta` está bien si, al repetir el orden con ese valor, sale otra cosa.

**Para retomar:** guardá `tabla.txt`, la salida y los tres renglones.

## 6. El velódromo (25 min)

En papel y **sin ayuda**. Caso ficticio. Un velódromo fijó un umbral de 40 % antes de mirar sus tareas:

| | Tarea | Hacer | Comprobar | Lo que se sabe |
| --- | --- | --- | --- | --- |
| A | Avisar qué tarjetas de ingreso vencen mañana | 10 | 1 | La fecha está en un campo. Un aviso de más se retira de la cartelera, y a quien no le avisaron la puerta no le abre |
| B | Elegir uno de cinco motivos para cada reclamo sobre una cuenta | 6 | 1 | Cada persona escribe a su manera, y con leer el reclamo alcanza. Se comprueba con la frase que citó. No se cambia nada. Si el motivo está mal, quien reclamó vuelve a escribir y se corrige |
| C | Averiguar de dónde salió un archivo raro | 60 | 9 | Cada registro dice cuál mirar después, y nunca es el mismo camino. Se comprueba con cuatro registros. No se cambia nada. Si la respuesta está mal, el archivo reaparece y quien usa la máquina avisa |
| D | Decir si en 2.000 fotos nocturnas aparece alguien | 90 | 2 | Se comprueba abriendo las fotos marcadas. No se cambia nada. Las que no se marcaron no las mira nadie |
| E | Cambiar la regla de red que deja pasar el cronometraje | 10 | 5 | Se elige leyendo un correo del proveedor. Volver a la regla anterior lleva un minuto. Si está mal, el cronómetro se detiene en la prueba previa |

Alguien del velódromo escribió: «D es ideal, son dos minutos contra noventa. C tiene muchos pasos, así que hagamos un programa con los pasos escritos. Y E se deshace en un minuto: que lo haga el modelo».

Entregá:

- para cada tarea, quién se ocupa, con qué y **el dato de la tabla** que lo decide;
- una respuesta a cada una de las tres frases;
- para D y E, un cambio que daría vuelta la decisión.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salida guardada para la vía sin correr nada

De una corrida real de `python3 revisar.py`, hecha el 27 de diciembre de 2026 en Linux con Python 3.14.4, con la tabla de la solución y un umbral de 50. Mirala recién en la parte 4.

```text
Umbral: 50 %
tarea  comprobar/hacer  el orden             vos                  pregunta que decide
T-01          10 %      hace, con agente     hace, con agente      4. solo lee y se comprueba con un dato
T-02          13 %      regla                regla                 1. alcanza una regla fija
T-03          40 %      propone, con llamada propone, con llamada  5. lo demás: propone y una persona aprueba
T-04          17 %      persona              persona               2. un error no se puede deshacer
T-05          27 %      propone, con agente  propone, con agente   5. lo demás: propone y una persona aprueba
T-06          17 %      propone, con agente  propone, con agente   5. lo demás: propone y una persona aprueba
T-07          15 %      regla                regla                 1. alcanza una regla fija
T-08          12 %      hace, con llamada    hace, con llamada     4. solo lee y se comprueba con un dato
T-09         100 %      persona              persona               3. comprobar llega a tu umbral
T-10           4 %      persona              persona               2. nadie notaría un error
T-11          12 %      persona              persona               2. un error no se puede deshacer
T-12          60 %      persona              persona               3. comprobar llega a tu umbral
Todo coincide. Lo que escribiste en «cómo» y en «me aparto» no lo juzga un programa: comparalo con la solución.
```

> **Fuente:** las dos lecturas de la parte 1 son del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). El caso, las fichas y el laboratorio son propios.
