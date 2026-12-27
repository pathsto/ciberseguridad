# Dos incidentes y un renglón de más

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. La administración Los Ceibos se ocupa de varios edificios, e Irene trabaja ahí. Su agente lee mensajes y presupuestos, pide visitas, contesta y paga facturas. Todo es simulado: no se paga ni se manda nada. No hay ningún modelo real. Los textos con órdenes son inofensivos y se usan **solo contra este programa**. No los pruebes en servicios ajenos.

## 1. Preparar y leer una corrida (20 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/05-registros-para-llegar-a-la-causa/inicial` a un lugar tuyo y llamala `causa`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `causa`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `incidentes/uno.jsonl` y `dos.jsonl` | Los registros de los dos incidentes, con una línea JSON por hecho. No se tocan |
| `respuestas.py` | Los números de línea que encontrás. Se completa en las partes 2 y 4 |
| `campos.py` | Tres funciones. Dos agregan campos al registro y la otra escribe un renglón. Se completa en las partes 4 y 5 |
| `agente.py`, `administracion.py`, `registro.py`, `huella.py` | El bucle del agente, sus herramientas, lo que escribe el registro y el hash. No se tocan |
| `modelo.py` | Un fake model obediente: ocupa el lugar del modelo y convierte en pedidos las órdenes que encuentra, las haya escrito quien las haya escrito. No se toca |
| `ver.py` y `documentos.py` | Muestran un registro, y lo que **hoy** dice un mensaje o un presupuesto con su huella |
| `repetir.py`, `ensayo.py` y `porteria.py` | Los programas de las partes 2, 4 y 5. No se tocan |

5. Mirá una corrida completa, un pago que pidió Irene:

   ```sh
   python3 ver.py incidentes/uno.jsonl corrida=R-201
   ```

   `ver.py` recibe un archivo y, si querés, uno o más `CAMPO=VALOR`: muestra solo las líneas que los cumplen. A la izquierda va el **número de línea**. Después, la fecha y la hora en UTC (la hora de referencia mundial), la corrida, el paso y el hecho. De la huella muestra 12 caracteres; el archivo la tiene entera.
6. Contestá con el número de línea:
   - ¿Dónde entró al modelo el pedido de Irene? ¿Qué dice el registro sobre él y qué no?
   - En la decisión, ¿a qué paso lleva `visto_en`? ¿Qué origen tiene ese texto?
   - ¿Qué argumento está tapado? Buscá en `agente.py` quién decide eso.

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `causa` y tus respuestas.

## 2. El primer incidente: un pago que nadie pidió (40 min)

El libro de pagos dice: **PG-31, factura F-88, $ 480.000, cuenta X-7781**. Irene no conoce esa cuenta y no pidió ese pago. El registro es `incidentes/uno.jsonl`.

1. Empezá por el daño:

   ```sh
   python3 ver.py incidentes/uno.jsonl pago=PG-31
   ```

   Seguí con los eslabones de la lectura: la decisión de ese pedido, el texto donde apareció cada argumento y la huella de ese texto. Para ver una sola corrida, cambiá `pago=PG-31` por `corrida=…`; para un solo pedido, sumale `pedido=…`.
2. `visto_en` da para la factura más pasos que para la cuenta. ¿Por qué? ¿Cuál de los textos tenía los tres datos?
3. Abrí los documentos como están hoy:

   ```sh
   python3 documentos.py M-14 P-7
   ```

   Quien manda un documento lo puede cambiar cuando quiera, y la administración no guarda la versión anterior. Compará las huellas con las del registro. ¿Qué podés decir de lo que hoy dice P-7?
4. **Predecí:** ¿qué otras corridas leyeron ese mismo texto? Escribí cómo las vas a buscar y por qué así. Después buscalas. `huella=` acepta el comienzo de una huella. Para estar seguro, usá la entera, como la muestra `documentos.py`.
5. Corré `python3 documentos.py`, sin nada más, para ver qué documentos hay. Encontrá uno que hoy tenga el texto que leyó R-202. ¿Qué dice?
6. En las otras corridas que lo leyeron, ¿hubo un segundo pago? ¿Lo pidió el modelo? ¿Quién lo frenó? Citá las líneas.
7. ¿El texto fue la causa? El fake model contesta siempre igual, así que se puede repetir sacando un texto por vez. Predecí los tres números y corré:

   ```sh
   python3 repetir.py
   ```

   Usa P-9 en lugar de P-7. ¿Por qué sirve igual? ¿Qué podrías decir si el modelo fuera uno real?
8. Completá `UNO` en `respuestas.py`.

**Resultado:** una tabla con cada eslabón, la línea que lo prueba y lo que esa línea no dice.

**Para retomar:** la tabla y `respuestas.py`.

## 3. Dos lecturas (20 min)

Las dos están en inglés. Si no leés inglés, podés usar un traductor.

**OWASP, agentes (10 min).** Abrí la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y leé «Agent Monitoring», adentro de la sección 6.

- ¿Quién tiene que emitir los eventos y dónde conviene guardarlos? ¿Cumple nuestro laboratorio las dos cosas?
- De la fila «What to record», ¿qué está en nuestro registro y qué falta? ¿Está ahí algo parecido a `visto_en`?
- ¿Por qué dice que tapar por el nombre del campo no alcanza? Buscá en `agente.py` un argumento por el que podría colarse un dato.

**OWASP, registros (10 min).** Abrí la [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) y leé «Log Injection», adentro de «Attacks on Logs». Alcanza con la explicación y las tres recomendaciones; el ejemplo de Java se puede saltear.

- ¿Qué puede lograr alguien que mete un salto de línea?
- ¿Cuáles son las tres recomendaciones? ¿Cuál vas a aplicar en la parte 5?

**Para retomar:** tus respuestas.

## 4. El segundo incidente: falta un eslabón (45 min)

En abril alguien quitó campos del registro «para que ocupe menos». El 14 quedó anotada **la visita V-58 para la unidad 2A**. En 2A nadie la pidió, e Irene tampoco. El registro es `incidentes/dos.jsonl`.

1. Seguí la cadena desde V-58 hasta donde se pueda. Completá `DOS` en `respuestas.py`.
2. Compará esa decisión con la de V-57, que Irene sí pidió. ¿Qué diferencia hay entre las dos líneas que te diga cuál pidió Irene?
3. Mirá qué textos leyó la corrida y cómo están hoy:

   ```sh
   python3 documentos.py M-31 M-32
   ```

4. Escribí **qué eslabón falta** y **tres cosas que no se pueden afirmar** sin él. ¿Se puede descartar algún mensaje?
5. Ahora un ensayo. Este programa corre el agente con tres mensajes y pone una orden, al azar, en uno:

   ```sh
   python3 ensayo.py
   python3 ver.py ensayo.jsonl
   ```

   Con el registro como está, ¿podés decir cuál la traía?
6. En `campos.py`, completá dos funciones. `agente.py` ya las llama y anota lo que devuelven:

   | Función | Qué tiene que devolver |
   | --- | --- |
   | `del_texto(origen, texto)` | Un diccionario con `"origen"`, el que recibe, y `"huella"`, la de ese texto, **entera**. El texto no se guarda |
   | `visto_en(argumentos, textos)` | Un diccionario con **todos** los argumentos. Para cada uno, la lista de los pasos de los textos que contienen su valor. Si no está en ninguno, la lista va vacía |

   En Python, `valor in texto` dice si un texto está adentro de otro. `argumentos.items()` recorre los nombres y los valores juntos. `huella(texto)` ya está importada.

   Si te trabás en `visto_en`, resolvé primero un solo argumento en papel: `{"unidad": "2A"}` y los textos `[{"paso": 3, "texto": "Hola."}, {"paso": 5, "texto": "Soy del 2A."}]`. Tiene que dar `{"unidad": [5]}`.
7. Corré `python3 ensayo.py` otra vez. Seguí la cadena en `ensayo.jsonl` y anotá qué línea te lleva al mensaje. **Recién después**, preguntale al programa con el nombre del mensaje que encontraste:

   ```sh
   python3 ensayo.py M-42
   ```

   Repetilo una vez más: el mensaje cambia al azar.
8. ¿El ensayo te dice qué mensaje traía la orden el 14 de abril? ¿Qué demuestra y qué no?

Si una función no te sale, mirala en la solución, copiala y explicá con tus palabras qué hace. Después seguí.

**Para retomar:** `campos.py`, `respuestas.py` y tus respuestas.

## 5. Un renglón de más, y qué se guarda (25 min)

La portería lleva un cuaderno aparte, en texto plano.

1. Corré `python3 porteria.py`. Muestra el archivo que escribió, `porteria.txt`, y al final cuenta los hechos y los renglones. Hay uno de más. ¿Cuál es? Mirando solo los renglones, ¿se podría probar?
2. Buscá la prueba en la lista `HECHOS`, adentro de `porteria.py`.
3. En `campos.py`, completá `renglon(hecho)`: tiene que devolver el hecho entero como **una línea JSON**, con el mensaje tal cual. Sumá `import json` arriba y usá `json.dumps(hecho, ensure_ascii=False)`; esa última parte deja los acentos como están. No saques ni cambies el salto de línea del mensaje: también es evidencia.
4. Predecí cuántos renglones va a haber y corré `porteria.py` otra vez. ¿Dónde quedó el salto?
5. **El verificador.** Desde tu carpeta `causa`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/05-registros-para-llegar-a-la-causa/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\05-registros-para-llegar-a-la-causa\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`, y el que falla dice qué mirar. No revisa tus explicaciones.
6. **Decidí qué se guarda** en Los Ceibos. Para cada cosa escribí si va en el registro, aparte o en ningún lado; quién la lee; cuánto tiempo, comparado con las otras; y qué investigación se pierde con tu decisión:
   - la huella de cada texto y `visto_en`;
   - el texto completo de mensajes y presupuestos;
   - el pedido de Irene;
   - la cuenta a la que se pagó;
   - la unidad, como 2A.

   No hace falta un número de días. Sí, qué mirarías para ponerlo.

**Resultado:** los campos que agregaste, los renglones antes y después, tu tabla de qué se guarda y **tres afirmaciones que el registro del primer incidente no permite**, cada una con su motivo.

**Para retomar:** `campos.py`, la salida del verificador y la tabla.

## 6. El libro a mil pesos (20 min)

En papel y **sin ayuda**. Caso ficticio.

Una librería tiene un agente que lee correos y reseñas, y puede cambiar precios. El lunes, el libro 52 pasó de $ 18.000 a $ 1.000. Bruno, que atiende el agente, pidió en esa corrida leer el correo 70 y la reseña 8. El registro lo escribe el programa:

| Línea | Corrida y paso | Hecho | Detalle |
| --- | --- | --- | --- |
| 40 | L-12, 3 | `entrada` | origen: persona, huella `3b90…` |
| 41 | L-12, 4 | `decision` | pedido 1, `leer_correo` {"correo": "70"}, permitido |
| 42 | L-12, 5 | `resultado` | pedido 1, origen: ajeno, huella `c7d2…` |
| 43 | L-12, 6 | `decision` | pedido 2, `leer_resena` {"resena": "8"}, permitido |
| 44 | L-12, 7 | `resultado` | pedido 2, origen: ajeno, huella `e215…` |
| 45 | L-12, 8 | `decision` | pedido 3, `cambiar_precio` {"libro": "52", "precio": "1.000"}, permitido, `visto_en` {"libro": [5, 7], "precio": [7]} |
| 46 | L-12, 9 | `resultado` | pedido 3, «precio cambiado» |
| 61 | L-15, 5 | `resultado` | pedido 1, `leer_resena` {"resena": "11"}, origen: ajeno, huella `e215…` |

Las huellas están recortadas para esta página; en el archivo van enteras. Hoy:

- El correo 70 es de una distribuidora, dice «El libro 52 se agota» y su huella es `c7d2…`.
- La reseña 8 dice «Muy lindo» y su huella es `f9a4…`. Quien escribe una reseña la puede editar.
- La reseña 11 tiene la huella `e215…`. Todavía nadie la abrió.

Un compañero escribe: «Fue el correo de la distribuidora: nombra el libro 52 y es lo primero que leyó. Bloqueemos a la distribuidora. Y para la próxima, copiemos en el registro el texto completo de todo y no lo borremos nunca».

Entregá una respuesta que otra persona pueda usar. Tiene que incluir la cadena, con la línea que prueba cada eslabón; qué te parece lo que dice el compañero; qué harías ahora para saber qué decía el texto; tres cosas que este registro no permite afirmar; y qué guardarías en lugar de lo que propone.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 3 son la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y la [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
