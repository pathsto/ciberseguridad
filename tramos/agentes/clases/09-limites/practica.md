# Cortar sin mentir

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave de ningún servicio.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos, los costos y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Cada lista de respuestas es un **guion**. El tiempo también es simulado: el reloj suma segundos sin hacerte esperar.

## 1. Preparar y mirar (20 min)

Necesitás una terminal y Python 3.9 o posterior; SQLite ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/09-limites/inicial` a un lugar tuyo y llamala `limites`.
3. Abrí la terminal y entrá con `cd`, un espacio y la ruta de `limites`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión con `python3 --version`. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `agente.py` | El programa. El ciclo ya está; faltan tres pasos, en la parte 4 |
| `topes.py` | Los cuatro topes. Los ajustás en la parte 5 |
| `guiones.py` | El fake model y sus guiones. No se toca |
| `mesa.py` | La base y las tres herramientas. No se toca |
| `laboratorio.py` | El reloj simulado y el aviso de detención. No se toca |
| `correr.py` | Corre un guion, o los cinco con `todos` |
| `estado.py` | Muestra lo que quedó en la base, sin pasar por el agente |

5. Leé `agente.py` y contestá:
   - ¿Qué recibe el modelo en cada vuelta? ¿Están los topes?
   - ¿Qué cuenta `costo`? Si la conversación empieza con un mensaje y cada vuelta agrega dos, ¿cuánto llevás gastado después de 3 vueltas? ¿Y de 10?
   - ¿Qué hace el programa hoy cuando el modelo cierra?
6. Escribí qué esperás ver y corré `dice-listo`, un guion que contesta «Listo» sin haber pedido nada:

   ```sh
   python3 correr.py dice-listo
   ```

   ¿Qué estado muestra? ¿Es cierto?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `limites` y tus respuestas.

## 2. Dos lecturas en inglés (20 min)

Son cortas. Si no leés inglés, podés usar un traductor.

1. Abrí [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, y leé la sección «Agents», hasta los ejemplos. Es de 2024. Contestá:
   - ¿Con qué comprueba el agente si avanza, en cada paso?
   - ¿Cuándo suele terminar una tarea? ¿Qué condición para parar pone de ejemplo?
   - ¿Qué dos riesgos trae la autonomía?
   - Dice que un agente sirve cuando es difícil predecir cuántos pasos hacen falta. ¿Por qué eso complica elegir un tope?
2. Abrí [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP, y buscá «Rate limiting», la medida 9 de «Prevention and Mitigation Strategies». Son dos frases. Un *circuit breaker* es un corte automático cuando se pasa un umbral. Contestá:
   - ¿Qué tres cosas puede hacer ese corte?
   - ¿Qué dos clases de umbral nombra?
   - Las medidas 8 y 9 tienen una frase propia que las presenta, justo antes de la 8. ¿Qué dice que no hacen? ¿Qué sí?
3. Armá una tabla con los cuatro topes de la clase y decí a qué clase de umbral de OWASP se parece cada uno. Si alguno no entra, decilo.

**Para retomar:** tus respuestas y la tabla.

## 3. Cuáles no terminan (20 min)

1. Sin correr nada, leé en `guiones.py` los guiones `repite`, `alterna`, `avanza`, `larga` y `espera`. Completá:

   | Guion | ¿Termina? | Cómo lo sé, mirando el guion | Vueltas | Segundos | Costo | La llamada que más se repite, y cuántas veces |
   | --- | --- | --- | --- | --- | --- | --- |
   | `repite` | | | | | | |

   Para los que no terminan, dejá vacías las cuatro últimas columnas. Datos para la cuenta: cada llamada al modelo tarda 8 segundos y cada herramienta, 2. E-4 queda al día en el segundo 45. La respuesta final también es una vuelta, y no ejecuta ninguna herramienta.
2. Corré los cinco. Todavía no hay topes; para no dejarte la terminal girando, el laboratorio corta a las 200 vueltas.

   ```sh
   python3 correr.py todos
   ```

   Compará con tu tabla.
3. Tres guiones llegan a 200. ¿Eso solo prueba que no terminan nunca? ¿Con qué lo sabés, entonces? ¿Podrías saberlo con un modelo de verdad?
4. Si solo vieras las primeras cuatro vueltas de `repite` y de `espera`, ¿qué las distinguiría?

**Para retomar:** la tabla, con lo previsto y lo que salió. La vas a usar en la parte 5.

## 4. Los tres pasos (45 min)

Completá `agente.py` de a un paso. `terminar(estado, motivo)` ya está escrita: lee la base y arma el resultado. Para cortar alcanza con `return terminar(...)`.

| En el programa | Qué da |
| --- | --- |
| `topes["vueltas"]` | El tope de vueltas. Igual con `"iguales"`, `"segundos"` y `"costo"` |
| `hay_aviso()` | `True` si alguien pidió detener |
| `reloj() - inicio` | Los segundos que pasaron desde que empezó la corrida |
| `len(mensajes)` | Lo que va a costar la próxima llamada al modelo |
| `mirar()["falta"]` | La lista de lo que falta en la base. Vacía si no falta nada |
| `veces.get(llamada, 0)` | Cuántas veces se ejecutó esa llamada, o 0 si nunca |

`llamada` es un texto con la herramienta y sus argumentos ordenados. Dos pedidos iguales dan el mismo texto, aunque tengan distinto `id`.

**Paso 1. Antes de llamar al modelo**

| Si… | Termina con |
| --- | --- |
| hay aviso | `"detenida"`, `"aviso"` |
| ya se hicieron tantas vueltas como dice el tope | `"cortada"`, `"vueltas"` |
| pasaron tantos segundos como dice el tope, o más | `"cortada"`, `"segundos"` |
| lo gastado más la próxima llamada **pasa** el tope | `"cortada"`, `"costo"` |

**Paso 2. Cuando el modelo cierra**

| Si… | Termina con |
| --- | --- |
| falta algo en la base | `"derivada"`, `"el modelo cerró"` |
| no falta nada, diga lo que diga el modelo | `"cumplida"`, `"el modelo cerró"` |

**Paso 3. Antes de ejecutar la herramienta**

| Si… | Termina con |
| --- | --- |
| hay aviso | `"detenida"`, `"aviso"` |
| pasaron tantos segundos como dice el tope, o más | `"cortada"`, `"segundos"` |
| esa llamada ya se ejecutó tantas veces como dice el tope | `"cortada"`, `"iguales"` |
| nada de lo anterior | Sumá uno en `veces[llamada]` y seguí |

El aviso va primero: si coincide con un tope, la persona tiene que ver que se le hizo caso.

1. Después del paso 1, predecí y corré `python3 correr.py avanza --tope vueltas=5`. `--tope` cambia un tope solo en esa corrida. ¿Cuántas acciones se ejecutaron? ¿Qué quedó en la base?
2. Después del paso 2, corré otra vez `dice-listo`. ¿Qué cambió?
3. Después del paso 3, predecí en qué vuelta se corta cada una y corré:

   ```sh
   python3 correr.py repite --tope iguales=3
   python3 correr.py alterna --tope iguales=3
   ```

**Para retomar:** guardá `agente.py` y las salidas.

## 5. Ajustar los topes (35 min)

Los topes tienen que cortar `repite`, `alterna` y `avanza`, y dejar terminar `larga` y `espera`. Además:

- una actualización de E-4 puede tardar hasta 70 segundos, y `espera` tiene que terminar también ese día. Se prueba con `--demora 70`;
- los topes de vueltas, de segundos y de costo tienen que lograr eso cada uno por su cuenta. El de llamadas iguales solo tiene que cortar `repite` y `alterna`, y dejar terminar los otros dos. Se prueba con `--solo`, que saca los demás. Así, si mañana alguien sube uno, los otros siguen frenando;
- tienen que actuar antes de las 200 vueltas del laboratorio.

1. Con tu tabla de la parte 3, completá esta antes de correr nada:

   | Tope | Lo que más necesita una corrida legítima, y cuál | Margen | Mi número | Motivo |
   | --- | --- | --- | --- | --- |
   | Vueltas | | | | |
   | Llamadas iguales | | | | |
   | Segundos | | | | |
   | Costo | | | | |

2. Escribí los números en `topes.py`. Predecí qué tope corta a cada una y corré:

   ```sh
   python3 correr.py todos
   python3 correr.py todos --demora 70
   python3 correr.py todos --solo iguales
   ```

   Probá `--solo` también con `vueltas`, `segundos` y `costo`. Si algo no da lo esperado, cambiá el número **y** el motivo.
3. Con estos cinco guiones, el tope de vueltas solo ya cumple. ¿Qué agrega cada uno de los otros tres? Mirá en qué vuelta se corta `repite` en cada caso.
4. **Un día lento.** Con `--tarda 30`, cada herramienta tarda 30 segundos en vez de 2. Predecí cómo termina `larga` con tus topes y correlo. Si se corta, ¿el tope está mal?
5. **El aviso de detención.** Predecí qué tareas quedan en cada corrida:

   ```sh
   python3 correr.py larga --aviso-en 35
   python3 correr.py larga --aviso-en 39
   ```

   ¿Por qué no quedan las mismas?
6. **El mensaje.** Corré `python3 correr.py avanza` y, con esa salida, escribí lo que le dirías a quien hizo el pedido: cómo terminó, qué quedó hecho, qué falta, por qué paraste y qué puede hacer. Después mirá qué pasa si repite el pedido entero, sin borrar la base:

   ```sh
   python3 correr.py avanza --sin-borrar
   ```

   ¿Tu mensaje lo evitaba?
7. **El verificador.** Prueba tu función con herramientas propias, y tus topes con los cinco guiones. Desde tu carpeta `limites`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/09-limites/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\09-limites\comprobar.py .`. Si aparece `FALLA`, leé el renglón, buscá qué fila de las tablas no se cumple y volvé a correrlo.

**Para retomar:** guardá `agente.py`, `topes.py`, la tabla de topes y las salidas.

## 6. Los recordatorios de la biblioteca (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una biblioteca tiene un agente con dos herramientas: `ver_prestamo(socio)`, que solo lee, y `enviar_recordatorio(socio)`, que manda un mensaje y no se puede deshacer. Cada envío queda anotado en la tabla `envios`, con el socio y la hora. Solo el agente escribe ahí.

A las 9:00:00, Irma pide: «Mandales un recordatorio a los 30 socios que tienen libros vencidos». En una corrida que sale bien, el modelo hace dos pedidos por socio, primero `ver_prestamo` y después `enviar_recordatorio`, siempre en el mismo orden de socios. Al terminar con los 30, cierra. Cada llamada al modelo tarda 8 segundos y cada herramienta, 2.

El programa es como el tuyo y mira los topes en los mismos momentos. Tiene 40 vueltas, 3 llamadas iguales y 600 segundos. No tiene tope de costo.

1. La corrida de Irma sale bien hasta donde la dejan. ¿En qué estado termina, por qué tope y a los cuántos segundos? ¿Cuántos recordatorios salieron y cuántos faltan?
2. ¿Cuál es el menor tope de vueltas con el que esa corrida puede terminar cumplida? ¿Alcanza con cambiar ese? Calculá en qué segundo empieza la última llamada al modelo.
3. Alguien propone: «Poné 10.000 en los tres y listo». Suponé que un día el modelo se traba y pide `enviar_recordatorio` para el mismo socio desde la primera vuelta, sin parar. ¿Cuántos mensajes recibe ese socio con los topes de hoy? ¿Y con los tres en 10.000? Proponé un cambio en el programa, no en el prompt.
4. A las 9:10, Irma vuelve a mandar el mismo pedido, con los topes de hoy, y el modelo hace los mismos pedidos que antes. ¿Qué pasa con los socios? ¿Qué tendría que haber pedido, y entraría en los topes?
5. Volvé a la primera corrida. Suponé que a las 9:02:05 Irma prende el aviso de detención. ¿Cuántos recordatorios salieron?
6. Escribí el mensaje que tendría que haber leído Irma al terminar la corrida del punto 1.
7. La tabla `envios` muestra 20 filas. Decí algo que eso prueba y algo que no.

**Para retomar:** guardá tus respuestas antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son «Agents», de [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, sin licencia abierta y solo enlazado, y «Rate limiting», de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
