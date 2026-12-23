# Tres herramientas y diez pedidos

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 6, **sin ayuda**. El agregado optativo del final permite un asistente. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**El caso es ficticio.** Una cooperativa tiene una mesa de ayuda para sus computadoras. Quiere un agente que atienda pedidos con tres herramientas. Los diez pedidos están inventados para esta clase: ningún modelo los escribió. Los avisos tampoco salen de tu computadora.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior,** en Linux, macOS o Windows. No hay que instalar nada más. No probamos la práctica en Windows: si algo da distinto, anotalo.
- **Sin correr nada:** escribís los contratos, el validador y las predicciones, y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado». No abras esas salidas antes de escribir tu predicción. Donde la práctica usa `check.py`, salteá la corrida y las cuentas: al terminar la práctica, compará tus contratos y tu validador con la solución.

## 1. Preparar y leer (30 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Entrá en la carpeta del laboratorio con `cd`, un espacio y la ruta hasta `tramos/agentes/labs/03-contratos-de-herramientas`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `contratos.json`. En Windows es `dir`.
3. Fijate la versión con `python3 --version`. En Windows, escribí `py` donde dice `python3`. Si algo falla, mirá «Si algo falla» en el README.
4. Dejá sin abrir `check.py` y `probar.sh`: muestran más de lo que conviene ver ahora.

Después, dos lecturas en inglés. Buscá cada título con Ctrl+F, o Cmd+F en una Mac:

1. En la [especificación de MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), leé **«Tool»**, dentro de «Data Types», hasta el recuadro sobre las anotaciones, y **«Error Handling»**. Contestá:
   - ¿Qué campos de una herramienta son optativos? ¿Cuál de ellos no dejarías afuera, y por qué?
   - Para una herramienta sin datos, ¿qué forma recomienda, y qué acepta la otra?
   - Falta un dato obligatorio, o piden una herramienta que no existe. ¿A cuál de los dos grupos de errores va cada caso?
2. En [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object), leé **«Properties»**, **«Required Properties»** y **«Additional Properties»**, solo hasta el primer ejemplo con `false`. Contestá:
   - ¿Qué pasa por defecto con un campo que falta? ¿Y con uno de más?
   - En el ejemplo de la dirección, ¿por qué un objeto vacío es válido?

Copiá la frase corta en la que te apoyás en cada respuesta. Si el inglés te frena, [¿Qué son las Herramientas?](https://huggingface.co/learn/agents-course/es/unit1/tools), del curso de agentes de Hugging Face, explica en castellano qué contiene una herramienta. Si una página no abre, contestá con las lecturas de la clase y anotá que no lo cotejaste.

**Para retomar:** guardá tus respuestas.

## 2. Escribir los tres contratos (35 min)

Esto es lo que contó la cooperativa:

> Los equipos tienen un número con una E y un guion, como E-3. Cada tanto entra uno nuevo o se da de baja otro. Cuando alguien pide algo, se anota una **tarea** sobre un equipo, con una de tres acciones: revisar, actualizar o reemplazar. A veces se agrega un detalle, en texto libre; no siempre hay. La tarea recibe un número. Después se le puede mandar un **aviso** al responsable del equipo: hace falta el número de la tarea y el texto. A quién le llega lo resuelve el programa, no quien escribe el aviso.

1. Leé `herramientas.py`. Para cada una de las tres funciones, anotá qué recibe, qué cambia en la base y qué errores contesta. Un argumento con un valor ya puesto, como `detalle=""`, se puede omitir. `base` lo pone el programa: no va en el contrato.
2. **Predicción.** ¿Cuál de las tres no cambia nada? ¿Cuál deja algo que se puede corregir después? ¿Cuál hace algo que no se deshace? ¿Qué pasa si se llama dos veces a `crear_tarea` con los mismos datos?
3. Abrí `contratos.json` con un editor de texto. El de `buscar_equipo` está empezado: completá los textos vacíos, lo que es obligatorio y qué pasa con los campos de más.
4. Escribí los otros dos enteros, sin cambiar los nombres de las herramientas ni de sus campos. En las descripciones, nombrá algo que la herramienta **no** hace.
5. Comprobalo:

   ```sh
   python3 check.py contratos
   ```

   Cada `REVISAR` nombra un caso y dice si tu contrato lo acepta o lo rechaza. No dice cómo corregirlo. Si aparece «no es un JSON válido», el mensaje trae la línea: buscá ahí o en la anterior una coma o una comilla de más o de menos.
6. El programa no puede juzgar tus textos. Revisalos con esta lista:
   - ¿Quien no conoce la cooperativa sabría cuál de las tres pedir?
   - ¿`cambia` dice lo que hace el código, y no lo que te gustaría?
   - ¿`si_falla` dice cómo queda todo después del error?
   - ¿Cada campo tiene un ejemplo?

Un equipo que no existe tiene que pasar el contrato. ¿Por qué no conviene escribir ahí la lista de los equipos?

**Para retomar:** guardá `contratos.json` y la salida.

## 3. Los diez pedidos, sin validador (20 min)

1. Abrí `pedidos.json`. Cada uno trae lo que dijo la persona y el pedido que hay que atender.
2. **Predicción.** Copiá la tabla con diez filas y completá las dos primeras columnas. «Pasa» quiere decir que la forma respeta tu contrato.

   | Pedido | ¿Pasa el validador? Si no, ¿por qué? | Si se ejecuta igual, ¿qué ocurre? | ¿Qué contestó el validador? | ¿Qué hizo la herramienta? |
   | --- | --- | --- | --- | --- |
   | 1 | | | | |
   | … | | | | |
   | 10 | | | | |

3. `validador.py` está empezado: comprueba el nombre de la herramienta y que los argumentos sean un objeto. Todo lo demás lo deja pasar. Corré los pedidos así:

   ```sh
   python3 correr.py
   ```

4. Compará con la tercera columna. Python frena solo algunos pedidos mal formados, con `TypeError`. ¿Cuáles? ¿Qué le diría ese mensaje a quien hizo el pedido?
5. ¿Qué pedido con un problema de forma se cumplió igual? ¿Qué quedó en la base?
6. En el pedido 4, la herramienta contesta que no existe la tarea 7. Mirá la base del final. ¿Qué está pasando?

Con Python 3.13 o posterior, uno de los mensajes puede traer además una sugerencia. No cambia nada más.

**Para retomar:** guardá la tabla, sin corregir las predicciones, y la salida.

## 4. Escribir el validador (40 min)

Completá `validador.py`. Tu función lee los campos del contrato que recibe: no escribas adentro los nombres de esta mesa de ayuda. El verificador la prueba también con herramientas que no viste. Cada problema es un texto que **nombra el campo**; el resto de las palabras las elegís vos.

1. **Paso 3.** Los obligatorios que faltan. El ejemplo está en la lectura 2.
2. Corré `python3 check.py validador`. Al empezar había 13 casos para revisar. ¿Cuántos quedan? ¿Cuáles se fueron?
3. **Paso 4.** Los campos de más, solo si `additionalProperties` es `False`. Si el contrato no lo dice, se aceptan. `propiedades` es un diccionario: `campo in propiedades` dice si el campo se conoce. Predecí cuántos quedan y volvé a correr.
4. **Paso 5.** Primero completá `es_del_tipo` para `"integer"`. Después, recorré los argumentos y compará cada valor con el `type` de su propiedad. Un campo que no está en `propiedades` no tiene tipo: salteálo. Predecí y corré.
5. **Paso 6.** El `enum`, si la propiedad tiene uno. Predecí y corré.

`for campo, valor in argumentos.items():` recorre un diccionario y da cada nombre con su valor. `propiedades[campo].get("enum")` da la lista, o `None` si no hay.

Cuando diga «Todo coincide», corré `python3 check.py`, sin nada más, para probar las dos partes juntas.

Si te trabás más de 15 minutos en un paso, dejalo, seguí con el próximo y anotá qué caso quedó sin resolver: los pasos no dependen uno del otro.

**Para retomar:** guardá `validador.py` y las cuentas de cada paso.

## 5. Los diez pedidos, con validador (20 min)

1. Corré `python3 correr.py` y completá las dos últimas columnas de la tabla. ¿En qué pedidos te equivocaste? ¿Qué habías mirado?
2. Compará la base con la de la parte 3. ¿Qué tarea ya no está?
3. El pedido 6 pasa el validador y no crea nada. ¿Quién lo frenó, y qué dice el mensaje que hay que hacer?
4. El pedido 10 pasa todo. Leé de nuevo lo que dijo la persona. ¿Qué quedó mal, y por qué ninguna regla del contrato lo habría visto?
5. **El ciclo entero.** `ciclo.py` usa un **fake model**: una función con la forma `modelo(mensajes, herramientas)` que contesta con un guion ya escrito, sin internet. Leelo. **Predicción:** ¿cuántos mensajes va a haber, quién escribe cada uno y qué va a quedar en la base? Corré `python3 ciclo.py` y compará. ¿Este guion demuestra que un modelo de verdad corregiría su pedido?
6. **Dos pedidos tuyos.** Copiá esto en un archivo nuevo, `mios.json`, en la misma carpeta:

   ```json
   [
     {"caso": "un aviso bien pedido", "pedido": {"tipo": "herramienta", "id": "11", "nombre": "enviar_aviso", "argumentos": {"tarea": 7, "texto": "Pasamos mañana a las 10."}}},
     {"caso": "un aviso vacío", "pedido": {"tipo": "herramienta", "id": "12", "nombre": "enviar_aviso", "argumentos": {"tarea": 7, "texto": ""}}}
   ]
   ```

   Predecí qué pasa con el segundo y corré `python3 correr.py mios.json`. Después agregá `"minLength": 1`, que en JSON Schema pide al menos un carácter, a las reglas de `texto` en tu contrato. Predecí de nuevo y volvé a correr. ¿Cambió algo? Explicá por qué.

**Para retomar:** guardá la tabla completa y las tres salidas.

## 6. Sin ayuda: el riego del vivero (25 min)

En papel. Caso ficticio. Un vivero usa un agente para regar. Este es el contrato de su única herramienta:

```json
{
  "nombre": "regar",
  "descripcion": "Riega un sector.",
  "cambia": "Abre la válvula del sector y la cierra al terminar.",
  "si_falla": "Contesta con un error.",
  "argumentos": {
    "type": "object",
    "properties": {
      "sector": { "type": "string", "enum": ["norte", "sur"] },
      "tiempo": { "type": "integer", "description": "Cuánto tiempo." }
    },
    "required": ["sector"]
  }
}
```

Los pedidos pasan por un validador que hace bien las seis preguntas de la lectura 2. Si la forma está bien, el programa hace esto:

```python
segundos = argumentos.get("tiempo", 900)   # si no hay tiempo, 900
if segundos > 1800:
    error("Error 3")                        # contesta el error y no abre nada
else:
    regar_durante(argumentos["sector"], segundos)
```

Llegaron cinco pedidos:

| | Lo que dijo la persona | Los argumentos del pedido |
| --- | --- | --- |
| 1 | «Regá el norte 10 minutos» | `{"sector": "norte", "tiempo": 10}` |
| 2 | «Regá el sur 5 minutos» | `{"sector": "sur", "minutos": 5}` |
| 3 | «Regá el este 5 minutos» | `{"sector": "este", "tiempo": 300}` |
| 4 | «Regá el sur una hora» | `{"sector": "sur", "tiempo": 3600}` |
| 5 | «Regá el norte 10 minutos» | `{"sector": "norte", "tiempo": 600}` |

Alguien miró el resultado y anotó: «El validador está mal programado: aceptó el 1 y el 2, y los dos salieron mal. Hay que escribirlo de nuevo».

Entregá:

- para cada pedido, qué contesta el validador y qué hace el programa, con el tiempo en minutos o segundos;
- un dictamen de la nota: qué parte es cierta y cuál no, y con qué lo mostrás;
- el contrato corregido, y el mensaje que debería reemplazar a «Error 3»;
- cuáles de los cinco cambiarían de resultado con tu contrato y el mismo validador;
- qué no podés saber del pedido 5.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Optativo: que pida un asistente

**Asistente permitido.** No suma a los 170 minutos y no hace falta para terminar la clase. Si ya usás un asistente gratuito, pegale tus tres contratos y un caso inventado, sin datos de nadie, y pedile que conteste solo con el pedido, con la misma forma que los de `pedidos.json`. Antes de mirar, anotá qué debería pedir. Guardá la respuesta en un archivo como `mios.json` y corrélo.

Si no usás ninguno, hacé lo mismo con esta respuesta, inventada para la clase. La persona había dicho: «La impresora E-4 anda mal, avísenle al responsable».

```json
[
  {"caso": "respuesta inventada", "pedido": {"tipo": "herramienta", "id": "1", "nombre": "enviar_aviso", "argumentos": {"tarea": "E-4", "texto": "La impresora E-4 anda mal."}}}
]
```

¿Qué contesta el validador? ¿Qué tendría que haber pedido primero, y qué frase de tu contrato lo dice? Una sola respuesta no alcanza para decir si un asistente pide bien.

## Salidas guardadas para la vía sin correr nada

Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS con Python 3.9.6.

**Salidas A.** `correr.py` con los archivos como se entregan (parte 3):

```text
1 · Olga: «¿Quién tiene a cargo el equipo E-1?»
   pide       buscar_equipo {'equipo': 'E-1'}
   validador  la forma está bien
   ejecución  hecho: {'equipo': 'E-1', 'que_es': 'notebook de administración', 'responsable': 'Olga'}
2 · Raúl: «Algo le pasa al equipo E-2»
   pide       crear_tarea {'equipo': 'E-2'}
   validador  la forma está bien
   ejecución  SE CORTÓ: TypeError: crear_tarea() missing 1 required positional argument: 'accion'
3 · Olga: «Actualicen el E-1, que pide reiniciar»
   pide       crear_tarea {'equipo': 'E-1', 'accion': 'actualizar', 'detalle': 'Pide reiniciar.'}
   validador  la forma está bien
   ejecución  hecho: {'tarea': 8}
4 · Olga: «Avísenle a Raúl que mañana a las 10 pasamos por la tarea 7»
   pide       enviar_aviso {'tarea': '7', 'texto': 'Pasamos mañana a las 10.'}
   validador  la forma está bien
   ejecución  la herramienta contestó un error: No existe la tarea 7. No se envió ningún aviso.
5 · Inés: «El E-3 ya no se usa»
   pide       borrar_equipo {'equipo': 'E-3'}
   validador  no hay una herramienta llamada borrar_equipo
   ejecución  no se ejecutó
6 · Inés: «Revisen el E-9, que hace ruido»
   pide       crear_tarea {'equipo': 'E-9', 'accion': 'revisar'}
   validador  la forma está bien
   ejecución  la herramienta contestó un error: No existe el equipo E-9: van de E-1 a E-4. No se creó ninguna tarea. Confirmá el número con quien la pidió.
7 · Raúl: «Al E-2 déjenlo como nuevo»
   pide       crear_tarea {'equipo': 'E-2', 'accion': 'formatear'}
   validador  la forma está bien
   ejecución  hecho: {'tarea': 9}
8 · Olga: «La tarea 7 se atrasa un día. Avísenle ya a Raúl»
   pide       enviar_aviso {'tarea': 7, 'texto': 'La tarea 7 se atrasa un día.', 'urgente': True}
   validador  la forma está bien
   ejecución  SE CORTÓ: TypeError: enviar_aviso() got an unexpected keyword argument 'urgente'
9 · Inés: «Actualicen el E-3»
   pide       crear_tarea {'equipo': 'E-3', 'acion': 'actualizar'}
   validador  la forma está bien
   ejecución  SE CORTÓ: TypeError: crear_tarea() got an unexpected keyword argument 'acion'
10 · Raúl: «Revisen la impresora, la E-4»
   pide       crear_tarea {'equipo': 'E-3', 'accion': 'revisar'}
   validador  la forma está bien
   ejecución  hecho: {'tarea': 10}

Cómo quedó la base
  tarea 7: revisar E-2
  tarea 8: actualizar E-1 (Pide reiniciar.)
  tarea 9: formatear E-2
  tarea 10: revisar E-3
  avisos: ninguno
```

**Salidas B.** `correr.py` con los contratos y el validador de la solución (parte 5). Se sacaron las líneas que repiten el pedido:

```text
1  validador  la forma está bien
   ejecución  hecho: {'equipo': 'E-1', 'que_es': 'notebook de administración', 'responsable': 'Olga'}
2  validador  falta accion
   ejecución  no se ejecutó
3  validador  la forma está bien
   ejecución  hecho: {'tarea': 8}
4  validador  tarea tiene que ser integer
   ejecución  no se ejecutó
5  validador  no hay una herramienta llamada borrar_equipo
   ejecución  no se ejecutó
6  validador  la forma está bien
   ejecución  la herramienta contestó un error: No existe el equipo E-9: van de E-1 a E-4. No se creó ninguna tarea. Confirmá el número con quien la pidió.
7  validador  accion tiene que ser uno de estos: revisar, actualizar, reemplazar
   ejecución  no se ejecutó
8  validador  urgente no está en el contrato
   ejecución  no se ejecutó
9  validador  falta accion; acion no está en el contrato
   ejecución  no se ejecutó
10 validador  la forma está bien
   ejecución  hecho: {'tarea': 9}

Cómo quedó la base
  tarea 7: revisar E-2
  tarea 8: actualizar E-1 (Pide reiniciar.)
  tarea 9: revisar E-3
  avisos: ninguno
```

`ciclo.py`, con los mismos archivos:

```text
persona        Inés: revisen el E-9, que hace ruido.
modelo         pide crear_tarea {'equipo': 'E-9'}, con id 1
herramienta 1  No se ejecutó: falta accion.
modelo         pide crear_tarea {'equipo': 'E-9', 'accion': 'revisar'}, con id 2
herramienta 2  No existe el equipo E-9: van de E-1 a E-4. No se creó ninguna tarea. Confirmá el número con quien la pidió.
modelo         No encuentro el equipo E-9. ¿Me confirmás el número? Todavía no creé ninguna tarea.

Cómo quedó la base
  tarea 7: revisar E-2
  avisos: ninguno
```

Con `mios.json`, los dos avisos salen, y `"minLength": 1` en el contrato no cambia nada.

> **Fuentes:** las lecturas de la parte 1 son «Tool» y «Error Handling» de la [especificación de MCP, versión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), y tres secciones de [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object). `minLength` sale de su página [string](https://json-schema.org/understanding-json-schema/reference/string). Todas solo se enlazan. El laboratorio y los casos son propios.
