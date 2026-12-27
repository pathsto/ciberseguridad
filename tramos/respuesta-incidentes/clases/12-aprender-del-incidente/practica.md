# La carpeta que no servía ese día (185 min)

La práctica suma 185 minutos en ocho partes. Podés cortar al terminar cualquiera: todo queda guardado en `trabajo/`. El mejor lugar es después de la 3.

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 8, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior y un editor de texto. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** En la Radio Comunitaria Totoral, Marta Quiroga dirige, Iván Sosa se ocupa de los sistemas y Lucía Ferreyra atiende al público. La radio vende remeras y discos en su tienda por internet. `asistente-tienda` es un agente de IA nuevo que lleva los pedidos: antes de cambiar algo de la tienda pide permiso con un cartel en el teléfono de quien está de turno. No es `asistente-programacion`, el que arma la grilla.

El 31 de octubre de 2027, ese agente pidió permiso para algo que venía de un correo de afuera, y se lo dieron. El 20 de noviembre, un comprador llamó porque su pedido iba a una dirección que no era la suya. El 21, la tienda volvió a vender.

Hoy es 22 de noviembre. Marta te da el expediente, con la línea de tiempo ya resuelta, y la carpeta de papel que la radio tenía preparada para un incidente. Te pide tres cambios, no quince.

- La radio está en UTC−3. **En la línea, todo está en UTC.**
- Lucía había cambiado de teléfono esa semana, y ya no tenía guardado ningún número.
- La carpeta estaba en su lugar y la abrieron. El problema no fue encontrarla.

## 1. Tres textos en inglés (25 min)

1. En [Blameless](https://github.com/PagerDuty/postmortem-docs/blob/master/docs/culture/blameless.md), de PagerDuty, leé los dos primeros párrafos, el que empieza con «Hindsight bias» y el recuadro «Key Takeaways».
2. En [The Art of Asking Questions](https://github.com/etsy/DebriefingFacilitationGuide/blob/master/guide/05-the-art-of-asking-questions.md), de Etsy, leé «Remember to Look for Descriptions, Not Explanations» y la tabla que sigue. Está pensada para una reunión. Acá la vas a usar para leer un expediente.
3. En [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), del NCSC británico, leé «Incident Response (IR) - developing your plan» y «Post incident review and close down». Hay partes que se abren al tocarlas.
4. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según PagerDuty, ¿desde dónde se empieza a contar para evitar el sesgo retrospectivo?
   - Según Etsy, ¿qué hace preguntar «por qué»?
   - Según el NCSC, ¿cuántas formas de contacto y cuántas personas conviene tener anotadas?
   - ¿Qué dos preguntas del NCSC sobre la información te servirían en este caso?

Si una página no abre, seguí con las otras y anotá cuál faltó.

## 2. Cuatro esperas (25 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/12-aprender-del-incidente
   python3 preparar.py
   ls trabajo trabajo/expediente trabajo/carpeta
   ```

   En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. Leé `trabajo/expediente/linea-de-tiempo.csv` entera, una vez, sin anotar nada. Son 19 renglones. Se lee mejor con una planilla, pero no la guardes desde ahí.
3. Abrí `trabajo/informe.txt` con un editor. En `# tiempos`, poné el número del renglón de cada momento:
   - `comienzo`: la primera hora en que la aplicación ajena pudo leer o cambiar los pedidos;
   - `deteccion`: la primera hora en que alguien de la radio supo que algo andaba mal;
   - `declaracion`: cuando alguien dijo que era un incidente y lo dirigió;
   - `freno`: cuando las direcciones dejaron de cambiar;
   - `vuelta`: cuando la tienda volvió a vender.
4. **Antes de hacer las cuentas**, escribí en papel cuál de las cuatro esperas te parece la más larga y en cuál creció más el daño.
5. Calculá las cuatro en papel y anotalas así: `2 d 3 h 15 min`. En `mas_larga` va el nombre de una, por ejemplo `freno_a_vuelta`.
6. Comprobá:

   ```sh
   python3 revisar.py tiempos
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito.
7. En papel: ¿cuántas direcciones se habían cambiado a la hora de la detección? ¿Y cuántas en las tres horas y pico entre la declaración y el freno? El renglón 8 dice a qué ritmo.

## 3. Qué se sabía a esa hora (30 min)

1. Leé `trabajo/expediente/pantallas.txt`. Arriba está lo que se vio esa noche. Abajo, lo que el agente iba a hacer, que en la radio se leyó 20 días después.
2. **Primera decisión:** a las 5:04 UTC del 31 de octubre, las 2:04 de la mañana en la radio, Lucía aprobó el pedido 14. En `# momentos`, completá:
   - `aprobacion_renglones`: los renglones en los que te apoyás. Mirá la columna `hora_se_supo`;
   - `aprobacion_se_sabia` y `aprobacion_no_se_sabia`;
   - `aprobacion_pantalla`: qué mostraba el cartel y qué no. Describilo como si se lo contaras a alguien que no lo ve. No escribas qué tendría que haber hecho Lucía.
3. **Segunda decisión:** a las 16:05 UTC del 20 de noviembre, Iván no pausó al agente ni apagó la tienda. Le escribió a Marta y esperó. Completá los tres campos de `espera`.
4. **Predecí** si te va a marcar algún renglón, y comprobá:

   ```sh
   python3 revisar.py momentos
   ```

   El programa compara horas. No lee si tus frases son justas: eso lo mirás vos.
5. Tapá el pedido 13 con la mano y leé el 14. Después al revés. Escribí en papel en qué se diferencian los dos carteles.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.** Al volver, releé la línea de tiempo y tus tres campos de `espera`.

## 4. Cuatro fallas en la carpeta (20 min)

1. Abrí `contactos.csv`, `decisiones.csv` y `registros.csv`, en `trabajo/carpeta/`. Todavía no cambies nada. `ajustes.csv` va en la parte que sigue.
   - `decisiones.csv` dice quién autoriza cada cosa y quién lo reemplaza.
   - En `registros.csv`, `dias` es cuántos archivos anteriores se conservan, uno por día, además del de hoy.
2. Con la línea de tiempo al lado, encontrá **cuatro fallas**: algo que hizo falta entre el 31 de octubre y el 21 de noviembre, y que la carpeta no dio. Una de ellas no se ve en ninguna fila, porque falta la fila.
3. Anotalas en `trabajo/fallas.csv`, una por renglón:
   - `archivo` y `fila`: dónde está. Si la fila no existe, escribí `no está`;
   - `que_falta`: en una frase;
   - `renglon`: el de la línea de tiempo donde se notó.

   Un texto con comas va entre comillas dobles.
4. En `informe.txt`, completá `dias_sin_registro`: cuántos archivos del registro de la tienda faltan, desde el día del comienzo hasta el primero que hay.
5. Comprobá:

   ```sh
   python3 revisar.py fallas
   ```

## 5. Ocho propuestas (20 min)

1. Leé `trabajo/expediente/propuestas.txt` y `trabajo/carpeta/ajustes.csv`, que dice cómo están configurados hoy la tienda y el agente.
2. **Marcá en papel las tres que más te gustan**, sin pensarlo mucho.
3. Pasá cada una por la línea de tiempo, como en la tercera lectura. En `trabajo/pasadas.csv`, escribí:
   - `renglon`: **el primero** que hubiera dicho otra cosa, o `ninguno`;
   - `que_cambia`: qué hubiera dicho. Si no cambia ninguno, por qué.
4. Comprobá:

   ```sh
   python3 revisar.py propuestas
   ```

5. ¿Cuáles acortan una espera, y cuáles solo dejan ver algo que se perdió? ¿Siguen siendo las tres que marcaste?

## 6. Tres cambios, con su prueba (30 min)

1. Elegí tres. Pueden ser de la lista o tuyas: a las tuyas llamalas `N1`, `N2` o `N3`. Valen si cambian un renglón y se pueden probar en la carpeta.
2. En `trabajo/cambios.csv`, escribí una fila por cada una:
   - `propuesta`, `cambio` y `renglon`;
   - `responsable`: una sola persona de la radio;
   - `fecha`: así, `2027-12-10`, desde hoy;
   - `prueba`: con cuatro partes separadas por barras, como se explica abajo;
   - `que_no_prueba`: qué falta comprobar aunque la prueba pase.
3. La prueba le hace una pregunta a la carpeta: `archivo | fila | columna | condición`. La fila es lo que dice su primera columna. Por ejemplo, estas dos **ya pasan hoy**, así que no te sirven:

   ```text
   registros.csv | agente | dias | >= 90
   decisiones.csv | avisar-a-compradores | reemplazo | tiene lucia
   ```

   Hay seis condiciones: `>= 90`, `<= 5`, `= texto`, `tiene texto`, `no tiene texto` y `tiene algo`, que pide que no esté vacía. Podés preguntar por una fila que todavía no existe. La columna, en cambio, tiene que existir.
4. **Predecí** por qué va a fallar cada una. Todavía no toques la carpeta. Corré:

   ```sh
   python3 revisar.py cambios
   ```

   Las tres tienen que fallar con la carpeta de antes, y el programa te muestra qué encontró. Si falla por otro motivo que el que esperabas, corregí la prueba.
5. Ahora sí, corregí `trabajo/carpeta/` como va a quedar cuando los cambios estén hechos. Hacé dos cosas:
   - **tus tres cambios**;
   - **las cuatro fallas de la parte 4**, si no estaban entre los tres. Los números están en `trabajo/expediente/telefonos.txt`. Si agregás una decisión, completá sus cuatro columnas y ponele un nombre como los otros, con lo que se hace y a quién.
6. Corré las mismas pruebas, sin cambiarlas:

   ```sh
   python3 revisar.py carpeta
   ```

   Ahora tienen que pasar.

El programa lee papeles. Que `registros.csv` diga 90 no hace que la tienda guarde 90 días: alguien tiene que cambiarlo ahí, y volver a mirar. Por eso existe `que_no_prueba`.

## 7. Dos situaciones nuevas (15 min)

1. Cerrá la línea de tiempo. Leé `trabajo/expediente/situaciones.txt`.
2. Contestá **solo con tu carpeta corregida**, en `# situaciones` de `informe.txt`. En `s2_archivo_del_10` va `si` o `no`. Si algo no está en la carpeta, no lo contestes de memoria: corregí la carpeta.
3. Completá `no_se_sabe`: qué pregunta sobre este incidente quedó sin respuesta, y por qué.
4. En `trabajo/bitacora.csv`, anotá al menos dos entradas:
   - una `decision`: los tres cambios, con su motivo y quién vuelve a correr las pruebas;
   - una `pregunta`: lo que queda abierto.

   Las columnas son `numero`, `hora_hecho` (cuándo pasó), `hora_anotado` (cuándo se escribió), `quien`, `tipo`, `que`, `motivo`, `evidencia` (dónde se puede comprobar) y `corrige` (el número de la entrada que corrige, si hay). Las horas van en UTC, así: `2027-11-22T15:00:00Z`.
5. Revisá todo junto:

   ```sh
   python3 revisar.py
   ```

## 8. La guardería de perros (20 min)

En papel y **sin ayuda**. Caso ficticio.

Una guardería de perros tiene un agente, `turnos`, que contesta los correos de las familias. Perla la maneja sola. Las horas están en UTC, y el 6 de agosto de 2027 es viernes.

| | Pasó | Se supo | Qué |
| --- | --- | --- | --- |
| 1 | 3 ago, 10:00 | 3 ago, 10:00 | Una familia pide por correo las vacunas de su perro |
| 2 | 3 ago, 10:05 | 6 ago, 12:20 | El agente le manda la planilla completa: 40 perros, con el teléfono de cada familia |
| 3 | 4 ago, 9:00 | 6 ago, 12:00 | La familia avisa: «Me llegó de más». El aviso cae en una casilla que se lee los viernes |
| 4 | 5 ago, 16:00 | 6 ago, 12:20 | El agente manda la misma planilla a otras dos familias |
| 5 | 6 ago, 12:00 | 6 ago, 12:00 | Perla abre la casilla y lee el aviso |
| 6 | 6 ago, 12:20 | 6 ago, 12:20 | Perla mira el registro del agente y declara el incidente |
| 7 | 6 ago, 12:25 | 6 ago, 12:25 | Perla pausa al agente, como dice su carpeta |
| 8 | 9 ago, 12:00 | 9 ago, 12:00 | El agente vuelve a contestar |

Le proponen cuatro cambios:

- **A.** Un botón para pausar al agente en un segundo.
- **B.** Que los avisos de «me llegó algo de más» lleguen al teléfono de Perla en el momento.
- **C.** Que el agente pueda leer solo el perro de la familia que escribe.
- **D.** Recordarle al agente, en sus instrucciones, que los datos personales son importantes.

1. Decí qué renglón es cada uno de los cinco momentos y calculá las cuatro esperas.
2. Un conocido escribe: «Perla dejó el aviso dos días sin contestar». Escribilo de nuevo, con lo que se sabía el 5 de agosto.
3. Pasá las cuatro propuestas por la tabla. ¿Cuáles cambian otros renglones además del primero? ¿Qué decís de la D?
4. Elegí dos y decí por qué no las otras.
5. Para una de las dos, escribí responsable, fecha, una prueba que hoy falle y qué no prueba. La prueba no puede usar datos de familias de verdad.

Guardá tu respuesta antes de abrir la solución.
