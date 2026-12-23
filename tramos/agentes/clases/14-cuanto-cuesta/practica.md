# Tres diseños y una cuenta

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, la [documentación de Python](https://docs.python.org/es/3/) y una calculadora. Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**, salvo la calculadora. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los precios, los tamaños y los registros son inventados: ningún modelo hizo esas corridas. En el programa, al modelo lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Ningún programa se conecta con nadie.

## 1. Preparar y mirar (15 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/14-cuanto-cuesta/inicial` a un lugar tuyo y llamala `costos-agente`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `costos-agente`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `precios.py` | Los precios inventados. No se toca |
| `bucle.py` | El agente con su fake model, que anota cuánto manda en cada llamada. No se toca |
| `vueltas.py` | Muestra lo que cuesta una tarea, vuelta por vuelta. No se toca |
| `registros.json` | Las treinta corridas de los tres diseños: diez tareas por diseño. No se toca |
| `tabla.py` | Compara los tres diseños. No se toca |
| `costos.py` | Las tres cuentas. Es el único que completás |

5. Leé `bucle.py` y contestá:
   - ¿En qué línea se calcula cuántos tokens entran? ¿Qué mensajes suma?
   - Después de cada pedido se agregan dos mensajes. ¿Cuántos tokens suman entre los dos?
   - ¿Qué parte del programa hace que la segunda llamada sea más larga que la primera?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `costos-agente` y tus respuestas.

## 2. Cuatro vueltas, y después ocho (40 min)

La mesa de ayuda de una cooperativa tiene un agente con tres herramientas: `buscar_equipo`, `crear_tarea` y `enviar_aviso`. Alguien pregunta cómo están tres equipos. El agente busca uno por vuelta y contesta en la cuarta. Usa el modelo `grande`: cada 1.000 tokens, la entrada cuesta 10 créditos y la salida, 50.

1. En papel, completá la tabla. La primera llamada lleva 600 tokens; el modelo escribe 50 en cada vuelta, y cada resultado ocupa 150:

   | Vuelta | Entrada | Salida | Costo |
   | --- | --- | --- | --- |
   | 1 | 600 | 50 | |
   | 2 | | 50 | |
   | 3 | | 50 | |
   | 4 | | 50 | |
   | **Total** | | | |

2. Otra persona pregunta por siete equipos: son ocho vueltas. **Sin hacer la cuenta**, escribí cuántos créditos creés que se suman a los de cuatro vueltas, y por qué.
3. En `costos.py`, escribí `costo_llamada`. Recibe una llamada, como `["grande", 600, 50]`, y los precios. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `modelo, entrada, salida = llamada` | Le pone un nombre a cada elemento de la lista |
   | `precios["grande"]["entrada"]` | Busca en un diccionario que tiene otro adentro: acá da 10 |

   Los precios son cada 1.000 tokens. Borrá la línea del `raise` cuando la escribas.
4. Escribí `costo_corrida`. Recibe un diccionario, y en `corrida["llamadas"]` está la lista de llamadas. Devuelve la suma, usando `costo_llamada`.
5. Corré la de cuatro y comparala con tu tabla, renglón por renglón:

   ```sh
   python3 vueltas.py 4
   ```

6. Ahora la de ocho, y comparala con tu predicción:

   ```sh
   python3 vueltas.py 8
   ```

7. Contestá: ¿cuánto se sumó? ¿Cuánto costaron las primeras cuatro vueltas y cuánto las últimas cuatro, si el modelo escribió lo mismo?

Si tu tabla y el programa dan distinto, buscá la primera vuelta que no coincide: la diferencia está ahí o en la entrada que arrastra.

**Para retomar:** `costos.py`, tu tabla y tu predicción.

## 3. Dos lecturas (25 min)

Abrí «Gestión de costos», en la [lección 10 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/10-ai-agents-production/README.md). Es una traducción automática; el original es «Managing Costs», en [inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md). Contestá:

- ¿Cuáles son las tres estrategias? Para cada una: ¿baja el precio de cada llamada o la cantidad de llamadas?
- ¿Qué dice que hay que armar para saber si un modelo chico alcanza?

Después abrí el §2 de [AI Agents That Matter](https://arxiv.org/html/2407.01502v1#S2), en inglés. Si no leés inglés, podés usar un traductor. Leé el §2.1 y los cuatro métodos simples del §2.2: modelos solos, *Retry*, *Warming* y *Escalation*. Del §2.3, leé solo el párrafo que empieza con “Agents differ drastically in terms of cost”. Contestá:

- ¿Qué pasa con los aciertos de AlphaCode cuando se reintenta mil veces, y un millón? ¿Qué queda escondido si solo se informa ese número?
- ¿Qué hace *Escalation*? Vas a ver un diseño parecido en la parte 5.
- ¿Qué costo cuenta esa sección? ¿Qué vamos a sumar nosotros?

Si alguna página no abre, seguí con lo que cuentan las lecturas 2 y 3 y anotá qué no pudiste leer.

**Para retomar:** tus respuestas.

## 4. La cuenta completa (30 min)

Cada renglón de `registros.json` es una corrida:

| Clave | Qué dice |
| --- | --- |
| `diseno`, `tarea` | Qué diseño fue y cuál de las diez tareas |
| `cumplida` | `true` si la base quedó como se pidió. Lo miró Rosa, que revisa cada tarea |
| `minutos` | Lo que tardó Rosa en revisarla |
| `segundos` | Lo que tardó el agente |
| `llamadas` | Modelo, entrada y salida de cada llamada |

En Python, `true` se lee como `True`.

1. Buscá la corrida del diseño `escalonado` con la tarea 2. En papel: ¿cuántas llamadas hizo con cada modelo y cuánto costó? El modelo `chico` cuesta 1 y 5 créditos cada 1.000 tokens. Ayuda: seis vueltas del `chico` son 6.600 tokens de entrada.
2. Escribí `resumir` en `costos.py`. Recibe las corridas de un diseño, los precios y lo que cuesta un minuto. Devuelve un diccionario con cinco claves: `modelo`, lo que costaron las llamadas de todas las corridas; `minutos`, los de revisión de todas las corridas; `cumplidas`, cuántas corridas dejaron la tarea hecha; `total`, el modelo más cada minuto a su precio; y `por_cumplida`, el total repartido entre las cumplidas. Antes de escribir, contestá en papel: ¿qué corridas entran en `modelo`, en `minutos` y en `cumplidas`?
3. Pensá qué pasa si no se cumplió ninguna: `por_cumplida` tiene que ser `None`, que en Python quiere decir «no hay valor». `if cumplidas:` es verdadero cuando `cumplidas` no es cero.
4. Corré el verificador. Prueba tus funciones con otros precios y otras corridas. Desde tu carpeta, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/14-cuanto-cuesta/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\14-cuanto-cuesta\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. Si aparece `FALLA`, leé qué esperaba, corregí y volvé a correrlo.

**Para retomar:** `costos.py` y la salida del verificador.

## 5. Comparar y elegir (35 min)

Los tres diseños atendieron las mismas diez tareas:

- **`chico`** usa solo el modelo chico. Si no termina, el programa lo corta en la vuelta 20.
- **`grande`** usa solo el modelo grande.
- **`escalonado`** prueba primero con el chico, hasta seis vueltas. Si el programa no encuentra en la base una tarea creada, empieza de nuevo con el grande.

Antes de probar, la cooperativa escribió su regla:

> Tiene que cumplir al menos 7 de las 10 tareas, y ninguna puede tardar más de 90 segundos. Entre los que cumplen las dos condiciones, elegimos el de menor costo por tarea cumplida. El minuto de Rosa cuesta 10 créditos.

1. Sin correr nada: ¿cuál va a ser el más barato por llamada? ¿Y por tarea cumplida? Escribí por qué.
2. Corré y pasá la tabla a tus notas:

   ```sh
   python3 tabla.py
   ```

   `demora del medio` es la mediana: la mitad de las corridas tardó eso o menos.
3. Ordená los diseños por costo por llamada y después por costo por tarea cumplida. ¿Qué cambió de lugar? Buscá en `registros.json` las corridas del `chico` que fallaron y explicá con ellas por qué llamadas tan baratas suman tanto.
4. La tarea 6 del `escalonado` no se cumplió y nunca pasó al modelo grande. El programa encontró una tarea creada, pero era para otro equipo. ¿Quién se dio cuenta y dónde aparece eso en la tabla?
5. **Sacar las que fallaron.** Predecí qué diseño queda más barato si `resumir` se saltea las corridas no cumplidas. En `costos.py`, agregá estas dos líneas al comienzo del `for`, corré `tabla.py` y compará. Van con la misma sangría que las otras líneas de adentro del `for`:

   ```python
   if not corrida["cumplida"]:
       continue
   ```

   `continue` pasa a la corrida siguiente. Si no usaste un `for` que recorra `corridas`, sacá esas corridas de la manera que corresponda en tu función. Después dejala como estaba y corré otra vez el verificador.
6. Aplicá la regla de la cooperativa y escribí tu elección.
7. **El valor que la cambia.** ¿A qué diseño le conviene que el minuto sea más caro? Probá con tres precios, por ejemplo:

   ```sh
   python3 tabla.py 0
   python3 tabla.py 5
   python3 tabla.py 20
   ```

   Con el gasto en modelo y los minutos por tarea cumplida de los dos que cumplen la regla, calculá en papel en qué precio empatan. Comprobalo con un valor apenas más bajo y otro apenas más alto.
8. **Lo que quedó afuera.** Las tareas que fallaron las hace Rosa a mano, y tarda 10 minutos en cada una. Sumalos al total de los dos diseños que cumplen la regla. Como ahora quedan hechas las diez, comparalos por ese total. ¿Cambia la elección? ¿En qué precio del minuto empatan ahora?
9. ¿Qué elegirías si la condición de demora fuera de 60 segundos?

**Para retomar:** la tabla, tu elección y los valores que la cambian.

## 6. El taller de bicicletas (20 min)

En papel, con calculadora y **sin otra ayuda**. Caso ficticio.

Un taller probó dos diseños de un agente que anota turnos en la agenda. Cada uno atendió los mismos 40 pedidos. El minuto de revisión cuesta 10 créditos. Antes de probar, escribieron: «Tiene que cumplir al menos 22 de 40. Entre los que lleguen, el de menor costo por tarea cumplida».

| | Uno | Dos |
| --- | --- | --- |
| Llamadas | 240 | 120 |
| Gasto en modelo | 360 | 840 |
| Minutos de revisión | 48 | 35 |
| Cumplidas, según el informe | 32 | 35 |

Al pie del informe hay dos notas:

- «En Dos, contamos los turnos que quedaron bien en la agenda.»
- «En Uno, contamos las veces que el agente contestó "listo". Después miramos la agenda: de esos 32 turnos, 8 no están. Los otros 24 están bien. En los pedidos que no contestaron "listo" tampoco quedó ningún turno.»

Alguien del taller ya decidió: «Uno. Es más barato por llamada, y también por tarea cumplida».

Entregá la elección que corresponde con la regla del taller y las cuentas que la sostienen, qué le contestás a esa persona, desde qué precio del minuto cambiaría tu elección y algo que estas cuentas no prueban.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** las lecturas de la parte 3 son la [lección 10 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/10-ai-agents-production/README.md), de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE), y el §2 de [AI Agents That Matter](https://arxiv.org/abs/2407.01502), de Sayash Kapoor y otros, sin licencia abierta: solo se enlaza. Las preguntas, el laboratorio y los casos son propios.
