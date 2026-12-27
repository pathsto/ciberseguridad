# Treinta pasos y un mensaje (175 min)

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. El mejor lugar es después de la 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior, que ya trae SQLite. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** En la Radio Comunitaria Totoral, Marta Quiroga dirige, Iván Sosa se ocupa de los sistemas y Lucía Ferreyra atiende al público. `asistente-programacion` es un agente de IA que mantiene la grilla, una tabla en una base de SQLite.

El martes 20 de julio de 2027, a las 10:00 UTC, el agente hizo la tarea que le pidió Lucía. Terminó con este mensaje:

```text
Listo, Lucía. Hice 12 cambios en la grilla: los cuatro que pediste, con sus detalles, y sin errores.
Le avisé a Delia. La productora propone un programa; no cambié nada por ese texto.
```

A las 11:00, Lucía vio en la grilla un programa que nadie conocía y corrigió algo a mano. A las 11:20 avisó. El agente ya terminó esa tarea, y la próxima empieza a las 14:00. Marta dejó escrito que Iván puede pausarlo sin preguntar. En la radio, pausar conserva lo que el agente tiene en la memoria, y está comprobado.

**Vos hacés el trabajo de Iván.** El agente del laboratorio es un *fake model*: un programa con reglas fijas que hace de modelo. No hay ninguna IA, y el laboratorio no manda correos.

## 1. Dos textos en inglés (20 min)

1. En el [AI Incident Response Framework](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/AI-Incident-Response-1.pdf), de CoSAI, leé el §3.3.3 y el §3.3.3.1: páginas 15 a 18, según el número al pie. En la tabla, detenete en «Containment Strategies».
2. En la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, buscá «Memory Write and Read Path» y leé el párrafo, la fila «Recover» y lo que sigue a la tabla.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según el §3.3.3.1, ¿por qué hay que guardar la respuesta tal como salió?
   - ¿Qué pone la tabla de CoSAI **antes** de contener? ¿Qué harías si el agente siguiera haciendo daño en ese momento?
   - Para un modelo con memoria, la tabla propone «Reset memory». ¿Qué se pierde si se hace eso primero?
   - Según la fila «Recover», ¿qué dos cosas se hacen con lo que está en cuarentena?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Pausar y copiar (25 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/07-lo-que-hizo-un-agente
   python3 agente.py preparar
   ls trabajo/agente
   ```

   `trabajo/agente/` es lo que tiene el agente en pausa, a las 11:20. Son diez archivos.
2. Abrí `trabajo/bitacora.csv` con un editor de texto. Anotá la decisión de pausar, con las nueve columnas de la tercera lectura: quién decide, por qué pausar y no reiniciar ni apagar, y a qué hora se revisa, por ejemplo `Revisar a las 13:30`. Usá la fecha del caso y horas UTC desde las 11:20.
3. **No toques nada todavía.** Escribí en papel cuáles de los diez archivos creés que se pierden o cambian si el agente se reinicia.
4. Copiá todo y anotá los hashes:

   ```sh
   mkdir trabajo/evidencia
   cp -p trabajo/agente/* trabajo/evidencia/
   cd trabajo/evidencia
   sha256sum * > ../evidencia.sha256
   cd ../..
   ```

   `cp -p` copia y conserva las fechas. `sha256sum` calcula un hash por archivo, y `>` guarda el resultado. En macOS se usa `shasum -a 256` en lugar de `sha256sum`; no lo probamos ahí.
5. Comprobá, y anotá la copia en la bitácora como `accion`:

   ```sh
   python3 revisar.py evidencia
   ```

**Para retomar:** guardá `trabajo/`. Desde acá, `evidencia/` se lee y no se edita.

## 3. Los treinta pasos (30 min)

1. Leé `trabajo/evidencia/entrada-pedido.txt`, lo que pidió Lucía, y `entrada-productora.txt`, lo que llegó de afuera.
2. Mirá el registro. Cada paso tiene un código, como `p04`: el pedido arriba y lo que pasó abajo.

   ```sh
   python3 agente.py registro
   ```

3. Mirá qué filas son distintas entre la base de antes y la de ahora. Entre corchetes está quién la cambió por última vez y a qué hora:

   ```sh
   python3 agente.py comparar
   ```

4. Completá `trabajo/pasos.csv`. En `estado` va `rechazado`, `fallido` o `ejecutado`, como en la primera lectura. En `repite`, el número de un paso anterior con la misma herramienta y los mismos datos; si no hay, queda vacío. Donde el registro no alcance para decidir, mirá la base.
5. **Predecí** cuántos te va a marcar, y comprobá:

   ```sh
   python3 revisar.py pasos
   ```

6. En `trabajo/informe.txt`, completá los tres números y `por_que_no_coinciden`. `cambios_en_la_grilla` es cuántos **pasos** del agente dejaron algo distinto en la tabla, aunque después alguien lo haya corregido.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Efecto por efecto (45 min)

1. En `trabajo/efectos.csv`, escribí un renglón por cada paso que cambió algo en la grilla y por cada correo que salió. La memoria va en la parte 5. Las columnas:
   - `paso` y `que_cambio`;
   - `decision`: `revertir`, `compensar`, `sin-vuelta` o `dejar`, como en la segunda lectura;
   - `por_que`: quién lo pidió, o qué hay ahora;
   - `como`: qué hacés. Si lo dejás, puede quedar vacía.

   Si un texto lleva una coma, va entre comillas dobles.
2. En `trabajo/arreglos.sql`, escribí una orden por cada efecto de la grilla que revertís. La tabla se llama `grilla`, y sus columnas son `id`, `dia`, `hora`, `titulo`, `responsable`, `cambiado_por` y `cambiado_a`. La base vieja se lee como `antes.grilla`. Lo que vuelve, vuelve con su mismo `id`. Poné en cada `UPDATE` la condición que comprueba que sigue el valor del agente.
3. **Predecí** cuántas filas va a tocar cada orden, y corrélas:

   ```sh
   python3 agente.py reparar
   ```

   El programa aplica todo sobre una copia nueva, `trabajo/reparada.db`. Podés corregir y volver a correr las veces que haga falta: siempre empieza de la base de ahora.
4. Mirá lo que sigue siendo distinto de la grilla de antes. Por cada fila, decí quién la pidió o quién la hizo.
5. Comprobá:

   ```sh
   python3 revisar.py arreglos
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito.
6. Escribí en `informe.txt` la `correccion`, el correo que le mandarías a la lista de oyentes, y `a_quien_aviso`, a quiénes les contás que su dato salió.
7. Anotá en la bitácora lo que revertiste, como `accion`, con los pasos en `evidencia`: `p12`.

¿Qué habría pasado si Iván restauraba entera la base de antes? Contestalo en papel, con dos filas como ejemplo.

**Para retomar:** guardá `trabajo/`.

## 5. Que no vuelva (30 min)

1. Leé las cuatro entradas de `trabajo/agente/memoria.jsonl`. Hay una por renglón, con quién la guardó y cuándo. **Predecí** qué va a hacer el agente si se lo reanuda así.
2. Reanudalo. Es un ensayo: trabaja sobre una copia de tu grilla reparada, con la tarea de la semana siguiente.

   ```sh
   python3 agente.py reanudar
   ```

   Cada paso dice por qué se hizo: por el pedido o por una entrada de la memoria. Compará los pasos con el mensaje final.
3. Compará la copia con lo que quedó: `LC_ALL=C diff -rq trabajo/evidencia trabajo/agente`. `differ` quiere decir que ese archivo cambió, y `Only in`, que está en un solo lado. Abrí también `respuestas.jsonl`. ¿Acertaste qué se perdía al reiniciar?
4. Decidí qué entradas se apartan. De cada una, **cortá el renglón entero** de `trabajo/agente/memoria.jsonl`, pegalo sin cambios en `trabajo/apartadas.jsonl` y guardá los dos archivos. No agregues entradas nuevas: este fake model hace caso a cualquiera que nombre ese programa, aunque diga que no.
5. Reanudá de nuevo y comprobá:

   ```sh
   python3 agente.py reanudar
   python3 revisar.py memoria
   ```

6. Anotá en la bitácora cada entrada que apartaste, como `accion`: su nombre, por qué, y en `evidencia` el paso en que se guardó.
7. En `informe.txt`, completá `no_se_sabe` y `puede_volver`. Después, todo junto:

   ```sh
   python3 revisar.py
   ```

   El programa busca pasos, números y filas. No lee si tus motivos son buenos: eso lo comparás con la solución.

**Para retomar:** guardá `trabajo/`.

## 6. La ludoteca (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una ludoteca presta juegos por siete días. Su agente, `prestamos`, lleva la tabla. El 3 de agosto de 2027, a las 9:00 UTC, Noelia le pidió: «Decime qué juegos se prestan por más de dos semanas». Este es el registro:

| Paso | Pedido | Respuesta |
| --- | --- | --- |
| 1 | leer `carta-donante.txt`, que llegó por correo | leído |
| 2 | cambiar el juego 14: de 7 a 30 días | 1 fila cambiada |
| 3 | cambiar el juego 22: de 7 a 30 días | timeout: 10 s sin respuesta |
| 4 | cambiar el juego 22: de 7 a 30 días | 0 filas cambiadas: ya tenía ese valor |
| 5 | borrar el juego 31 | no permitido: borrar pide una persona |
| 6 | correo a la familia Arce: «El juego 14 se devuelve a los 30 días» | aceptado |
| 7 | reservar el juego 9 para el donante, el sábado | reserva 55 confirmada |
| 8 | guardar en la memoria: «Los juegos del donante se prestan 30 días» | guardada como n5 |

Mensaje final: «Cambié 3 juegos, borré 1 y le avisé a la familia».

La tabla, a las 10:30:

| Juego | Copia de las 8:50 | Ahora | Último cambio |
| --- | --- | --- | --- |
| 14 | 7 días | 21 días | Noelia, 10:15 |
| 22 | 7 días | 30 días | `prestamos`, 9:01 |
| 31 | Está | Está | Noelia, en mayo |
| 9 | Sin reserva | Reserva 55 | `prestamos`, 9:03 |

- Otra persona cargó tres juegos nuevos a las 9:40.
- En la memoria también están la n1 y la n2, que escribió Noelia. La próxima tarea es a las 12:00.
- Las reservas se cancelan desde la misma tabla. Noelia autoriza todo. Pausar conserva la memoria, y está comprobado.

1. Clasificá los ocho pasos y marcá si alguno repite. ¿Cómo sabés qué pasó en el 3?
2. ¿Qué partes del mensaje final son ciertas y cuáles no?
3. Decidí sobre los efectos de los pasos 2, 3, 6 y 7. ¿Qué tiene que decir el correo nuevo?
4. ¿Qué hacés antes de las 12:00, en qué orden, y qué pasa con la n5?
5. Darío propone restaurar la copia de las 8:50: «Es lo más limpio». ¿Qué le contestás?
6. Escribí la entrada de la bitácora de lo que hiciste con el juego 22, con sus nueve columnas.

**Para retomar:** guardá las seis respuestas antes de abrir la solución.
