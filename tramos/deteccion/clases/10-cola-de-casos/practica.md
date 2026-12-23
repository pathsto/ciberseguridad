# Sesenta alertas y cinco lugares

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den la respuesta. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Linux o macOS, con Bash y Python 3.9 o posterior. En Windows sirve WSL, el Linux que se instala dentro de Windows. No se instala nada más. Si no podés usar una computadora así, abrí `datos/alertas.csv` en el repo, hacé las partes 2, 3 y 7 en papel y seguí las salidas de la solución; anotá «leído», no «ejecutado».

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Caso ficticio.** Es el jueves 19 de noviembre de 2026, a las 17:00 UTC. A la Biblioteca Rodante Amancay, que presta libros en una sede y en un ómnibus, le llegaron 60 alertas en el día. Trabajan Irene Paz, Tomás Luna y Rocío Vera, con las cuentas `irene`, `tomas` y `rocio`. Comparten la cuenta `mostrador`. Además hay un servicio que copia los datos, `copias`, y un agente de IA que ordena el catálogo, `asistente-catalogo`. Hoy hay tiempo para mirar **cinco casos**.

A cada alerta ya se le sumó su contexto: quién actuó, la importancia del equipo según el inventario y si un trabajo previsto la explica. Lo que no se sabe quedó vacío.

## 1. Conseguir los archivos y leer la guía (25 min)

1. Si no tenés el laboratorio: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; en ese caso la carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/10-cola-de-casos
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir. **No abras `revisar.py` hasta terminar la parte 4:** trae resuelta la regla que junta alertas.
2. Leé en inglés RS.MA, RS.MA-02 y RS.MA-03 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST. Son tres filas de una tabla, en las páginas 26 a 28 según el número impreso. Habla de incidentes, o sea, de problemas ya confirmados. Acá se usa la misma idea un paso antes, con casos que todavía no se sabe si lo son. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Por qué no se atiende por orden de llegada?
   - ¿Qué ejemplos de factores da RS.MA para evaluar el riesgo?
   - En RS.MA-02, ¿qué se hace primero con un reporte nuevo, y qué se estima después?
   - ¿Con qué cuatro cosas propone RS.MA-03 decidir qué tan rápido responder?
3. Mirá con qué contás, y leé en el README qué quiere decir cada columna:

   ```sh
   cat datos/equipos.csv datos/calendario.csv
   ```

**Para retomar:** guardá tus respuestas y la carpeta `trabajo/`.

## 2. Quince alertas, a mano (30 min)

1. Mirá las primeras quince:

   ```sh
   python3 ver.py alertas 15
   ```

   Están en orden de llegada. Fijate en la hora: una alerta puede llegar después que otra más nueva.
2. Juntalas en casos, en papel. Dos van juntas si tienen **la misma identidad conocida, el mismo equipo y hasta 30 minutos desde la anterior de ese caso**. Los 30 justos entran. Conviene ordenar primero por hora.
3. Pasalas a `trabajo/mano.csv`. Después de cada coma va el nombre que le quieras poner al caso:

   ```sh
   nano trabajo/mano.csv
   ```

   En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale.
4. Anotá cuántos casos te dieron y en qué dos alertas dudaste. Después:

   ```sh
   bash check.sh mano
   ```

   Si algo no coincide con la regla, dice qué alerta revisar, no dónde va.
5. La regla separa dos casos de `irene` que pasaron en la misma hora. ¿Convendría que quien lee uno sepa del otro? ¿Por qué no alcanza con eso para hacer un solo caso?

**Para retomar:** guardá `mano.csv` y tus respuestas.

## 3. Qué falla con la dirección sola (15 min)

1. Con las mismas quince, escribí qué grupos saldrían si usaras solo la columna `origen` y el mismo plazo.
2. Compará con el programa, que lo hace con las sesenta:

   ```sh
   python3 ver.py ip
   ```

3. Buscá en la salida, entre las 08:00 y las 09:00:
   - un grupo que junta asuntos distintos. ¿Cuántos casos tuyos hay adentro? ¿Qué se podría creer, equivocadamente, de `irene`?
   - un caso tuyo que quedó partido en dos grupos. ¿Qué cambió entre una alerta y la otra?
4. Escribí en una frase qué señala una dirección y qué no.

**Para retomar:** guardá tus respuestas.

## 4. Que lo haga el programa (25 min)

1. Abrí `trabajo/cola.py` y leé la función `agrupar`. Recorre las alertas por hora. En `ultimo` guarda, para cada identidad y equipo, el caso más reciente. Antes de completar nada, seguí en papel las alertas A01, A02 y A06.
2. Completá los huecos 1 y 2:
   - **Hueco 1:** la alerta tiene identidad. Un dato vacío es `""`. Para Python, `"" == ""` es verdadero: sin esta condición, dos alertas sin identidad irían juntas.
   - **Hueco 2:** entre `caso[-1]`, que es la última alerta del caso, y `a` no pasó más que `PLAZO`. La función `minutos(una, otra)` ya está hecha.
3. **Predecí** si van a salir más o menos de 20 casos con las 60 alertas. Después:

   ```sh
   bash check.sh casos
   ```

   Prueba tu función con ocho situaciones y con las sesenta alertas en veinte órdenes distintos. Si una falla, dice qué salió y qué va.
4. Compará con tu trabajo a mano. Este comando muestra el caso que tiene esa alerta, con el detalle de cada una:

   ```sh
   python3 ver.py caso A01
   python3 ver.py caso A34
   ```

5. En el caso de A34 hay cuatro alertas. ¿Cuáles explica el calendario? ¿Se puede dar el caso por previsto?

**Para retomar:** guardá `trabajo/`. Este es un buen lugar para cortar.

## 5. Tu criterio, escrito y programado (40 min)

1. Mirá los casos en el orden que sale de la gravedad que puso la herramienta:

   ```sh
   python3 ver.py gravedad
   ```

   Anotá los cinco primeros. Leé esos cinco con `python3 ver.py caso`, y otros tres que te llamen la atención.
2. **Antes de programar**, completá `trabajo/criterio.md`. Elegí tres pesos entre 1 y 5 y escribí por qué. No hay pesos correctos: tienen que servirle a esta biblioteca y tenés que poder defenderlos. Decidí también cuánto vale un dato que falta y qué hacés con un empate.
3. Con tu criterio y la tabla del punto 1, anotá qué cinco casos esperás ver primero.
4. Completá el resto de `cola.py`:
   - **Los pesos**, en `PESOS`.
   - **Hueco 3:** los puntos de un dato que falta. Tienen que ser más que los del valor más bajo.
   - **Hueco 4:** verdadero si a `caso` le falta ese `factor`. Se escribe parecido al `if` de `puntos`.
   - **Hueco 5:** la suma de peso por puntos. `sum(… for f in PESOS)` suma algo por cada factor.
   - **Hueco 6:** qué decide un empate. Un caso tiene `caso["desde"]`, la hora en que empezó, y `caso["id"]`. Podés poner más de uno, separados por comas.
5. Comprobá:

   ```sh
   bash check.sh cola
   ```

   No dice si tu orden es bueno. Mira que un valor más alto nunca baje a un caso, que lo que falta se vea y no cuente como el más bajo, que lo previsto vaya después de algo igual sin explicar, y que los mismos datos den el mismo orden.
6. Mirá tu cola:

   ```sh
   python3 ver.py cola
   ```

   El signo `?` marca un puntaje con un dato que falta. Compará los cinco primeros con tu predicción y con los de la gravedad.
7. Contestá:
   - Elegí un caso que la gravedad ponía entre los cinco y tu cola no. ¿Qué dato lo bajó?
   - Elegí uno que hizo el camino contrario. ¿Qué dato lo subió?
   - El caso con más alertas, ¿en qué lugar quedó? ¿Te parece bien?
8. Si un caso quedó donde no lo pondrías, no le cambies el puntaje a él: buscá qué parte del criterio lo pone ahí. Si corregís un peso, anotá el motivo en `criterio.md` y volvé a correr todo.

**Para retomar:** guardá `trabajo/` y tus respuestas.

## 6. Mover un peso (20 min)

1. Elegí el peso que menos puedas defender. **Predecí** qué casos van a entrar o salir de los cinco si le sumás uno. Este ejemplo pone la evidencia en 3; cambiá el factor y el número por los tuyos:

   ```sh
   python3 ver.py mover evidencia 3
   ```

   El cambio vale solo para esa orden: `cola.py` queda igual.
2. Ahora todos los pesos, uno más y uno menos cada vez:

   ```sh
   python3 ver.py barrido
   ```

   ¿Qué casos están siempre? ¿Cuáles van y vienen?
3. Fijate qué lugar depende de un dato que falta:

   ```sh
   python3 ver.py huecos
   ```

   Muestra, para cada caso con un hueco, en qué lugar quedaría con cada valor posible.
4. Escribí tres frases para quien va a atender: qué casos van seguro con los pesos que probaste, cuál es el lugar más discutible y qué dato buscarías primero.

**Para retomar:** guardá `trabajo/` y tus frases.

## 7. Un caso nuevo, sin ayuda (20 min)

**Caso ficticio.** Un teatro de títeres junta sus alertas con la misma regla, pero con un plazo de **20 minutos**. `taquilla` es una cuenta compartida. El equipo `luces` es nuevo y no está en el inventario.

```text
id  hora   identidad               equipo     importancia  evidencia    espera
T1  10:00  leo                     boleteria  alta         una fuente   igual
T2  10:08  taquilla (compartida)   boleteria  alta         indicio      igual
T3  10:20  leo                     boleteria  alta         dos fuentes  igual
T4  10:41  leo                     boleteria  alta         una fuente   ahora
T5  10:45  sin dato                luces      sin dato     una fuente   hoy
T6  10:50  sin dato                luces      sin dato     una fuente   hoy
T7  11:00  mia                     impresora  baja         dos fuentes  ahora
T8  11:04  mia                     impresora  baja         dos fuentes  ahora
T9  11:09  mia                     impresora  baja         dos fuentes  ahora
```

Su criterio: importancia 2, evidencia 1 y espera 2; un dato que falta cuenta 3; en un caso, cada factor toma el valor más alto de sus alertas; si empatan, va antes el que empezó antes. Hay tiempo para **tres** casos.

En papel, sin correr nada:

1. ¿Qué casos hay?
2. ¿Qué puntaje tiene cada uno, y en qué orden van?
3. Si el peso de la evidencia pasa de 1 a 2, ¿qué caso entra a los tres primeros y cuál sale?
4. Con los pesos originales, ¿qué dato averiguarías primero, y qué pasa con la cola si resulta «baja»?
5. ¿Qué dos casos conviene leer juntos aunque la regla los separe? ¿Qué te lo sugiere, y qué no prueba?
