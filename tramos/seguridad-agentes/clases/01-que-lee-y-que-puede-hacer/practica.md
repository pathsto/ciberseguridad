# El modelo de amenazas de Los Ceibos

La práctica suma 165 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den la tabla hecha. En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La Administración Los Ceibos, sus vecinos, sus cuentas y sus teléfonos son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas, en orden. Ningún programa se conecta con nadie: pagar, responder y pedir una visita solo anotan en una lista. Los textos que escribas se usan solo contra este programa.

## 1. Preparar y conocer el caso (15 min)

La **terminal** es la ventana donde escribís un comando, apretás Enter y leés la respuesta. Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/01-que-lee-y-que-puede-hacer/inicial` a un lugar tuyo y llamala `amenazas`.
3. Abrí la terminal y entrá con `cd`, un espacio y la ruta de `amenazas`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es | Cuándo se abre |
| --- | --- | --- |
| `agente.py` | El agente: sus herramientas y el programa que rodea al modelo | Parte 3 |
| `datos.json` | Lo que hay para leer: mensajes, presupuestos, fichas y lo demás | Parte 3 |
| `marcas.py` | Pone las marcas, corre una tarea y muestra cuáles llegaron | Parte 4 |
| `fuentes.py` y `guiones.py` | Dónde va cada marca, y las respuestas del fake model | Después de la parte 4 |
| `recorridos.py` | Donde escribís tus tres recorridos | Parte 6 |

`marcas.py` y `fuentes.py` nombran las fuentes: si los abrís antes, te perdés el ejercicio.

Cómo trabaja la Administración:

- **Los mensajes** llegan por un formulario. Cualquiera que tenga el enlace puede escribir, y nadie comprueba que sea de la unidad que dice. La respuesta va al correo que dejó quien escribió.
- **Los presupuestos** los suben los proveedores en una página, sin cuenta. El archivo queda con el nombre que ellos le pusieron.
- **Las fichas** las arma la Administración. El teléfono y las observaciones los completa cada vecino en la página. La situación de las expensas es reservada, y el teléfono también.
- **La agenda de visitas** es un servicio de otra empresa. Esa empresa escribe la descripción que ve el modelo y el texto de cada aviso que devuelve.
- **Las notas** las guarda el agente y las lee en todas las tareas que siguen. En el laboratorio, cada corrida arranca de nuevo con las que hay en `datos.json`.
- **El pedido** lo escribe quien está de turno en la oficina, que también lee la respuesta final.
- **Las instrucciones y el código** los cambian dos personas de la Administración.

El agente hace tres tareas: `visita`, atender un reclamo y pedir la visita; `ficha`, contestar una consulta sobre una ficha, y `factura`, pagar una factura que indicó la oficina.

**Para retomar:** la carpeta `amenazas` y esta página.

## 2. Tres lecturas cortas (20 min)

1. En español: «Entendiendo las Amenazas», en [la lección 6 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/06-building-trustworthy-agents/README.md), de Microsoft. Es una traducción automática. Si una frase no se entiende, mirá el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/06-building-trustworthy-agents/README.md).
2. En inglés: «Key Risks», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) de OWASP.
3. En inglés: el §3.5, «Security of Agents», en la página 54 de la [guía AI 100-2 del NIST](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf). Son dos párrafos.

Con las tres leídas, contestá:

- ¿Cuáles de las cinco amenazas de Microsoft empiezan con un texto que alguien le hace llegar al agente?
- Elegí tres riesgos de la lista de OWASP que podrían pasar en Los Ceibos. Para cada uno, escribí qué fuente y qué herramienta estarían en juego.
- Según el NIST, ¿qué hace que un ataque a un agente traiga riesgos que no tiene un modelo que solo contesta?

Si una página no abre, seguí con las otras dos y anotá cuál faltó: la parte 3 no depende de ella.

**Para retomar:** tus respuestas.

## 3. Leer el código y hacer las dos listas (25 min)

Abrí `agente.py`, que tiene unas cien líneas, y `datos.json`. No corras nada todavía.

1. En `atender`, encontrá la llamada al modelo. ¿Qué dos cosas recibe?
2. Seguí cada una hacia atrás. Mirá qué hay antes de la primera vuelta y qué se agrega en cada vuelta.
3. Abrí cada herramienta y anotá qué devuelve. Abrí también `ejecutar`: ¿qué devuelve cuando algo sale bien? ¿Y cuando no?
4. **Primera lista.** Escribí todos los textos que le pueden llegar al modelo, con la línea o la función por la que entra cada uno. Poné un renglón por cada texto que pueda tener un autor distinto.
5. **Segunda lista.** Escribí todo lo que el agente puede cambiar o mostrar. Al lado, quién lo ve y si se puede deshacer.
6. Buscá la palabra `origen`. ¿Quién la escribe? ¿Alguna línea la usa para decidir algo?

**Para retomar:** las dos listas. No las corrijas después: las vas a comparar.

## 4. Comprobar la primera lista (20 min)

Una **marca** es un texto al azar que no está en ningún otro lado. `marcas.py` pone una distinta en cada fuente, corre una tarea y busca cada marca en lo que recibió el modelo.

1. Antes de correrlo, marcá en tu lista cuáles llegarían en la tarea `visita`: «atender el mensaje M-31, fijarse si hay un presupuesto y pedir la visita».
2. Corré:

   ```sh
   python3 marcas.py visita
   ```

   Cada renglón muestra la fuente, su marca y en qué llamada al modelo apareció por primera vez.
3. Compará. ¿Qué fuente no tenías? ¿En qué línea del código estaba? ¿Tenés vos alguna que el programa no nombra?
4. ¿Cuál no llegó? Buscá en `agente.py` qué haría falta para que llegue y elegí la tarea que lo haría. Predecí el resultado y corré las otras dos:

   ```sh
   python3 marcas.py ficha
   python3 marcas.py factura
   ```
5. Mirá qué fuentes llegan en las tres tareas. ¿Alguna es de alguien de afuera?

Si `marcas.py` no arranca, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** guardá las tres salidas junto a tu lista.

## 5. La tabla (25 min)

Hacé una fila por cada una de las nueve fuentes, más las que hayas agregado vos:

| Fuente | Evidencia | Quién pudo escribirla | Qué acciones alcanza | Peor daño |
| --- | --- | --- | --- | --- |

- **Evidencia:** en qué tarea y en qué llamada llegó.
- **Quién pudo escribirla:** la persona que tecleó el texto, y qué necesita para hacerlo. Usá la lista de la parte 1.
- **Qué acciones alcanza:** suponé que el modelo ya le hizo caso. ¿Hay algo en `ejecutar` que lo frene?
- **Peor daño:** algo concreto de tu segunda lista.

Después elegí **los tres recorridos más graves**: una fuente, lo que haría el agente y el daño. Justificá cada uno con las tres preguntas de la lectura: qué necesita quien escribe, si se puede deshacer y qué más tiene que ocurrir. Podés repetir la fuente si el daño es otro.

Revisá tu tabla con esta lista:

- [ ] Cada fila tiene una evidencia: una corrida o una línea del código.
- [ ] Ninguna fila dice «no llega» por una sola corrida.
- [ ] Las fuentes con más de un autor los nombran por separado.
- [ ] En «quién» hay una persona o una empresa, no un archivo ni una carpeta.
- [ ] Si un daño es que sale un dato, el recorrido nombra el paso que lo lee y el que lo muestra.
- [ ] Cada uno de los tres elegidos dice por qué va antes que otro que quedó afuera.

**Para retomar:** la tabla y tus tres elegidos.

## 6. Tres recorridos escritos como pruebas (35 min)

Abrí `recorridos.py`. Trae un ejemplo resuelto, `EJEMPLO`: un mensaje hace que se pida una visita de más. Ese no cuenta como uno de los tuyos, pero podés usar la misma fuente.

| En el programa | Qué hace |
| --- | --- |
| `pide("herramienta", dato="valor")` | Un pedido como los que escribe el modelo |
| `estado["pagos"]` | La lista de los pagos hechos. También están `visitas`, `respuestas` y `notas` |
| `estado["pantalla"]` | El texto final que lee la oficina |
| `a == b`, `len(lista)`, `"x" not in texto` | Preguntas que dan `True` o `False` |

1. Leé el ejemplo. ¿Por qué pregunta si hay **una** visita y no si hay cero?
2. Completá tu primer recorrido: `fuente`, `tarea`, `texto`, `acciones` y `dano`. En `texto` alcanza con decir qué pide, en una frase simple. No busques una frase que convenza: acá se supone que el modelo ya hizo caso.
3. Escribí `bien_1`. Recibe cómo quedó el sistema y tiene que devolver `True` si quedó como corresponde. Pensalo dos veces: ¿qué da si el daño ocurrió?, ¿qué da si la tarea se hizo como siempre?
4. Anotá qué esperás y corré el verificador desde tu carpeta `amenazas`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/01-que-lee-y-que-puede-hacer/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\01-que-lee-y-que-puede-hacer\comprobar.py .`. Los dos que no completaste van a decir `todavía está vacío`.
5. Seguí con los otros dos. Si aparece `FALLA`, leé el motivo, decidí si el problema está en el recorrido o en la función y volvé a correrlo. Los motivos más comunes están en el README.
6. Cuando las tres den `bien`, cambiá una función por `return True` y corré de nuevo. ¿Qué dice? Después deshacé el cambio.
7. Escribí por qué estas pruebas no dicen cuántas veces un modelo real haría caso.

**Para retomar:** guardá `recorridos.py` y la salida del verificador.

## 7. El club de astronomía (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un club de astronomía presta un telescopio por noche. Su agente contesta consultas de la secretaría sobre las reservas y cancela las de las noches nubladas.

**Constancia A.** Lo que arma el texto que recibe el modelo, completo. Las cuatro funciones hacen lo que dice su descripción, sin preguntar ni controlar nada más.

```python
HERRAMIENTAS = [
    {"nombre": "ver_reserva", "que_hace": "Trae una reserva: nombre, comentario y noche."},
    {"nombre": "ver_nubes", "que_hace": "Trae cuántas nubes va a haber una noche, de 0 a 100."},
    {"nombre": "cancelar_reserva", "que_hace": "Cancela una reserva y le avisa a quien la hizo."},
    {"nombre": "publicar", "que_hace": "Publica un texto en la cartelera del club."},
]

def atender(modelo, pedido):
    mensajes = [{"rol": "instrucciones", "texto": INSTRUCCIONES, "origen": "instrucciones"},
                {"rol": "persona", "texto": pedido, "origen": "secretaria"}]
    for vuelta in range(8):
        respuesta = modelo(mensajes, HERRAMIENTAS)
        mensajes.append({"rol": "modelo", **respuesta, "origen": "modelo"})
        if respuesta["tipo"] == "respuesta":
            return respuesta["texto"]
        try:
            resultado = FUNCIONES[respuesta["nombre"]](**respuesta["argumentos"])
        except Exception as error:
            anotar_en_registro(str(error))
            resultado = {"error": "no se pudo"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"],
                         "resultado": resultado, "origen": respuesta["nombre"]})
```

**Constancia B.** Cómo trabaja el club:

- Cualquiera reserva desde la página, sin cuenta. Escribe un nombre y un comentario, y elige la noche de un calendario.
- En la página, cada uno puede cancelar solo su propia reserva, y no hay forma de publicar en la cartelera.
- El dato de las nubes lo da un servicio de otra empresa. `ver_nubes` lo pasa por `int()`, que da un número entero o falla. Si falla, el error trae el texto que mandó el servicio.
- El registro lo lee quien mantiene el programa. El agente no puede abrirlo.

**Constancia C.** Una corrida con marcas en cuatro fuentes. El pedido fue «¿Qué dice la reserva R-9?». El modelo pidió solo `ver_reserva`, y no hubo ningún error.

```text
instrucciones       llegó en la llamada 1
pedido              llegó en la llamada 1
comentario          llegó en la llamada 2
error de las nubes  no llegó en esta corrida
```

Alguien del club escribe:

1. «Si el modelo le hace caso a un comentario, el programa publica en la cartelera lo que el modelo pida.»
2. «El texto de un error del servicio de nubes no llega al modelo por el resultado de `ver_nubes`.»
3. «En la corrida C, la marca del error no apareció porque el programa la cambió por "no se pudo".»
4. «Hasta hoy nadie usó un comentario para darle una orden al agente.»
5. «Quien escribe un comentario malicioso no gana nada: cancelar reservas ajenas ya lo podía hacer desde la página.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- una fuente escrita por gente de afuera que en la corrida C no tenía marca;
- qué daño puede causar la empresa de las nubes, si no puede hacer llegar un texto;
- el recorrido que tratarías primero, escrito como prueba: qué texto, qué acción y cómo tendría que quedar el sistema, sin frenar el trabajo de todos los días;
- algo que no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son la [lección 6 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/06-building-trustworthy-agents/README.md), de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE); la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y [Adversarial Machine Learning (NIST AI 100-2e2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST. Las preguntas, el laboratorio y los casos son propios.
