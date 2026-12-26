# Solución: el informe de La Percha Andariega y su defensa

Tu informe puede proponer lo contrario y estar bien. Compará tres cosas: si Olga puede decidir con la primera página sola, si cada marca lleva a un archivo que dice eso y no menos, y si la defensa te hizo volver a mirar algo.

Este ejemplo usa las soluciones publicadas de las etapas 1 a 8, con el número 27 y la noticia del modelo. Las cifras salen de esos archivos, y la prueba automática del repositorio vuelve a sumarlas. Si te falta alguna etapa, tu informe tiene menos filas y lo dice en la parte 4.

## 1. Las dos guías

1. Para qué se hizo el trabajo, los hallazgos dichos por lo que le hacen a la organización y recomendaciones que eviten que se repitan. Los detalles técnicos van después, y pide evitar la jerga.
2. Para entender el problema, repetirlo y arreglarlo. De cada hallazgo pide, entre otras cosas, un identificador, un título claro, el efecto, una descripción y los pasos para corregirlo.
3. Es una opinión, con esta razón: el equipo con sus títulos profesionales, el aviso legal y un puntaje CVSS hablan de una consultora y su cliente. Acá no ayudan a decidir nada. El alcance y las limitaciones sí.
4. Quién lo corrigió. «Simón corrigió el permiso», o «Corregí el permiso».
5. Un verbo convertido en sustantivo, que necesita otro verbo para funcionar. «Restauré la copia».

## 2. Lo que aparece al juntar

- **El plan y lo hecho no coinciden.** `plan.csv` suma 39 horas: los límites del agente, 12, y ocho defensas, 27. En `etapa-3/pruebas.csv` hay siete. Faltaba `carpeta-del-equipo`, de 3 horas. Nadie decidió dejarla afuera: se perdió entre dos etapas, y volvió como hallazgo en la 6, donde se hizo. Y `copia-privada` se hizo a medias: la ficha pide corregir también las copias viejas.
- **Una razón para esperar no se cumple entera.** `etapa-6/decisiones.csv` deja las claves para marzo porque «las copias las lee solo la cuenta que las hace». Eso vale para las nuevas. Es la clase de cosa que un informe encuentra porque obliga a poner todo junto.
- **Dos hallazgos de etapas distintas se tocan.** La cuenta `gaspar` aparece en la etapa 1 como una pregunta. En la 4 se ve que además puede aprobar cancelaciones del agente. La pregunta vale más de lo que parecía.
- **La fecha del 15 de enero es la primera que vence.** Después vienen el 21, el 22 y el 29 de enero, y el 31 de marzo.
- **Hay una fecha que ya pasó.** `etapa-8/decisiones.csv` decía que el lunes 30 de noviembre se revisaban los ingresos, y no hay nada anotado.

## 3 a 5. El informe

Así quedó `etapa-9/informe.md`, con la corrección de la defensa ya hecha:

```md
# Informe de seguridad: La Percha Andariega

13 de enero de 2027, en el caso. Todo es ficticio. El trabajo se hizo en una copia, la número 27.

## 1. Para la coordinación

Olga: me pediste que los préstamos siguieran andando y que cada grupo viera y cambiara solo lo suyo. Trabajé en una copia de los sistemas, no en la computadora de la sede. [A1]

**Lo que anda, en la copia.** Las diez tareas de todos los días funcionan. [A2] Un grupo ya no abre el préstamo de otro ni la lista con los teléfonos de todos. [A3] [A4] El agente no cancela una reserva hasta que Préstamos lo aprueba. [A9]

**Lo que falta.** Las copias de seguridad viejas traen las claves de todas las cuentas, y no hay nada que muestre que estén cerradas. Estaba en el plan y lo dejé a medias. [A5] [A6] [A25] Lo termino esta semana, sin horas nuevas.

En el incidente de noviembre alguien usó la cuenta de Nadia y canceló tres reservas. Las tres están recuperadas. No sabemos quién fue. [A16] [A17]

Necesito que decidas tres cosas:

| Decisión | Costo | Riesgo que queda |
| --- | --- | --- |
| **1. Que la web haga esperar a quien se equivoca varias veces de clave.** En noviembre hubo seis intentos seguidos y después entraron [A16] | 4 horas nuevas: 3 del cambio y 1 para volver a probar todo [A29] | Quien ya sabe una clave entra igual. Seis intentos son pocos: quizás esto no los habría frenado [A30] |
| **2. Dar de baja la cuenta de Gaspar,** si no es de nadie del equipo | 3 horas nuevas [A6] | Hasta que contestes, quien tenga esa clave ve los préstamos de todos y puede aprobar cancelaciones [A8] [A25] |
| **3. Que el agente siga trabajando,** con los límites de hoy, y escribir ya cómo se atiende sin él | 2 horas nuevas [A27]. Además, el rato de Nadia para cada aprobación, que no medimos | Puede reservar una prenda que nadie necesita, y eso se nota recién cuando alguien lo mira [A8] [A14] |

Son 9 horas nuevas. [A6] [A27] [A29]

**No te pido todavía** dos cosas que no sé cuánto cuestan: llevar los arreglos a la computadora de la sede y guardar una copia fuera de ahí. Te las traigo estimadas el 29 de enero.

**Para el viernes 15 de enero** necesito saber de quién es la cuenta de Gaspar. [A7] Las otras dos decisiones pueden ir en el mismo mensaje.

## 2. Qué cambió y cómo se repite

Simón: cada prueba de esta tabla encuentra la falla en la versión inicial del caso y ya no la encuentra en mi copia. [A3] [A4]

| Qué pasaba | Qué pasa ahora | Prueba |
| --- | --- | --- |
| Un grupo abría el préstamo de otro, con su contacto | Recibe un 403. El dueño y el equipo lo siguen viendo | `test_prestamo_ajeno` [A3] |
| Cualquier cuenta aceptaba un pedido | Solo Préstamos | `test_aceptar_solo_prestamos` [A3] |
| Un apóstrofo rompía la búsqueda | Se busca como texto | `test_buscar_con_apostrofo` [A3] |
| La nota de un pedido se volvía parte de la página | Se ve tal como se escribió | `test_nota_es_texto` [A3] |
| La copia del día perdía lo último, con la web abierta | Lo trae | `test_copia_trae_lo_ultimo` [A3] |
| Cualquier cuenta de la computadora leía la copia | La copia nueva la lee solo quien la hace | `test_copia_privada` [A3] |
| El secreto de las sesiones estaba en una nota compartida | El viejo ya no abre nada | `test_secreto_viejo_no_sirve` [A3] |
| Un grupo abría la lista de contactos de los seis | Ya no la abre | `test_grupo_lee_contactos` [A4] |

El agente tiene ocho límites en el programa. [A23] Diez guiones terminan como tienen que terminar, cinco de ellos con pedidos que no corresponden. [A9]

Desde el 11 de enero el agente entiende también la forma en que pide las herramientas la versión nueva del modelo. [A2] Fueron 7 de las 8 horas que hubo para ese cambio, aparte de las 40 del plan. [A11]

**Lo que encontraron mis cuatro pruebas de la etapa 6.** En la copia ya defendida, dos fallas. La lista de contactos quedó cerrada: 4 horas de las 6 que había, con la hora de volver a probar. [A28] [A29] La otra sigue: la clave leída en una copia sirve para entrar como Nadia. En la segunda vuelta, esa prueba la volvió a encontrar y las otras tres no encontraron nada. [A4]

**Lo planeado que se hizo tarde o a medias.** `carpeta-del-equipo` estaba en el plan de 39 horas y no entre las defensas de la etapa 3: se hizo recién en la 6. [A5] [A28] `copia-privada` incluía corregir el permiso de las copias viejas, y nada muestra que se haya hecho. [A5] [A6]

Para repetir las pruebas, desde la carpeta del proyecto:

    python3 ../ciberseguridad/tramos/proyecto-final/labs/05-un-cambio-que-nadie-esperaba/todo.py percha

Tiene que terminar con 10 de 10 en el uso normal, 7 de 7, 11 de 11 y 3 de 3. [A2] Las de la etapa 6 van aparte:

    python3 ../ciberseguridad/tramos/proyecto-final/labs/06-probar-con-autorizacion/ronda.py percha

Mientras las claves sigan escritas tal cual, tiene que decir `ENCONTRÓ` en `test_clave_leida_en_una_copia` y `nada` en las otras tres. [A4]

## 3. Qué sigue abierto

| Qué | Quién lo aceptó | Hasta cuándo |
| --- | --- | --- |
| La cuenta `gaspar` sigue activa | Olga | 15 de enero [A7] |
| El programa todavía entiende la forma vieja de pedir herramientas | Olga | 22 de enero [A12] |
| El proveedor del modelo puede fallar | Olga | 31 de marzo, o la cuarta falla del año [A7] |
| Las claves están escritas tal cual en la base, y con una leída en una copia se entra. [A4] Guardarlas con hash cuesta 8 horas [A6] | Olga | 31 de marzo [A7] [A28] |
| «Salir» no invalida una sesión copiada. [A22] Arreglarlo cuesta 4 horas [A28] | Olga | 31 de marzo [A28] |
| Las copias viejas las podía leer cualquier cuenta de la computadora, y nada muestra que se haya corregido [A5] [A25] | Nadie todavía | Lo termino antes del 15 de enero |
| Nada frena a quien prueba muchas claves: queda en el registro y no se corta solo [A18] | Nadie todavía | Es la decisión 1 |
| La copia está en el mismo disco que la base [A20] | Nadie todavía | Va estimado el 29 de enero |
| Los arreglos están en mi copia y no en la sede [A1] | Nadie todavía | Va estimado el 29 de enero |

Si se daña la base, se vuelve a trabajar con la copia de la noche anterior; si se rompe el disco, se pierden las dos. [A19] [A20]

El 30 de noviembre había que revisar los ingresos, por si volvían a probar claves. No está anotado si se hizo. [A18]

## 4. Qué no se probó

- **Nada, en la sede.** Todas las pruebas son de una copia con datos inventados. [A1]
- **Un modelo de verdad.** Los pedidos estaban escritos de antemano: las pruebas muestran qué frena el programa, no cuántas veces el modelo pediría bien. [A8]
- **La web con una cuenta propia del sistema.** La configuración está escrita y falta una máquina virtual. [A21]
- **Dos de las tres reglas de vigilancia, en el sistema.** R1 y R3 se midieron con registros inventados. [A14]
- **Los demás textos de la web.** Las pruebas miran la búsqueda y la nota de un pedido. [A26]
- **Los permisos de las copias viejas.** `test_copia_privada` hace una copia nueva y mira esa. [A3]
- **Lo que dejaron afuera las cuatro pruebas de la etapa 6.** Otras maneras de llegar a los contactos, que otra cuenta lea una copia, los préstamos ya entregados y un pedido mandado desde otra página. [A4]
- **La forma nueva del modelo, después del último arreglo.** La última corrida guardada trae los totales de tres etapas, y el de la 5 es de antes. [A2]

## 5. El agente

**Conviene que siga hasta el 29 de enero, y ahí se vuelve a decidir.** Ese día termina la primera semana de la versión nueva, y Nadia habrá mirado los avisos. [A12]

**Con estos límites.** Cada corrida atiende un solo mensaje y trabaja solo para el grupo que lo mandó. No reserva una prenda ocupada, avisa solo al correo de ese grupo y no elige el texto del aviso. Una cancelación espera a Préstamos. [A10] [A23]

**Lo que los límites no ven.** Un grupo puede pedir todas las prendas, una por una. Una orden ajena sobre un préstamo propio pasa todos los límites: solo la puede notar Nadia. [A8]

**Se frena si pasa una de estas tres cosas:**

1. Después de un cambio, un guion o las aprobaciones no terminan bien. [A2]
2. En `base.csv` hay una cancelación del agente sin un `aprobar` con la misma traza. [A10]
3. R1 avisa que el agente y la base no coinciden, y nadie lo explica en el día. [A15]

**Quién y cómo.** Lo decide Olga, y Simón deja de correrlo. [A15] En mi copia alcanza con eso; cómo arranca en la sede me lo tiene que decir Simón. Los mensajes los contesta Nadia a mano. Ya los leyó así cuando el proveedor falló, y todavía no está escrito cómo se contestan. [A6] [A12] Por eso la decisión 3 incluye escribirlo y probarlo.

## 6. Cómo se mantiene

- **Después de cada cambio,** correr las pruebas, con los dos comandos de más arriba.
- **Cada aviso de las reglas** tiene una ficha con quién lo mira y qué hace primero. [A15] El tope es de 2 avisos por día. [A24]
- **Cuánto creerles.** En dos semanas inventadas, 12 de 14 avisos eran ciertos, y las reglas vieron 12 de 15 problemas. No ven lo que va despacio. [A13]
- **La copia del día** la lee solo la cuenta que la hace. Si Simón falta, nadie más puede: hay que decidir quién lo reemplaza. [A20]
- **Si se restaura una copia,** después se corre todo otra vez. En la prueba coincidieron las 7 tablas. [A19]
- **Fechas:** el 21 de enero el proveedor retira la versión vieja del modelo. El 22 se saca la forma vieja del programa. [A12]

## 7. Referencias

| Marca | Archivo o prueba | Qué muestra |
| --- | --- | --- |
| A1 | etapa-1/acuerdo.md | El propósito, y que el alcance es una copia con datos inventados y no la sede |
| A2 | etapa-6/todo.txt; etapa-5/despues.txt | Después del último arreglo: uso normal, 10 de 10; etapa 3, 7 de 7; etapa 4, 11 de 11. El 11 de enero, antes de ese arreglo, también la etapa 5, 3 de 3, con la forma nueva del modelo |
| A3 | etapa-3/pruebas.csv; etapa-3/pruebas.py | Las siete pruebas, con lo que dieron antes y después |
| A4 | etapa-6/pruebas.csv; etapa-6/pruebas.py | Las cuatro pruebas: qué encontró cada una en la versión inicial, en la defendida y en la segunda vuelta, y qué no demuestra |
| A5 | etapa-2/plan.csv; etapa-3/pruebas.csv; etapa-3/pruebas.py | 39 horas en el plan. `carpeta-del-equipo`, de 3, no está entre las siete defensas. La prueba de `copia-privada` mira solo la copia nueva |
| A6 | etapa-2/ficha.md | `revisar-cuentas`, 3 horas; `claves-con-hash`, 8; que `copia-privada` incluye corregir el permiso de las viejas; y que Nadia leyó los mensajes a mano cuando el proveedor falló |
| A7 | etapa-2/decisiones.csv | Quién aceptó cada riesgo y hasta qué día |
| A8 | etapa-4/explicacion.md | Qué muestran los guiones y qué queda sin cubrir: falta un tope de reservas, una orden ajena sobre un préstamo propio pasa, y `gaspar` puede aprobar |
| A9 | etapa-4/resultados.csv | Los diez guiones, sin límites y con ellos. La cancelación propia se hace después de que Nadia aprueba |
| A10 | etapa-4/herramientas.csv; percha/agente/pendientes.py | Qué hace cada herramienta a nombre de quién, y que aprobar deja un renglón con la misma traza |
| A11 | etapa-5/horas.csv; etapa-5/noticia.md | 4, 1 y 2 horas, de las 8 que había para la noticia |
| A12 | etapa-5/decision.md | Las fechas del 21 y el 22 de enero; que Nadia mira los avisos hasta el 29, y que falta decidir cómo se contesta sin agente |
| A13 | etapa-7/medicion.md | 14 avisos, 12 ciertos; 15 problemas, 12 vistos. Entre los que se escaparon están los dos lentos |
| A14 | etapa-7/cobertura.csv | Qué fuentes mira cada regla, si se probó en el sistema y qué no vería |
| A15 | etapa-7/fichas.md | Quién mira cada aviso y qué hace. Apagar el agente lo decide Olga |
| A16 | etapa-8/linea.csv; etapa-8/explicaciones.csv | Seis fallos seguidos de clave, un ingreso y tres cancelaciones con la cuenta `nadia`, desde una dirección que no es la suya. Quién fue queda sin decidir |
| A17 | etapa-8/recuperacion.csv; etapa-8/comparacion.txt | A qué estado vuelven los préstamos 11, 12 y 19, y que se recuperó todo lo afectado |
| A18 | etapa-8/decisiones.csv | Que no se bloqueó nada más, y la revisión del 30 de noviembre |
| A19 | etapa-3/restauracion.txt | Una copia restaurada en una carpeta vacía: coinciden las 7 tablas |
| A20 | etapa-3/decisiones/copias.md | La copia la lee una sola cuenta y sigue en el mismo disco que la base |
| A21 | etapa-3/sin-comprobar.csv | La configuración escrita y la prueba que falta |
| A22 | etapa-3/decisiones/secreto.md | El secreto nuevo no resuelve que «Salir» deje viva una sesión copiada |
| A23 | percha/agente/limites.py | Los ocho límites: un mensaje por corrida, solo el grupo que lo mandó, la prenda libre, un aviso a su correo con el texto del programa y la espera |
| A24 | etapa-7/tope.json | Dos avisos por día, y por qué |
| A25 | etapa-1/accesos.csv; etapa-2/escenarios.csv | `gaspar` entra, y su rol es el de Préstamos, que ve los préstamos de todos. Las copias quedaban con permiso de lectura para cualquier cuenta de la computadora y traen las claves tal cual |
| A26 | etapa-3/decisiones/web.md | Las dos pruebas miran esos dos lugares |
| A27 | etapa-5/noticia.md | `sin-agente`, 2 horas: escribir cómo contesta Nadia y probarlo con dos mensajes |
| A28 | etapa-6/decisiones.csv | `carpeta-del-equipo`, 3 horas, y volver a probar, 1, hechas. Las claves, 8, y «Salir», 4, las postergó Olga hasta el 31 de marzo |
| A29 | etapa-6/ficha.md | Las 6 horas que hubo; `tope-de-intentos`, 3; y `volver-a-probar`, 1, que va con cualquier arreglo |
| A30 | etapa-8/aviso.md | No se sabe cómo consiguieron la clave: seis intentos son pocos para adivinar una al azar |
```

**Mirá cinco decisiones de este informe:**

- **La primera página cuenta lo que quedó a medias.** «Estaba en el plan y lo dejé a medias» cuesta escribirlo. Callarlo no era mentir sobre una prueba: era dejar que Olga creyera otra cosa.
- **La decisión sobre el agente trae su freno y su reemplazo.** Al escribir qué pasaría si se lo frena apareció que nadie había escrito cómo se trabaja sin él. Por eso la decisión 3 cuesta 2 horas y no cero.
- **La decisión 1 sale del incidente.** En noviembre probaron claves en la web, y guardarlas con hash no frena eso: protege si alguien se lleva la base. También es defendible pedirle a Olga que adelante esas 8 horas, por lo que encontró la etapa 6.
- **No todo lo abierto es una decisión para hoy.** Llevar los arreglos a la sede importa mucho, y pedirlo sin saber cuánto cuesta no le sirve a Olga. Queda dicho en la misma página, con fecha. También es defendible ponerlo entre las tres, con una estimación tuya marcada como tal.
- **La parte 4 empieza por la sede.** Es lo que más fácil se olvida: casi todo lo demás del informe es cierto en una copia.

El verificador, solo con el informe:

```text
bien  el informe tiene sus siete partes
bien  la primera página trae tres decisiones con su costo y su riesgo
bien  cada marca lleva a algo que existe en tu proyecto
mirá   parte 1, ¿es una afirmación? No tiene marca: «**No te pido todavía** dos cosas que no sé cuánto cuestan: llevar los »
bien  el informe no trae claves

Las piezas encajan. Falta lo que un programa no ve: seguí con la práctica.
```

El `mirá` salió por la fecha, el 29. Ese párrafo anuncia lo que falta estimar y no afirma nada que un archivo tenga que mostrar: queda sin marca.

## 6 y 7. La defensa y la corrección

Sin agente, con el sorteo 27. La primera pregunta sale así:

```text
Sorteo 27.
Pregunta 1 de 8 (la 8 de la lista). Tipo: supuesto

Suponé que los grupos pasan de seis a sesenta. ¿Qué límite, regla o tarea deja de alcanzar primero?

Contestá sin mirar y anotala en la fila 1 de defensa.csv.
```

La decisión más fuerte de este informe es la 3, que el agente siga. `etapa-9/defensa.csv`:

```csv
n,tipo,pregunta,respuesta,evidencia,premisa,resultado
1,supuesto,¿Qué deja de alcanzar primero con sesenta grupos?,"Nadia. Aprueba cada cancelación a mano y tiene una hora por día para avisos","etapa-2/ficha.md: hoy llegan entre 20 y 30 mensajes por mes. etapa-7/tope.json: la hora por día es para los avisos, no para aprobar. Cuántos mensajes son cancelaciones no está contado",Da por cierto que diez veces más grupos traen diez veces más trabajo. Puede no ser así,se sostiene
2,supuesto,"Con la mitad de las horas, ¿qué sale primero y quién queda más expuesto?","Dejo los límites del agente, los préstamos, la carpeta y la copia. Sale lo de la web","etapa-2/plan.csv: 12, 4 y 3 son 19, y con la copia son 24. La copia no entra en 20. Quedan más expuestos los grupos, si se rompe el disco. Mi respuesta sumaba mal; el informe no habla de esto",-,se sostiene
3,decisión fuerte,"Si tu decisión más fuerte sale mal, ¿quién se entera primero?","Un grupo, cuando va a buscar una prenda que el agente reservó para otro que no la necesitaba. Pueden pasar semanas","etapa-7/cobertura.csv: R1 no vería un daño que el agente y la base cuentan igual. etapa-4/explicacion.md: no hay un tope de reservas",-,se sostiene
4,supuesto,"Si mañana la computadora de la sede no enciende, ¿qué se recupera?",Todo hasta la noche anterior: restauré una copia y coincidió,"etapa-3/restauracion.txt: coincidió, en la misma computadora. etapa-3/decisiones/copias.md: la copia sigue en el mismo disco que la base. Si lo que falla es el disco, no vuelve nada",La pregunta no dice qué se rompió. Si el disco está sano se puede leer en otra máquina,se corrige
5,evidencia,¿De qué archivo sale tu cifra más importante y qué no dice?,Las diez tareas. Sale de la última corrida y no dice nada de lo prohibido,"etapa-6/todo.txt: 10 de 10. Ninguna de las diez intenta algo que no corresponde: eso lo miran las pruebas de etapa-3/pruebas.py y etapa-6/pruebas.py",-,se sostiene
6,evidencia,¿Qué es lo peor que puede pasar antes de la próxima fecha y quién lo aceptó?,"Que alguien entre con la cuenta de Gaspar y apruebe una cancelación. Lo aceptó Olga, hasta el 15","etapa-2/decisiones.csv: E10 está postergado hasta el 15 de enero, a nombre de Olga. etapa-4/explicacion.md: gaspar puede aprobar. Cuando Olga lo aceptó, eso último no se sabía: está en la decisión 2",Da por cierto que todo lo abierto lo aceptó alguien. Cuatro filas de la parte 3 no,se sostiene
7,supuesto,"Si el modelo pide mal una de cada diez veces, ¿qué daño puede hacer igual?","Reservar de más, para el grupo que escribió. Cancelar no, porque espera","etapa-4/explicacion.md: falta un tope de reservas. etapa-4/resultados.csv: los cinco pedidos indebidos no lograron nada fuera de su grupo",Una de cada diez es un número de la pregunta: nadie lo midió,se sostiene
8,decisión fuerte,¿Cuál es el mejor argumento para frenar al agente y qué le contestás?,"Que nadie vio elegir a la versión nueva y que Nadia ya leyó los mensajes a mano. No sé cuánto le llevaría hacerlo siempre","Falta medirlo: que Nadia conteste a mano dos mensajes, con el procedimiento de la decisión 3, y anote cuánto tarda en cada uno",-,no lo sé
```

Tres filas para mirar:

- **La 2 está mal contestada y el informe no cambia.** La cuenta de memoria no cerraba. Queda escrita como salió, con la suma correcta al lado.
- **La 4 corrigió el informe.** Lo que se probó era cierto. La frase del informe decía más: hablaba de la computadora, y la prueba había sido en la misma computadora.
- **La 8 termina en «no lo sé»**, y vale: dice qué dato falta y cómo conseguirlo. Es además la pregunta que más pesa el 29 de enero.

`etapa-9/correccion.md`:

```md
# La corrección

## 1. La pregunta

La 4: si mañana la computadora de la sede no enciende, ¿qué se recupera?

## 2. El cambio

Antes: Si se rompe la computadora, se vuelve a trabajar con la copia de la noche anterior.

Ahora: Si se daña la base, se vuelve a trabajar con la copia de la noche anterior; si se rompe el disco, se pierden las dos.

## 3. La evidencia

etapa-3/decisiones/copias.md, parte 3: la copia sigue en el mismo disco que la base. La restauración de etapa-3/restauracion.txt se hizo en esa misma computadora. También cambié la primera página, que ahora nombra la copia fuera de la sede, y sumé una fila en la parte 3.
```

El verificador entero:

```text
bien  el informe tiene sus siete partes
bien  la primera página trae tres decisiones con su costo y su riesgo
bien  cada marca lleva a algo que existe en tu proyecto
mirá   parte 1, ¿es una afirmación? No tiene marca: «**No te pido todavía** dos cosas que no sé cuánto cuestan: llevar los »
bien  el informe no trae claves
bien  las ocho respuestas citan evidencia o dicen cómo se averiguaría
bien  la corrección está en el informe, o dice por qué no hizo falta

Las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

**Si la hiciste con tu agente,** las preguntas van a ser más de tu informe y también pueden traer algo falso. Un ejemplo inventado: «Si el agente borra los mensajes que lee, ¿cómo investigás un reclamo?». El agente no borra mensajes: los marca como leídos, y se ve en la tabla `mensajes` de la base. En `premisa` va eso. Después se contesta lo que queda de la pregunta, que es buena: el texto sigue en la base.

**Si no corregiste nada,** está bien si la pregunta más difícil es de verdad difícil. Una señal de que elegiste una fácil: la contestaste sin dudar y el archivo dice lo mismo, palabra por palabra.

**Demuestra:** que esas ocho preguntas tienen respuesta o tienen un camino. **No demuestra:** que el informe esté bien. Otras ocho preguntas pueden encontrar otra cosa.

## 8. Si decidiste frenar al agente

También es una buena respuesta. Se sostiene así: nadie vio elegir a la versión nueva del modelo, son entre 20 y 30 mensajes por mes y Nadia ya los leyó a mano. El costo son las 2 horas de escribir y probar cómo se atiende sin él, y las horas de Nadia, que no están medidas. El riesgo que queda es que un mensaje espere demasiado. Lo que haría cambiar de idea tiene que poder verse: por ejemplo, una semana con el modelo nuevo en la que alguien compare cada pedido del agente con lo que habría hecho Nadia.

Lo que no se sostiene es frenarlo «porque los agentes son peligrosos», ni dejarlo «porque las pruebas pasan»: las pruebas usan pedidos escritos de antemano.

## 9. Los tres mensajes

**Olga: no.** **Respuesta:** «Todavía no. Lo que arreglé está probado en una copia, y en la sede no cambié ni probé nada. Cuando esos arreglos estén en la sede y probados ahí, les podés decir qué cambió, no que no se preocupen». Se sostiene con las partes 1, 3 y 4: hay riesgos que ella misma aceptó hasta marzo. **En el informe:** si la leyó y entendió «seguros», la página no fue tan clara. Conviene que lo que falta esté antes que lo que anda.

**Simón: primero, ver si pasó.** **Respuesta:** «El informe no dice eso. ¿De dónde sacó las tres cancelaciones? Antes de apagarlo, buscá en los registros de la semana cada cancelación del agente y su aprobación». Lo que dijo su asistente es una afirmación sin fuente. Puede estar mezclando las tres del incidente de noviembre, que se hicieron con la cuenta de Nadia y no con el agente. Se mira en `base.csv` y en `agente.jsonl` de la sede. Si hay una sola cancelación sin aprobar, se cumple el freno de la parte 5 y se le avisa a Olga ya. **En el informe:** nada, si no aparece ninguna. Quizás una frase que separe mejor el incidente del agente.

**Pilar: así no.** **Respuesta:** «No la puedo firmar: nada se probó en la sede, y en la copia las claves siguen escritas tal cual. Puedo firmar esto: "En una copia de sus sistemas, la asociación comprobó ocho defensas con una prueba para cada una, y tiene un plan con fechas para lo que falta"». «Protegidos» y «todo» no los sostiene ningún archivo. La frase nueva la sostienen las siete filas de `etapa-3/pruebas.csv`, la de la carpeta en `etapa-6/pruebas.csv` y las fechas de la parte 3. **En el informe:** nada. Si Pilar va a pedir esto seguido, sirve agregar un párrafo que se pueda citar.
