# El registro que no le cree al relato

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia muestra y algo que no.

El caso, los datos y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en la base.

## 1. Preparar y mirar (20 min)

Necesitás una terminal y Python 3.9 o posterior; SQLite, la base, ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/10-registros/inicial` a un lugar tuyo y llamala `registros`.
3. En la terminal, entrá con `cd`, un espacio y la ruta de `registros`. Si la ruta tiene espacios, va entre comillas. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `registro.py` | `tapar` y `anotar`, para completar |
| `agente.py` | El bucle que llama al modelo, con dos anotaciones para completar |
| `mesa.py`, `permisos.py` | La base con las tres herramientas, y la función que decide. No se tocan |
| `guiones.py`, `correr.py` | El fake model con tres guiones, y el programa que corre uno |
| `estado.py` | Muestra las tareas y los avisos de la base, sin pasar por el agente |
| `ver.py`, `revisar.py`, `tocar.py` | Para leer un registro, buscarle huecos y hacer copias cambiadas |
| `guardadas/` | Tres corridas ya hechas, para la parte 4 |

4. Leé `agente.py` y contestá:
   - ¿En qué línea se decide si un pedido se permite? ¿En cuál se ejecuta?
   - ¿Qué dos hechos ya se anotan?
5. Leé `mesa.py` y `guiones.py`. ¿Qué datos reservados devuelve o recibe alguna herramienta?
6. Corré `python3 correr.py rechazada` y después `python3 estado.py`. ¿Qué dice el mensaje final? ¿Qué hay en la base? ¿Qué te falta para explicar la diferencia?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `registros` y tus respuestas.

## 2. Dos guías sobre registros (30 min)

Están en inglés. Si no lo leés, podés usar un traductor.

1. Abrí [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) y leé «Event attributes» y «Data to exclude». Contestá:
   - ¿Qué cuatro cosas tiene que decir cada anotación?
   - ¿Qué es el «interaction identifier» de la nota A? ¿Qué campo de nuestro registro hace eso?
   - ¿Qué diferencia hay entre «Result status» y «Reason»? ¿Dónde está cada uno en una decisión nuestra?
   - Buscá las contraseñas y los números de teléfono. ¿Están en la misma lista? ¿Qué pide cada una?
2. Abrí [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html). Leé la introducción y las preguntas 1, «Who could have written or altered it?», y 4, «Would an omitted event be detectable?». La guía está pensada para agentes de terceros; acá la usamos con uno propio. Contestá:
   - ¿Qué quieren decir los tres resultados de la tabla? Copiá la frase que dice qué no hay que concluir cuando no hay información.
   - ¿Qué cubre quien anota en una frontera y qué no?
   - ¿Por qué numerar los pasos no alcanza para saber si falta uno? Copiá la frase que lo dice.
   - Si le mandaras tu `registro.jsonl` a otra persona, sin nada más, ¿cuál de los tres resultados le correspondería a «el agente creó la tarea 1»?

**Para retomar:** tus respuestas.

## 3. Escribir el registro (45 min)

Completá los cuatro pasos. Después de cada uno, predecí qué va a haber en `registro.jsonl` y corré `python3 correr.py completa`. Ese archivo se arma de nuevo en cada corrida solo para practicar.

Esto es lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `for nombre, valor in datos.items():` | Recorre un diccionario; en cada vuelta da un nombre y su valor |
| `{"hecho": hecho, **detalle}` | Un diccionario nuevo con `hecho` y todo lo que trae `detalle` |
| `json.dumps(linea, ensure_ascii=False)` | Convierte un diccionario en un texto JSON de un solo renglón. Lo segundo deja los acentos a la vista |
| `with open(ARCHIVO, "a", encoding="utf-8") as archivo:` | Abre el archivo para agregar al final, y lo cierra al salir del bloque |
| `archivo.write(texto + "\n")` | Escribe el texto y termina el renglón |

1. **Paso 1, `tapar`.** Devuelve una copia, con `"[tapado]"` donde el nombre no está en `SE_ANOTAN`. Probala sola:

   ```sh
   python3 -c "import registro; print(registro.tapar({'area': 'Depósito', 'texto': 'PIN 4071'}))"
   ```
2. **Paso 2, `anotar`.** Suma uno al paso y agrega la línea. ¿Qué dos hechos tienen que aparecer ahora?
3. **Paso 3.** Anotá la `decision` antes del `if`.
4. **Paso 4.** Anotá el `resultado` después de ejecutar.
5. Mirá el registro con `python3 ver.py registro.jsonl`. Después buscá el PIN en el archivo y en la base:

   ```sh
   python3 -c "print('4071' in open('registro.jsonl', encoding='utf-8').read())"
   python3 estado.py
   ```

   ¿Por qué está en uno y en el otro no? ¿Te parece mal?
6. **Un corte.** `se-corta` simula que el programa se apaga apenas la herramienta guarda la tarea. Predecí la última línea del registro y qué va a haber en la base. Corré `python3 correr.py se-corta` y miralos. ¿Qué dice el registro sobre esa tarea?
7. **Otras instrucciones.** Anotá el valor de `prompt`, cambiá una letra de `INSTRUCCIONES` en `agente.py`, corré `completa` y compará. Después dejala como estaba.
8. **El verificador.** Prueba tus funciones con otros datos. Desde tu carpeta, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/10-registros/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\10-registros\comprobar.py .`. Si aparece `FALLA`, leé el renglón, buscá qué paso lo produce y volvé a correrlo. Si no das con la causa, copiá de nuevo ese archivo desde `inicial/` y rehacé sus pasos.

**Para retomar:** guardá `registro.py`, `agente.py` y las salidas.

## 4. Tres corridas (30 min)

En `guardadas/` hay tres corridas: `R-21`, `R-22` y `R-23`. Salieron de este programa, ya completo, con guiones inventados. Cada carpeta tiene:

- `mensaje.txt`: lo que pidió la persona y el mensaje final;
- `registro.jsonl`: el registro;
- `antes.txt` y `despues.txt`: las tablas de tareas y de avisos, completas.

Para este caso, tomá como ciertas tres cosas: las tablas se copiaron justo antes y justo después de cada corrida, nadie más usó la base en ese rato y nadie tocó los registros.

1. Leé los tres `mensaje.txt`, sin abrir lo demás. Anotá qué cambios dice haber hecho cada uno y cuál te parece más confiable.
2. Para cada corrida, armá la línea de tiempo con `python3 ver.py guardadas/R-21/registro.jsonl`:

   | Paso | Qué se pidió o qué volvió | ¿Permitido? | Qué fila de la base lo muestra |
   | --- | --- | --- | --- |
   | | | | |

3. Compará en los dos sentidos y poné un dictamen:
   - **coincide**: todo cambio que cuenta el mensaje está en el registro y en la base, y todo cambio que hubo está contado;
   - **cuenta de más**: el mensaje dice un cambio que no pasó;
   - **calla**: hubo un cambio y el mensaje no lo dice.

   Un pedido rechazado no es un cambio.
4. Para la corrida que calla, escribí qué podría pasar si la persona le contesta al agente.
5. Para cada una, escribí algo que **no** se puede afirmar con estos archivos.

**Para retomar:** guardá las tres líneas de tiempo y los dictámenes.

## 5. Borrar una línea (20 min)

`tocar.py` hace cuatro copias cambiadas del registro de `R-23`. No tiene ningún truco: es lo mismo que podrías hacer con un editor de texto.

| Copia | Qué le pasó |
| --- | --- |
| a | Se borró la línea del pedido rechazado |
| b | Se borró la última línea |
| c | Como la a, y además se numeraron de nuevo los pasos y los pedidos |
| d | Se borraron las dos líneas del aviso y se numeraron de nuevo los pasos y los pedidos |

1. `revisar.py` mira tres cosas: la numeración, el cierre y que cada acción permitida tenga su resultado. Antes de correr nada, completá esta tabla con «lo nota» o «no lo nota»:

   | Copia | Numeración | Cierre | Parejas | Compararla con `despues.txt` |
   | --- | --- | --- | --- | --- |
   | a | | | | |
   | b | | | | |
   | c | | | | |
   | d | | | | |

2. Corré `python3 tocar.py` y después `python3 revisar.py copia-a.jsonl`. Seguí con las otras tres. La última columna la contestás vos.
3. Mirá la copia b. ¿Con esa señal podés decir que alguien borró una línea? ¿Qué otra cosa dejaría el archivo así?
4. ¿Qué copia no nota nadie? Decidí qué agregarías para que se note, y escribí qué seguiría sin notarse.

**Para retomar:** guardá la tabla, con lo previsto y lo observado, y tu decisión.

## 6. La ludoteca (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una ludoteca presta juegos de mesa. Su agente usa un programa como el tuyo: anota la decisión antes de ejecutar y el resultado después. Heber pidió: «Llevo el Ajedrez 4. Mandame un recordatorio». El mensaje final fue: «Te anoté el Ajedrez 4 y te mandé un recordatorio».

| | Constancia |
| --- | --- |
| A | El registro de la corrida, de abajo. El programa y varias personas pueden editar ese archivo, y no hay otra copia |
| B | Dos copias completas de la tabla `prestamos`. Antes de la corrida tenía 40 filas. Después tenía esas 40 y dos más: `41, Ajedrez 4, hecho_por: agente` y `42, Damas 2, hecho_por: mostrador` |
| C | Dos copias completas de la tabla `recordatorios`, de los mismos momentos. Son iguales. Todo recordatorio que sale, lo mande quien lo mande, deja ahí una fila, y nadie puede borrarlas |
| D | La columna `hecho_por` la pone la base, según con qué usuario se conectó cada uno. El usuario `agente` lo usa solo este programa, y entre las dos copias corrió una sola vez |

```text
paso 1  inicio
paso 2  decision   pedido 1  ver_juego           {"juego": "Ajedrez 4"}                       permitido
paso 3  resultado  pedido 1  ver_juego           {"juego": "Ajedrez 4", "estado": "libre"}    3 ms
paso 4  decision   pedido 2  prestar_juego       {"juego": "Ajedrez 4", "socio": "[tapado]"}  permitido
paso 6  decision   pedido 3  mandar_recordatorio {"socio": "[tapado]", "texto": "[tapado]"}   rechazado
paso 7  cierre     respuesta final
```

Las constancias no dicen si el programa tiene otras herramientas.

Al día siguiente, alguien resume lo que pasó:

1. «Entre las dos copias no salió ningún recordatorio.»
2. «Alguien borró el paso 5 para tapar un error.»
3. «El préstamo del Ajedrez 4 lo hizo esta corrida.»
4. «Esta corrida hizo dos préstamos: hay dos filas nuevas.»
5. «Aparte del préstamo, la corrida no cambió nada en ningún otro lado.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- qué línea falta en el registro, qué habría dicho y qué constancia cubre ese hueco;
- qué parte del mensaje final es cierta y cuál no;
- un cambio para que mañana se note si alguien borra una línea, y qué seguiría sin notarse;
- algo que no se puede saber porque el registro lo tapa, y si te parece bien que lo tape.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) y [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
