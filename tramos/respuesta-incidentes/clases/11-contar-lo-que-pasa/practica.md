# Nueve avisos (175 min)

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. **Si la hacés en dos sesiones, cortá al final de la parte 3.**

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior. Los programas leen archivos de texto: **no le mandan nada a nadie** ni miran tu computadora. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** La Radio Comunitaria Totoral le presta su estudio a grupos del barrio, sin cobrar. Los turnos se piden en una página, `reservas`. Es el jueves 14 de octubre de 2027, y a las 12:10 UTC se declaró un incidente. **La bitácora ya está escrita. A vos te toca escribir los avisos.**

| Quién lee | Quiénes son |
| --- | --- |
| **equipo** | Iván, que arregla; Lucía, que dirige el incidente; Omar y quienes operan los programas |
| **direccion** | La comisión de la radio: Marta y otras dos personas. Decide los cortes y los gastos |
| **usuarios** | La persona que anotó a cada grupo para pedir el estudio |

La bitácora está en UTC. **Los avisos van en la hora de la radio, que es UTC−3:** se restan tres horas. Las 12:30 UTC son las 9:30.

## 1. Dos textos en inglés (20 min)

1. **NCSC británico.** En [Guidance on effective communications in a cyber incident](https://www.ncsc.gov.uk/guidance/effective-communications-in-a-cyber-incident), leé el principio 2, «Communicate clearly with different parties». Del principio 1, leé solo «Set up alternative communications».
2. **NIST.** En la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), leé RS.CO-02, en las páginas 30 y 31, y RC.CO-04, en la 35. Son los números impresos al pie.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué ejemplo da el NCSC de algo que puede traer problemas más adelante?
   - ¿Qué cambia entre un grupo y otro, y qué tiene que quedar igual?
   - ¿Sobre qué tres cosas pide no especular?
   - Según RS.CO-02, ¿qué tiene que estar establecido sobre los avisos?
   - Según RC.CO-04, ¿qué se explica cuando el servicio se recupera?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. A los 20 minutos (45 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/11-contar-lo-que-pasa
   python3 radio.py preparar
   python3 radio.py momento 1
   ```

   `preparar` crea `trabajo/`. `momento 1` muestra la bitácora hasta las 12:30 UTC. Cada entrada trae su número y la hora en que se anotó; si había pasado antes, lo dice. «medio-2» es una fila de la tabla de niveles de la radio, y no hace falta para escribir los avisos.
2. Leé `trabajo/canales.txt`: por dónde se puede avisar. **Decidí en papel** cuáles descartás a esta hora, y por qué.
3. Abrí `trabajo/avisos-1.txt` con un editor de texto y completá los tres avisos. Además de `canal`, cada uno tiene cinco renglones:
   - `pasa`: qué se comprobó;
   - `afecta`: a quién;
   - `hacer`: qué tiene que hacer quien lo lee;
   - `no sabemos`: algo que todavía no se sabe;
   - `proximo`: a qué hora llega el próximo, en cifras. Ya la decidieron: está en la bitácora.
4. Seguí estas reglas:
   - **Cada frase lleva su cita antes del punto,** o dice «todavía no sabemos». También las indicaciones: se cita la decisión de donde salen. Por ejemplo, para otro caso:

     ```text
     pasa: Cerramos la página de pedidos [5]. Los retiros de hoy se hacen [7].
     ```

   - Dos frases son dos citas, aunque salgan de la misma entrada. Si una sale de dos, van juntas: `[5 7]`.
   - Hasta 40 palabras por renglón, sin contar las citas.
   - En `canal` van solo los nombres de los que usarías, separados con una coma.
5. **Predecí** qué frase tuya va a marcar, y comprobá:

   ```sh
   python3 revisar.py 1
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito, y puede quedar.
6. El script mira que la cita exista, no que diga lo mismo que tu frase. Eso te toca a vos:

   ```sh
   python3 radio.py frases 1
   ```

   Muestra cada frase con las entradas que cita abajo. Tapá la frase, leé la entrada y preguntate si alcanza para decirla.

**Para retomar:** guardá `trabajo/`.

## 3. A las 3 horas (45 min)

1. Pedí el momento siguiente:

   ```sh
   python3 radio.py momento 2
   ```

   Con esto, tus tres avisos ya salieron: queda una copia en `trabajo/enviados/` y **no se cambian más**.
2. Leé lo nuevo, hasta las 15:10 UTC. Buscá qué se dijo a la mañana que hoy se sabe falso, quién lo agregó y qué lo desmiente.
3. Completá `trabajo/avisos-2.txt`. Hay un renglón más, `corrige`, que va primero en los tres: **qué se había dicho y qué se sabe ahora,** con sus citas. Con ese son los seis.
4. **Predecí** y comprobá, como antes:

   ```sh
   python3 revisar.py 2
   python3 radio.py frases 2
   ```

5. Contestá en papel:
   - ¿Qué detalle dejaste afuera del aviso para `usuarios` y pusiste, o podrías poner, en el del equipo? ¿Hasta cuándo?
   - ¿Por qué la entrada 20 no podía estar en tus avisos de las 12:30 UTC, si pasó a las 11:41?
   - A las 15:10 la comisión pregunta a qué hora vuelve `reservas`. ¿Qué le contestás?

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Volvió el servicio (30 min)

1. Pedí el último momento, hasta las 18:40 UTC:

   ```sh
   python3 radio.py momento 3
   ```

2. Antes de escribir, anotá en papel tres cosas: qué volvió, qué se perdió y qué ya no tiene vuelta.
3. Completá `trabajo/avisos-3.txt`. Son otra vez cinco renglones. El próximo aviso es otro día: decí cuál. Volvé a mirar los canales: ¿cambió algo?
4. **Predecí** y comprobá:

   ```sh
   python3 revisar.py 3
   python3 radio.py frases 3
   ```

5. Leé de corrido los tres avisos para `usuarios`. ¿Quien los leyó todos entiende qué pasó con sus datos?

**Para retomar:** guardá `trabajo/`.

## 5. Un aviso que suena bien (20 min)

Es otro caso ficticio, en una pista de patinaje.

1. Mostrá el aviso que publicaron y su bitácora:

   ```sh
   python3 radio.py pista
   ```

2. Antes de tocarlo, encontrá en papel sus cuatro problemas: una causa supuesta, una hora de regreso prometida, una frase que tranquiliza sin evidencia y un renglón de los cinco que **falta**, aunque la bitácora ya lo tenía decidido. Al lado de los tres primeros, escribí qué dice la bitácora sobre eso.
3. Escribilo de nuevo en `trabajo/reparado.txt`, con los mismos cinco renglones. Va en la hora de ahí, que también es UTC−3.
4. **Predecí** y comprobá:

   ```sh
   python3 revisar.py reparado
   python3 radio.py frases reparado
   ```

**Para retomar:** guardá `trabajo/` y tus cuatro problemas.

## 6. La guardería de lanchas (15 min)

En papel y **sin ayuda**. Caso ficticio.

Una guardería cuida 40 lanchas. El portón se abre desde una app, y por esa app se les manda mensajes a los dueños. Sus teléfonos están también en una planilla de papel. Zulma dirige y Beto mantiene los sistemas. El lugar está en UTC−3. A las 14:00 UTC, Zulma mandó esto por la app:

> «Hubo una falla menor. El portón no se vio afectado. Hoy vuelve todo a la normalidad.»

La bitácora hasta las 17:00, en UTC:

| N.º | Pasó | Se anotó | Tipo | Qué |
| --- | --- | --- | --- | --- |
| 1 | 13:10 | 13:10 | hecho | Alguien ajeno está usando la cuenta `muelle`, que administra la app |
| 2 | 13:20 | 13:20 | acción | Beto desconectó el portón de la app. Se abre con llave, y siempre hay alguien ahí |
| 3 | 14:00 | 14:00 | acción | Zulma mandó el mensaje de arriba |
| 4 | 12:50 | 14:40 | hecho | El portón se abrió a las 12:50 desde la cuenta `muelle`, sin que nadie de la guardería lo pidiera |
| 5 | 15:10 | 15:10 | hecho | Contaron las lanchas: están las 40 |
| 6 | 15:20 | 15:20 | pregunta | ¿Entró alguien por el portón a las 12:50? |
| 7 | 15:30 | 15:30 | hecho | `muelle` sigue abierta: la empresa de la app todavía no contestó |
| 8 | 16:00 | 16:00 | decisión | Cada dueño viene o llama por teléfono para revisar lo que dejó a bordo |
| 9 | 16:30 | 16:30 | decisión | El próximo aviso sale a las 19:00 |

1. Escribí el aviso de las 17:00 UTC para los dueños, con sus seis renglones y sus citas. Las horas, en la del lugar.
2. ¿Por dónde lo mandás? ¿Por dónde no, y por qué?
3. ¿Qué detalle no publicás todavía?
4. Zulma quiere agregar: «No falta nada». ¿Qué le contestás, y qué frase le ofrecés?
5. El mensaje de las 14:00 tenía tres frases. A las 14:00, ¿la bitácora sostenía alguna?

**Para retomar:** guardá las cinco respuestas antes de abrir la solución.
