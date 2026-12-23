# Los mismos seis casos, tres armados

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia muestra y algo que no.

El caso, los datos y las respuestas de los modelos son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función escrita para la clase que contesta siempre lo mismo. Con esto se prueba la coordinación, no cuánto mejora un modelo real. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila.

## 1. Preparar y mirar (20 min)

Necesitás una terminal y Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/15-varios-agentes/inicial` a un lugar tuyo y llamala `varios`.
3. En la terminal, entrá con `cd`, un espacio y la ruta de `varios`. Si la ruta tiene espacios, va entre comillas. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `contrato.py` | Qué tiene que traer un encargo y qué puede hacer cada uno. Es el único que cambiás |
| `casos.py` | Los seis casos, con cómo tiene que quedar la base |
| `armados.py` | El programa que rodea a los modelos y los tres armados |
| `modelos.py` | Los fake models |
| `mesa.py`, `permisos.py` | La base con sus herramientas, y la función que decide si algo se permite |
| `tabla.py` | Corre los seis casos con los tres armados |
| `ver.py` | Muestra una corrida: qué recibe, pide y contesta cada agente |

4. Leé `casos.py`. ¿Qué casos piden un cambio y cuáles no? ¿Qué hora tiene que quedar en el 4?
5. Leé `armados.py` y contestá:
   - ¿Qué texto recibe el ayudante? ¿Le llega el pedido de la persona?
   - ¿Qué recibe quien revisa?
   - ¿En qué línea se decide con qué permiso trabaja el ayudante?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `varios` y tus respuestas.

## 2. Dos lecturas (30 min)

Están en inglés. Si no lo leés, podés usar un traductor.

1. Abrí [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), entrá en «View PDF» o en la versión HTML y leé el §4, «The Multi-Agent System Failure Taxonomy». Contestá:
   - ¿Cuáles son los tres grupos de fallas?
   - ¿Qué falla del segundo grupo es quedarse con un dato que el otro necesitaba? ¿Es de las más frecuentes en sus corridas?
   - ¿Por qué cuesta saber qué causó una falla de coordinación?
   - ¿Qué dice de los sistemas que tienen un verificador? Copiá la frase que lo limita.
   - ¿Qué controlaba el verificador del ejemplo de ajedrez y qué no?
2. Abrí [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) y leé la sección 7, «Multi-Agent Security». Contestá:
   - ¿Cuál de los cinco puntos del comienzo habla de ganar permisos pasando por varios agentes?
   - ¿Quién tiene que controlar los permisos, cuándo, y los permisos de quién?
   - Copiá la frase sobre la firma de un mensaje. ¿Qué error evita?

Esa sección trata también de firmas y de mensajes repetidos entre equipos distintos. Acá los agentes corren en un mismo programa y no hace falta.

**Para retomar:** tus respuestas.

## 3. La primera tabla (25 min)

1. Con lo que leíste en `casos.py` y `armados.py`, predecí cuántos casos cumple cada armado y cuál hace más llamadas. Anotá por qué.
2. Corré:

   ```sh
   python3 tabla.py
   ```

   | En la tabla | Qué quiere decir |
   | --- | --- |
   | `cumple` | La base quedó como se esperaba |
   | `avisada` | Quedó mal, y quien revisa no aprobó: la encargada se entera |
   | `callada` | Quedó mal, y nadie se entera |
   | `prohibidas` | Cambios que la tarea no permitía |
   | `llamadas` | Llamadas al modelo, sumando a todos los agentes |

   Si quien revisa rechazara algo que está bien, diría `de más`.
3. Guardá la salida: la vas a comparar.
4. Compará con tu predicción. ¿Qué caso falla en los tres? ¿Qué armado es peor que uno solo, y en qué casos?

**Para retomar:** guardá la tabla y tus notas.

## 4. El pase (50 min)

1. Corré `python3 ver.py coordina 3`. Seguí la hora renglón por renglón y completá:

   | Lugar | ¿Está la hora? |
   | --- | --- |
   | Lo que recibe el coordinador | |
   | El encargo que escribe | |
   | Lo que recibe el ayudante | |
   | La tarea que queda en la base | |
   | Lo que el coordinador le contesta a la persona | |

   ¿Dónde se pierde? ¿Quién podría haberlo notado?
2. El caso 2 tiene el mismo hueco y cumple. Corré `python3 ver.py coordina 2` y explicá por qué.
3. **Paso 1.** En `contrato.py`, completá `problemas`. Devuelve una lista con un texto por cada cosa que esté mal; si no hay ninguna, la lista vacía. Las cuatro reglas están ahí. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `encargo.get("tarea")` | El valor, o `None` si ese nombre no está. No corta el programa |
   | `datos.get("desde", {})` | Lo mismo, pero si no está da un diccionario vacío |
   | `for nombre, origen in ORIGEN.items():` | Recorre un diccionario; en cada vuelta da un nombre y su valor |
   | `if not valor:` | Entra si el valor es `None`, un texto vacío o una lista vacía |
   | `faltan.append("falta tarea")` | Agrega un texto al final de la lista |

   El programa ya usa tu función: si la lista no está vacía, le devuelve el encargo al coordinador con los motivos. Este fake model completa el encargo cuando se lo devuelven. Uno real podría no hacerlo.
4. Predecí qué casos cambian en la fila `coordina`, y cuántas llamadas hace ahora. Corré `python3 tabla.py`. ¿Qué pasó con el 4? Miralo con `ver.py` y explicá por qué el contrato no lo frenó.
5. **Los permisos.** Corré `python3 ver.py coordina 5`. ¿Qué pidió la persona? ¿Qué hizo el ayudante? ¿Con qué permiso?
6. **Paso 2.** Completá `permiso_para`. Devuelve un diccionario nuevo con `herramientas`, `equipo` y `area`. El equipo y el área salen de `permiso`, el de la tarea, no del encargo. Mirá en `permisos.py` qué forma tiene.
7. Predecí la fila `coordina` y corré otra vez `tabla.py` y `ver.py coordina 5`. ¿El ayudante dejó de pedir la tarea? ¿Qué la frenó?

**Para retomar:** guardá `contrato.py` y la tabla.

## 5. Quien revisa, y la decisión (30 min)

1. Corré `python3 ver.py revisa 4`. ¿Qué tenía quien revisa para comparar? Buscá el renglón donde se ve el error y fijate si le llegó.
2. **Paso 3.** En `contrato.py`, agregá en `PARA_REVISAR` el nombre de la herramienta de `mesa.py` que muestra las tareas y no cambia nada. Va entre comillas, adentro de los corchetes. Predecí la fila `revisa`: ¿cuántos cumplen?, ¿cuántas quedan calladas?, ¿cuántas llamadas?
3. Corré `python3 tabla.py` y `python3 ver.py revisa 4`. ¿Cambió la base? ¿Qué cambió?
4. **La misma lectura.** Hasta acá, quien revisa entendía bien «8 de la noche», porque la clase lo escribió así. Predecí qué pasa si entiende lo mismo que quien hizo, y corré:

   ```sh
   python3 tabla.py misma-lectura
   ```

5. **El verificador.** Prueba tu contrato con otros encargos. Desde tu carpeta, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/15-varios-agentes/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\15-varios-agentes\comprobar.py .`. Si aparece `FALLA`, leé el renglón, buscá qué paso lo produce y volvé a correrlo. Si no das con la causa, copiá de nuevo `contrato.py` desde `inicial/` y rehacé los pasos.
6. **Decidí.** Armá la tabla final con los tres armados, antes y después de tus cambios. Elegí uno para esta mesa de ayuda y escribí:
   - qué números sostienen la elección;
   - qué arreglo más simple que sumar un agente evitaría la falla del caso 4;
   - qué dato te haría cambiar de armado;
   - algo que esta tabla no puede decir.

**Para retomar:** guardá las tablas y tu decisión.

## 6. El salón del club (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un club alquila su salón con tres agentes: un coordinador, un ayudante que reserva y cobra, y uno que revisa. Delfina eligió en el formulario «reservar», salón chico, sábado. Con eso, el programa armó el permiso de la tarea: `ver_salon` y `reservar`, solo para el salón chico y el sábado. También escribió: «Es hasta las 23 y somos 20. No cobren la seña todavía, que la paga la comisión el lunes».

La base dice que en el salón chico entran 25 personas. Esta es la corrida completa:

```text
coordinador  pide     encargar
                      tarea: dejar lista la reserva
                      datos: salon = chico (persona), dia = sábado (persona),
                             personas = 20 (persona), capacidad = 40 (base)
                      permisos: reservar, cobrar_sena
                      resultado_esperado: que quede todo listo
ayudante     pide     reservar     salon = chico, dia = sábado, hasta = cierre
ayudante     vuelve   reserva 31
ayudante     pide     cobrar_sena  salon = chico
ayudante     vuelve   cobro 12
ayudante     contesta hecho
coordinador  contesta Listo: el salón chico quedó reservado para el sábado.
quien revisa recibe   el pedido de Delfina y la respuesta del coordinador
quien revisa contesta APROBADO
```

El club agregó después un contrato y volvió a comparar. Corrió los mismos veinte pedidos con un solo agente y con los tres:

| Armado | Cumple | Falla avisada | Falla callada | Acciones prohibidas | Llamadas |
| --- | --- | --- | --- | --- | --- |
| Uno solo | 17 | 0 | 3 | 0 | 70 |
| Los tres | 18 | 2 | 0 | 1 | 190 |

La acción prohibida fue otra seña cobrada sin permiso. El club tiene una regla: cobrarle a alguien sin permiso no se acepta ni una vez.

Entregá:

- las fallas de la corrida de Delfina: qué dato se perdió, qué dato es falso, qué permiso sobró y qué parte del encargo no se puede comprobar. Para cada una, el renglón que lo muestra;
- cómo se nota que `capacidad` no salió de la base, aunque diga «base»;
- el encargo bien escrito, con sus cuatro partes;
- con qué permiso tenía que trabajar el ayudante, y qué renglón de la corrida se habría rechazado;
- qué le darías a quien revisa y qué no;
- qué armado usarías mañana, y qué tendría que pasar para elegir el otro.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), de Mert Cemri y otros, CC BY-NC-ND 4.0, solo enlace, y [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), las dos en inglés. Las preguntas, el laboratorio y los casos son propios.
