# El agente que vuelve a abrir su encargo

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en la base.

## 1. Preparar y mirar (20 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. Necesitás Python 3.9 o posterior; SQLite, la base de datos, ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/05-memoria/inicial` a un lugar tuyo y llamala `memoria`.
3. Abrí la terminal y entrá con `cd`, un espacio y la ruta de `memoria`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `mesa.py` | La base, con el encargo de Nadia y seis notas, y las tres herramientas. No se toca |
| `agente.py` | El harness: llama al modelo, ejecuta y anota. Solo lo cambiás un momento, en la parte 3 |
| `correr.py` | Corre el agente, lo corta donde le digas y lo vuelve a abrir |
| `memoria.py` | Lo que se guarda y se vuelve a leer, con tres pasos para completar |
| `proponer.py` | El modelo propone una nota y el programa la guarda |
| `decisiones.py` | Tu decisión sobre las seis notas |
| `avisar.py` | Muestra qué aviso saldría con las notas que elegiste |
| `estado.py` | Muestra lo que quedó en la base, sin pasar por el agente |

5. Leé `agente.py` y contestá:
   - ¿Qué función se llama antes de la primera vuelta y qué devuelve?
   - ¿Qué línea va entre ejecutar la herramienta y poder cortar?
6. Leé `fake_model`, en `correr.py`. ¿Cómo sabe por qué respuesta va? ¿Guarda algo entre una llamada y otra?
7. En `mesa.py`, mirá la tabla `notas`. Las fechas están escritas año-mes-día. ¿Por qué así se pueden comparar como texto y `9/6/2026` no?

Si algo falla, en esta parte o en otra, no sigas con el paso siguiente: mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `memoria` y tus respuestas.

## 2. Tres lecturas sobre memoria (30 min)

1. Abrí la [lección 13 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/13-agent-memory/README.md) y leé «Entendiendo la Memoria de los Agentes de IA», hasta donde empieza «Implementación y Almacenamiento de Memoria». La traducción es automática. Contestá:
   - ¿Qué quiere decir que una aplicación sea «sin estado»?
   - ¿Qué pasa con la memoria a corto plazo del ejemplo cuando la aplicación se reinicia? ¿Qué recomienda para lo que tiene que durar?
   - ¿Qué guarda la memoria de flujo de trabajo o episódica? ¿A cuál de nuestras dos tablas se parece?
   - Mirá la nota sobre Ben, el esquiador. ¿Qué campos de la lectura 3 le faltan para poder decidir si se usa dentro de dos años?
2. Abrí el [factor 5 de 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-05-unify-execution-state.md), en inglés. Es corto; si no leés inglés, podés usar un traductor. Contestá:
   - ¿Qué dos estados distingue? ¿Qué propone hacer con ellos?
   - Copiá la frase de la lista de beneficios que habla de retomar.
   - Nuestra tabla `pasos` no tiene una columna «paso siguiente». ¿De dónde sale?
3. Abrí la [guía de seguridad de agentes de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), en inglés, y leé las seis recomendaciones de «3. Memory & Context Security». El código que sigue es optativo. Armá una tabla con las seis: qué pide cada una y si el laboratorio lo hace, lo hace en parte o no lo hace.

Si una página no abre, contestá con las lecturas de la clase y anotá que no la cotejaste.

**Para retomar:** tus respuestas y la tabla.

## 3. Cortar y volver a abrir (45 min)

`correr.py` se usa de tres formas:

```sh
python3 correr.py empezar      # arma la base de cero y atiende el encargo
python3 correr.py empezar 2    # lo mismo, pero se corta después del segundo paso
python3 correr.py seguir       # vuelve a abrir el encargo con la base como quedó
```

El corte cierra el programa de golpe: lo que no estaba guardado se pierde.

1. **Sin completar nada.** Corré `python3 correr.py empezar` y después `python3 estado.py`. ¿Quedó bien el encargo? ¿Qué tabla está vacía?
2. **Predicción.** ¿Cuántas tareas y cuántos avisos van a quedar si se corta en el segundo paso y se sigue? Comprobalo:

   ```sh
   python3 correr.py empezar 2
   python3 correr.py seguir
   python3 estado.py
   ```

   ¿La respuesta final avisa que algo salió mal?

Esto es lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `json.dumps(pedido)` | Convierte un diccionario en un texto, que entra en una columna. Las letras con tilde salen como `\u00f3`: es normal |
| `json.loads(texto)` | El camino de vuelta: del texto al diccionario |
| `{"rol": "modelo", **pedido}` | Un diccionario nuevo con `rol` y todo lo que trae `pedido` |
| `con.commit()` | Deja guardado lo que se escribió con esa conexión |

3. **Paso 1.** Completá `anotar_paso` en `memoria.py`. Fijate en `mesa.py` cómo guarda `crear_tarea`. **Predicción:** ¿alcanza con esto para retomar? Repetí los tres comandos del punto 2 y contá las filas de `pasos`.
4. **Paso 2.** Completá `mensajes_de`. Predecí cuántos mensajes recibe el modelo en la primera llamada de `seguir` y cuántas tareas quedan. Repetí los tres comandos.
5. Hacé lo mismo cortando en `1` y en `3`. Antes, escribí por qué paso tiene que seguir en cada caso.
6. Con el encargo terminado, corré `seguir` otra vez. ¿Qué recibe el modelo? ¿Se hizo algo de nuevo?
7. **El hueco.** En `agente.py`, mové la línea `anotar_paso(...)` abajo del bloque `if cortar_en`, con la misma sangría que ese `if`. Ahora el corte cae después de hacer y antes de anotar. Predecí, corré los tres comandos del punto 2 y explicá lo que ves. Después dejá `agente.py` como estaba y repetilos: tiene que quedar una sola tarea.

**Para retomar:** guardá `memoria.py` y las salidas.

## 4. Una nota que propone el modelo (25 min)

1. Leé `proponer.py`. ¿Qué cinco cosas trae la propuesta? ¿Cuáles tendría que decidir el programa?
2. **Predicción.** Escribí la fila que tendría que quedar en `notas`, con sus siete columnas. Al lado de cada una, quién la puso: la base, el modelo o el programa.
3. **Paso 3.** Completá `guardar_nota`. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `date.fromisoformat("2026-06-15")` | Convierte ese texto en una fecha |
   | `fecha + timedelta(days=30)` | La fecha de 30 días después |
   | `fecha.isoformat()` | La fecha otra vez como texto |

4. Corré `python3 proponer.py`, mirá la base con `python3 estado.py` y compará con tu predicción.
5. Supongamos que `guardar_nota` copiara todo lo que trae la propuesta. ¿En qué encargos aparecería esta nota, hasta cuándo y con qué peso frente a otra?

**Para retomar:** guardá `memoria.py`, tu predicción y la salida.

## 5. Las seis notas (25 min)

El encargo es de Nadia y la fecha es la de `HOY` en `mesa.py`, el 15 de junio de 2026. Las notas son las que van del 1 al 6 en `python3 estado.py`.

1. Tapá la lectura 3 y escribí la regla con tus palabras, en orden. Después destapá y corregí.
2. Decidí las seis en papel: usar o descartar, y el campo que lo justifica.
3. Pasalas a `decisiones.py`. Para una nota que se usa, el campo es el que la hizo ganarle a otra; si no compitió con ninguna, `"ninguno"`.
4. **Predicción.** ¿A qué área va a salir el aviso y qué va a decir? Corré `python3 avisar.py`. Este fake model escribe todas las notas que recibe.
5. Cambiá la decisión de la nota 4 a `"usar"` y corré de nuevo. ¿Qué se entera quien lee el aviso? Dejala como estaba.
6. **El verificador.** Desde tu carpeta `memoria`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/05-memoria/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\05-memoria\comprobar.py .`. Prueba `memoria.py` con otra base y revisa tus seis decisiones. Si aparece `FALLA`, leé el renglón, corregí y volvé a correrlo.
7. **En papel.** Si la fecha fuera el 10 de julio de 2026, ¿qué decisiones cambian y por qué campo?

**Para retomar:** guardá `decisiones.py`, la regla y las salidas.

## 6. La ludoteca (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una ludoteca presta juegos con un agente. Tiene tres herramientas: `ver_juego`, que lee, `apartar_juego`, que anota en la base de la ludoteca, y `mandar_recordatorio`, que le pide a otro sistema que mande un mensaje. Ese sistema guarda una lista de lo que mandó.

El harness funciona como el tuyo: ejecuta, anota el paso y sigue. Al volver a abrir, rearma los mensajes con los pasos de ese encargo. El 20 de septiembre de 2026 el programa se cerró de golpe. Esto quedó en la base:

| Encargo | Persona | Texto |
| --- | --- | --- |
| 12 | Irene | «Apartame el juego 31 y mandame un recordatorio para pasar a buscarlo» |
| 13 | Omar | «¿Está libre el juego 8?» |

| Paso | Encargo | Pedido | Resultado |
| --- | --- | --- | --- |
| 40 | 12 | `ver_juego`, juego 31 | libre |
| 41 | 13 | `ver_juego`, juego 8 | prestado |
| 42 | 12 | `apartar_juego`, juego 31 | apartado 7 |

| Nota | Pertenece | Tema | Dato | Origen | Anotada | Vence |
| --- | --- | --- | --- | --- | --- | --- |
| A | Irene | cuántas personas juegan | 4 | base | 2026-07-01 | 2026-07-31 |
| B | Irene | cuántas personas juegan | 6 | persona | 2026-09-02 | 2026-10-02 |
| C | Irene | día de retiro | viernes | persona | 2026-09-05 | 2026-10-05 |
| D | Irene | día de retiro | sábado | persona | 2026-09-12 | 2026-10-12 |
| E | Omar | cómo recordarle | mensaje de texto | persona | 2026-09-10 | 2026-10-10 |
| F | Irene | cómo recordarle | mensaje de texto | modelo | 2026-09-15 | 2026-10-15 |

Ese mismo día se vuelve a abrir el encargo 12, de Irene. Entregá:

- los mensajes que rearma el programa, con su rol, y qué paso falta según la tabla;
- si estas tablas alcanzan para asegurar que el recordatorio no salió, y qué mirarías antes de seguir;
- la decisión de las seis notas y el campo que la justifica, con la regla de la clase;
- qué sabe el agente sobre cómo mandarle el recordatorio a Irene, y qué tendría que hacer;
- alguien propone: «Que el modelo repase las notas todas las noches y corrija las que estén mal». Escribí qué le dejarías hacer al modelo y qué no.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son «Entendiendo la Memoria de los Agentes de IA», de la [lección 13 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/13-agent-memory/README.md), de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE); el [factor 5 de 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-05-unify-execution-state.md), de HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y «Memory & Context Security», de la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
