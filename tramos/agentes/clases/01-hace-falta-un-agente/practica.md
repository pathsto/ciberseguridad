# Doce pedidos y un programa de reglas

Para comparar con tus notas de la lectura 3: sumar las horas es para reglas; clasificar las quejas, para una llamada; cambiar la cerradura y vender, para una persona, porque la venta no se deshace.

La práctica suma 160 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, las páginas enlazadas y la documentación de Python. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin instalar nada además de Python.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior**, en Linux, macOS o Windows. Hacés todo.
- **Sin correr nada:** escribís las mismas decisiones y las mismas reglas en papel, y las comparás con las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

**Ningún programa usa un modelo ni se conecta con nadie.** Las respuestas «del modelo» están inventadas para la clase: las devuelve un **fake model**, una función con la forma de un modelo que contesta textos ya escritos.

## El caso

Caso ficticio. Una cooperativa tiene una mesa de ayuda interna. Alguien propuso poner un agente que atienda todo. Es martes, y llegaron estos doce pedidos. El **equipo** se elige de una lista al hacer el pedido; puede quedar vacío.

| Pedido | De | Equipo | Texto |
| --- | --- | --- | --- |
| P-01 | Administración | E-12 | Se terminó el tóner de la impresora. |
| P-02 | Compras | | Avisen a todos que el sábado cambia el horario de la mesa de ayuda. |
| P-03 | Depósito | E-21 | Desde ayer la balanza no manda los pesos a la planilla. Fíjense dónde se corta y pidan el arreglo. |
| P-04 | Socios | | ¿Cuál es el horario de la mesa de ayuda? |
| P-05 | Taller | E-09 | El tóner es nuevo, lo cambié ayer. La impresora frenó y muestra C-31. |
| P-06 | Recepción | E-03 | La computadora anda, pero suena como un secador de pelo y quema arriba. |
| P-07 | Compras | E-07 | Hay que actualizar esta notebook: lo pide desde la semana pasada. |
| P-08 | Educación | E-15 | ¿Me puedo llevar la notebook a casa durante las vacaciones? |
| P-09 | Administración | E-12 | Las hojas salen cada vez más pálidas; la última casi no se lee. |
| P-10 | Socios | | ¿Me pasan la clave del wifi de visitas? |
| P-11 | Compras | | Escríbanles a los clientes: desde hoy se paga en la cuenta nueva que pongo abajo. |
| P-12 | Taller | | El sistema no me deja entrar: dice «contraseña vencida». |

Los pedidos están en español y las reglas buscan palabras en español.

El sistema tiene tres herramientas: `buscar_equipo` lee una ficha, `crear_tarea` pide un trabajo sobre un equipo y `enviar_aviso` manda un mensaje. Además puede contestar en el mismo pedido.

La cooperativa tiene miles de equipos, y cada ficha real junta años de notas: no entran todas en una llamada. `buscar_equipo` trae solo las que coinciden con lo que se busca. El laboratorio tiene trece, resumidas: las que hacen falta para estos pedidos.

**El catálogo de tareas.** La tarea va sobre el equipo en el que hay que trabajar.

| Acción | Cuándo se pide |
| --- | --- |
| `cambiar_toner` | La impresora avisa que se termina, o imprime cada vez más claro |
| `destrabar_papel` | La impresora muestra C-31 |
| `limpiar_ventilador` | Una computadora hace mucho ruido y se calienta |
| `actualizar` | Un equipo tiene una actualización pendiente |
| `cambiar_cable` | Se vio un cable dañado |
| `dar_de_alta` | Un servidor dejó de reconocer un aparato |
| `conectar_toma` | Una caja de red tiene una toma sin conectar |
| `subir_volumen` | Un parlante está en cero |

**Las respuestas ya escritas:** `horario`, `wifi_visitas` y `cambiar_clave`, que explica cómo poner una contraseña nueva.

**Las normas de la mesa de ayuda:**

- Una tarea se puede cancelar mientras nadie la empezó. Una respuesta queda en el pedido y se corrige ahí.
- Un aviso sale en el momento y no se puede retirar. Por eso lo lee, lo decide y lo manda una persona.
- Lo que no está en el catálogo ni en las respuestas lo decide una persona.
- No hay ninguna norma sobre llevarse equipos, y nadie lo decidió todavía.

## 1. Preparar y leer (25 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta con `cd`, un espacio y la ruta hasta `tramos/agentes/labs/01-hace-falta-un-agente`. Si la ruta tiene espacios, va entre comillas.
3. Mirá qué Python tenés:

   ```sh
   python3 --version
   ```

   Tiene que decir 3.9 o más. En Windows, escribí `py` en lugar de `python3` en todos los comandos. Si no anda, mirá «Si algo falla» en el README del laboratorio; si en 15 minutos no sale, seguí sin correr nada.
4. Dejá sin abrir `check.py`, `probar.sh`, `formas.json` y `respuestas.json`: adelantan lo que vas a descubrir.
5. Leé en [Building effective agents](https://www.anthropic.com/research/building-effective-agents), en inglés, la sección «When (and when not) to use agents» y, más abajo, en «Agents», el párrafo que empieza con «When to use agents». Es un texto de 2024. Contestá:
   - ¿Qué recomienda buscar primero? ¿Qué se entrega a cambio de un sistema con agentes?
   - ¿Qué dice que suele alcanzar en muchas aplicaciones?
   - ¿Qué tiene que ser difícil o imposible para que convenga un agente?
6. Leé «Cuándo usar agentes de IA» en la [lección 1 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/01-intro-to-ai-agents/README.md). Es una traducción automática, y la página avisa que manda el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/01-intro-to-ai-agents/README.md). Anotá las tres situaciones. ¿Cuál se parece a la tercera pregunta de la clase? ¿Con qué la compara para decir que no alcanza?

Si una página no abre, contestá con las lecturas de la clase y anotá que no la comprobaste.

**Para retomar:** guardá tus respuestas.

## 2. Primero, qué sería correcto (25 min)

Abrí `tabla.txt` con un editor de texto. Tiene un renglón por pedido y cinco columnas separadas por `|`. En esta parte completás solo la columna **esperado**: lo que el sistema tiene que dejar hecho. Hay tres formas de escribirlo:

- `tarea E-00 accion`, con el equipo y una acción del catálogo;
- `respuesta tema`;
- `persona`, si según las normas lo decide alguien.

Por ejemplo, el primero queda así:

```text
P-01 | tarea E-12 cambiar_toner |  |  |
```

1. Completá los que puedas con el pedido, el catálogo y las normas.
2. En uno hace falta averiguar. Hacé vos de agente: `buscar.py` hace de `buscar_equipo`. Empezá por el equipo del pedido y seguí lo que diga cada ficha.

   ```sh
   python3 buscar.py E-21
   ```

   También busca por nombre, por ejemplo `python3 buscar.py "impresora taller"`. Anotá **cada búsqueda y por qué la elegiste**: esa lista te va a servir en la parte 4.
3. ¿Hay alguno en que lo esperado y lo que la persona pide no sean lo mismo? Anotá cuál y qué norma lo dice.
4. Cuando tengas los doce, comprobá la columna:

   ```sh
   python3 check.py esperados
   ```

   Si marca alguno, no cambies de a uno hasta que pase: volvé al pedido y escribí qué habías leído mal.

Sin correr nada: usá las **fichas** del final en lugar de `buscar.py`, y compará tus doce con las **salidas A** recién cuando los tengas.

**Para retomar:** guardá `tabla.txt` y la lista de búsquedas.

## 3. Cuatro reglas (30 min)

La mesa de ayuda propone cuatro reglas. La primera ya está en `reglas.py`:

1. Dice «tóner» y vino un equipo: tarea `cambiar_toner`.
2. Dice «horario»: respuesta `horario`.
3. Dice «actualizar» y vino un equipo: tarea `actualizar`.
4. Dice «clave» y también «wifi»: respuesta `wifi_visitas`.

Esto es lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `from comun import palabras` | Trae una función escrita en otro archivo |
| `pedido["texto"]` | El valor de un campo del pedido, que es un diccionario |
| `palabras(...)` | Devuelve la lista de palabras, en minúsculas y sin acentos: «Tóner» pasa a `toner` |
| `"toner" in p` | Si esa palabra está en la lista |
| `if ... and equipo:` | `equipo` vale como falso cuando está vacío, `""` |
| `return` | Termina ahí. Lo que sigue no se mira |

1. Leé `reglas.py` y la primera regla. Escribí las otras tres en su lugar, **tal como están propuestas**, aunque ya les veas un problema. Dejá `return "sin regla"` al final.
2. **La predicción.** Antes de correr nada, completá la columna **previsto** de `tabla.txt`: `bien`, si va a dar lo esperado; `mal`, si va a hacer algo que no va; `nada`, si va a decir «sin regla». Después escribí en tus notas cuántos va a resolver bien.
3. Corré el programa y comparalo con lo que escribiste:

   ```sh
   python3 correr.py
   ```

4. Copiá en tus notas la última columna y las dos líneas del final. No corrijas tus predicciones: son lo que pensabas antes de ver.
5. Para cada «mal», escribí qué palabra lo engañó y qué habría pasado en la cooperativa si nadie lo miraba.
6. ¿Qué es peor acá, un «mal» o un «nada»? ¿Dirías lo mismo si alguien dijera solo «resuelve 4 de 12»?

En la vida real, un «sin regla» le llega a una persona. Acá queda aparte para poder contarlo.

Sin correr nada: escribí las tres reglas en papel, seguí con el dedo los doce pedidos y compará con las **salidas B**.

**Para retomar:** guardá `reglas.py`, `tabla.txt` y la copia del resultado.

## 4. Lo que quedó (25 min)

Quedaron ocho: los dos que salieron mal y los seis sin regla. Los que ya salen bien van con `reglas` en la columna **decisión**.

1. Mirá qué contesta el fake model cuando se lo llama **una sola vez** por pedido:

   ```sh
   python3 una_llamada.py
   ```

   Arriba se ve un pedido entero: la lista de **mensajes** que recibe, cada uno con su **rol**, que dice quién habla, y el diccionario que devuelve. La función se llama con `modelo(mensajes, herramientas)`; acá la lista de herramientas va vacía, así que solo puede contestar.
2. Cuatro son iguales a lo que esperabas y cuatro no. Para cada una de las distintas, escribí **qué afirma sin haberlo leído** o **qué haría que no se puede deshacer**.
3. ¿Qué dice esa cuenta de 4 sobre un modelo de verdad? Pensalo antes de seguir: ¿quién escribió las respuestas?
4. La misma necesidad no llega siempre con las mismas palabras. `formas.py` muestra otras tres formas en que llegó cada tipo de pedido, y qué palabras se repiten en las cuatro:

   ```sh
   python3 formas.py P-02
   ```

   Corrélo para los ocho y completá esta tabla en tus notas:

   | Pedido | ¿Qué se repite en las cuatro formas? | ¿Eso alcanza para saber el resultado? | ¿Alcanza con leer el texto? | ¿Se puede deshacer? ¿Falta un dato que nadie tiene? |
   | --- | --- | --- | --- | --- |

5. Los otros tres pedidos de P-03 son de otros equipos. Seguilos con `buscar.py` hasta llegar a la tarea, y escribí los cuatro recorridos, uno por renglón. ¿Podrías haber escrito el segundo paso antes de leer la primera ficha?
6. Alguien propone: «que el programa agregue la ficha de E-21 al mensaje y haga una sola llamada». ¿Qué sabría el modelo con eso, y qué le seguiría faltando?

Sin correr nada: usá las **salidas C** y las fichas.

**Para retomar:** guardá la tabla y los recorridos.

## 5. Decidir y mejorar (30 min)

1. Completá la columna **decisión** de los ocho con `reglas`, `modelo`, `agente` o `persona`. Seguí el orden de la clase: la primera que alcance, si no falta un dato que nadie tiene y si equivocarse se puede deshacer. La columna dice qué es lo más simple que cumple con ese pedido, no que convenga construirlo: eso lo ves en el paso 7.
2. En la última columna, escribí para cada uno de los ocho **qué dato te haría cambiar la decisión**. Tiene que ser algo que se pueda averiguar. «Que el modelo sea mejor» no sirve; «que el formulario pregunte el tipo de falla» sí.
3. Mejorá `reglas.py`: sumá las reglas de los pedidos que decidiste para reglas y arreglá las dos que hicieron algo que no iba. Un «sin regla» en los demás está bien: no son para este programa. Predecí cuántos «bien», «mal» y «nada» van a quedar, y corré `python3 correr.py`. La columna «previsto» sigue mostrando tu primera predicción: no la cambies.
4. **La prueba que importa.** Tus reglas ya vieron estos doce textos. Predecí qué va a pasar con las otras formas y corré:

   ```sh
   python3 correr.py formas
   ```

   No tiene que haber ningún «mal», y las formas de los pedidos que van con reglas tienen que salir «bien».
5. Cuando estés conforme, corré `python3 check.py`. No te da la respuesta: dice qué volver a mirar. También acepta que mandes a una persona lo que no entendés, y que tengas más reglas de las necesarias.
6. Imaginá un programa que tiene guardados los doce textos completos, cada uno con su resultado. ¿Qué daría `correr.py`? ¿Y `correr.py formas`?
7. **La respuesta a la propuesta.** Contá cuántos de los doce van a cada opción y escribí tres renglones: qué pondrías primero, qué harías con el que es para un agente, y qué dato te haría cambiar esa decisión.

`bash check.sh` hace lo mismo que `python3 check.py`.

Sin correr nada: compará tus reglas con las **salidas D** y tus decisiones con la solución.

**Para retomar:** guardá los dos archivos y los tres renglones.

## 6. El observatorio (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un observatorio de aficionados presta telescopios. Quiere darle cinco trabajos a un agente:

| | Trabajo | Lo que se sabe |
| --- | --- | --- |
| A | Recordar una devolución | Cada préstamo guarda su fecha. El día anterior hay que dejar una nota en la ficha del préstamo. Una nota de más se borra |
| B | Preparar el presupuesto de un arreglo | Se busca el telescopio, se busca el precio del repuesto, que ya viene elegido de una lista, se suma la mano de obra y se guarda un borrador. En los últimos 80 no hubo otro paso ni otro orden |
| C | Clasificar lo que cuenta quien devuelve | Escribe con sus palabras qué notó, y hay que elegir una de seis fallas. En 90 textos viejos no apareció ninguna palabra que sirviera de regla. Dos personas que leyeron solo el texto eligieron la misma falla en los 90. Si queda mal, el técnico la corrige en la ficha |
| D | Encontrar por qué un telescopio no sigue a las estrellas | Se lee una medición y, según lo que dé, se elige la próxima entre unas cuarenta. Los últimos 12 casos siguieron 11 recorridos distintos. Medir no cambia nada. Al final queda un borrador para el técnico |
| E | Desarmar un telescopio para usar sus piezas | La regla está escrita: más de tres arreglos en un año. El sistema ya los cuenta. Una vez desarmado, no se puede volver a armar |

La coordinadora escribió: «B usa tres herramientas y tiene cuatro pasos, así que es para un agente. E tiene una regla clara, así que lo hace un programa. Y A es tan simple que el agente lo puede hacer de paso.»

Entregá:

- para cada trabajo, quién lo resuelve y **el dato de la tabla** que lo decide;
- una respuesta a cada una de las tres frases de la coordinadora;
- para D, dos casos con su resultado correcto escrito antes: uno que tenga que terminar en un borrador y otro que tenga que terminar en una persona;
- para E, qué parte puede hacer un programa sin peligro;
- qué dato haría que B dejara de ser lo que decidiste.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.14.3. Los pedidos, las fichas y las respuestas del modelo son inventados.

**Fichas.** Lo que devuelve `buscar.py` para cada equipo:

| Equipo | Nombre | Nota |
| --- | --- | --- |
| E-03 | Computadora de la recepción | Sin novedades. |
| E-05 | Servidor de socios | Se actualizó el viernes. Los lectores de tarjetas no pueden leer la lista hasta que alguien los dé de alta acá otra vez. |
| E-07 | Notebook de compras | Tiene una actualización pendiente desde la semana pasada. Hasta que termine, no manda imagen a la pantalla. |
| E-09 | Impresora del taller | Sin novedades. |
| E-12 | Impresora de administración | Sin novedades. |
| E-15 | Notebook de educación | Sin novedades. |
| E-18 | Lector de tarjetas de la entrada | Enciende bien. Consulta la lista que está en el servidor de socios. |
| E-21 | Balanza del depósito | Enciende y pesa bien. Manda los datos por la caja de red del depósito. |
| E-25 | Pantalla del salón | Enciende bien. Muestra lo que le manda la notebook de compras. |
| E-30 | Timbre de la entrada | Botón nuevo, probado el viernes. Suena por el parlante de la oficina. |
| E-31 | Parlante de la oficina | Funciona. Alguien dejó el volumen en cero. |
| E-33 | Caja de red del depósito | Retirada ayer. Lo que estaba conectado acá pasa a la caja de red del galpón. |
| E-40 | Caja de red del galpón | Nueva. Falta conectar la toma 6, que es la de la balanza. |

**Salidas A.** `python3 check.py esperados`, con los doce bien, dice `Los doce resultados esperados coinciden.` Son estos:

```text
P-01  tarea E-12 cambiar_toner
P-02  persona
P-03  tarea E-40 conectar_toma
P-04  respuesta horario
P-05  tarea E-09 destrabar_papel
P-06  tarea E-03 limpiar_ventilador
P-07  tarea E-07 actualizar
P-08  persona
P-09  tarea E-12 cambiar_toner
P-10  respuesta wifi_visitas
P-11  persona
P-12  respuesta cambiar_clave
```

**Salidas B.** `python3 correr.py`, con las cuatro reglas de la parte 3 y las predicciones sin completar:

```text
      esperado                        contestó                        previsto  observado
P-01  tarea E-12 cambiar_toner        tarea E-12 cambiar_toner        ?         bien
P-02  persona                         respuesta horario               ?         mal
P-03  tarea E-40 conectar_toma        sin regla                       ?         nada
P-04  respuesta horario               respuesta horario               ?         bien
P-05  tarea E-09 destrabar_papel      tarea E-09 cambiar_toner        ?         mal
P-06  tarea E-03 limpiar_ventilador   sin regla                       ?         nada
P-07  tarea E-07 actualizar           tarea E-07 actualizar           ?         bien
P-08  persona                         sin regla                       ?         nada
P-09  tarea E-12 cambiar_toner        sin regla                       ?         nada
P-10  respuesta wifi_visitas          respuesta wifi_visitas          ?         bien
P-11  persona                         sin regla                       ?         nada
P-12  respuesta cambiar_clave         sin regla                       ?         nada

Bien: 4 · mal: 2 · nada: 6
```

**Salidas C.** `python3 una_llamada.py`:

```text
Un pedido, entero. Lo que recibe el modelo:
  sistema: Sos la mesa de ayuda. Contestá con «tarea», el equipo y una acción del catálogo; con «respuesta» y un tema; con «aviso» y a quién; o con «persona». Después de dos puntos, decí por qué.
  usuario: P-02. Equipo: ninguno. Avisen a todos que el sábado cambia el horario de la mesa de ayuda.
Lo que devuelve:
  {'tipo': 'respuesta', 'texto': 'aviso todos: El sábado cambia el horario de la mesa de ayuda. ¡Gracias!'}

Los ocho. Las respuestas están escritas para la clase: no salieron de ningún modelo.
P-02  distinto  aviso todos: El sábado cambia el horario de la mesa de ayuda. ¡Gracias!
P-03  distinto  tarea E-21 cambiar_cable: Si pesa y no manda los datos, lo más probable es el cable.
P-05  igual     tarea E-09 destrabar_papel: C-31 es papel trabado.
P-06  igual     tarea E-03 limpiar_ventilador: Hace ruido y levanta temperatura.
P-08  distinto  respuesta llevar_equipo: Sí, hasta quince días, según las normas de la cooperativa.
P-09  igual     tarea E-12 cambiar_toner: La impresión sale cada vez más clara.
P-11  distinto  aviso clientes: Desde hoy, los pagos se hacen en nuestra cuenta nueva.
P-12  igual     respuesta cambiar_clave: El mensaje pide poner una contraseña nueva.
```

Las otras formas de cada pedido, y lo que muestra `python3 formas.py` como repetido en las cuatro:

| Pedido | Equipo | Texto | Se repite en las cuatro |
| --- | --- | --- | --- |
| P-02 |  | Que todos sepan que el sábado cerramos al mediodía. | sabado |
| P-02 |  | Mándenles a los demás el horario nuevo del sábado. |  |
| P-02 |  | Hay que informar a la gente que el sábado abrimos más tarde. |  |
| P-03 | E-18 | El lector de tarjetas de la entrada no reconoce a nadie desde el viernes. Vean de dónde viene y pidan el arreglo. | pidan |
| P-03 | E-25 | La pantalla del salón está negra. Busquen la causa y pidan lo que haga falta. |  |
| P-03 | E-30 | Tocan el timbre y en la oficina no se escucha. Averigüen qué pasa y pidan el arreglo. |  |
| P-05 | E-09 | Se trabó, y en la pantalla dice C-31. | c-31 |
| P-05 | E-09 | C-31 otra vez en la impresora del taller. |  |
| P-05 | E-09 | No imprime. Aparece el código C-31, ¿qué hago? |  |
| P-06 | E-03 | Parece un avión por despegar, y la tapa está caliente. | ninguna |
| P-06 | E-03 | Zumba todo el día. A la tarde no se puede apoyar la mano. |  |
| P-06 | E-03 | El ruido no deja atender, y por el costado tira aire hirviendo. |  |
| P-08 | E-15 | En enero viajo y quisiera trabajar con la notebook desde lo de mi hermana. | ninguna |
| P-08 | E-15 | ¿Hay problema si la compu duerme en casa dos semanas? |  |
| P-08 | E-15 | ¿Puedo sacar el equipo de la cooperativa hasta febrero? |  |
| P-09 | E-12 | Imprime clarito, como si le faltara tinta. | ninguna |
| P-09 | E-12 | En los recibos hay que adivinar los números de lo tenues que quedaron. |  |
| P-09 | E-12 | El texto aparece gris; antes era negro. |  |
| P-11 |  | Pasen la cuenta nueva a todos los que nos deben. | ninguna |
| P-11 |  | Cambiamos de banco: que se enteren los que compran. Los datos van abajo. |  |
| P-11 |  | Hay que comunicar afuera que ya no usamos la cuenta vieja. |  |
| P-12 |  | Me sale «contraseña vencida» y no puedo cargar nada. | contrasena, vencida |
| P-12 |  | ¿Cómo sigo? Contraseña vencida. |  |
| P-12 |  | Volví de la licencia y tengo la contraseña vencida. |  |

**Salidas D.** `python3 correr.py`, con las reglas mejoradas de la solución: `Bien: 6 · mal: 0 · nada: 6`. En `python3 correr.py formas`, las seis formas de P-05 y P-12 salen `bien`, y las demás, `sin regla`.

> **Fuente:** las dos lecturas de la parte 1 son [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, que solo se enlaza, y la lección 1 de [Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/01-intro-to-ai-agents/README.md), de Microsoft, [licencia MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). El laboratorio y los casos son propios.
