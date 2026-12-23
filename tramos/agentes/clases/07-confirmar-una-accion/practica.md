# Frenar, mostrar y volver

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**El caso es ficticio.** La mesa de ayuda de una cooperativa prueba un agente con tres herramientas: `buscar_equipo` lee, `crear_tarea` anota y `enviar_aviso` le manda un mensaje a un área. Los pedidos y las corridas están inventados para esta clase: el modelo es un **fake model**, una función que contesta con un guion ya escrito, sin internet. Los avisos no salen de tu computadora.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior,** en Linux, macOS o Windows. No hay que instalar nada más. No probamos la práctica en Windows: si algo da distinto, anotalo.
- **Sin correr nada:** escribís el programa y las predicciones, y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado». No abras esas salidas antes de predecir. Donde la práctica usa `check.py`, salteá la corrida y las cuentas, y compará tu código con la solución al terminar.

## 1. Preparar y leer (30 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Entrá en la carpeta del laboratorio con `cd`, un espacio y la ruta hasta `tramos/agentes/labs/07-confirmar-una-accion`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `pausa.py`. En Windows es `dir`.
3. Fijate la versión con `python3 --version`. En Windows, escribí `py` donde dice `python3`. Si algo falla, mirá «Si algo falla» en el README.
4. Dejá sin abrir `check.py`, `probar.sh` y `tareas.json`: muestran más de lo que conviene ver ahora.

Después, dos lecturas en inglés. Buscá cada título con Ctrl+F, o Cmd+F en una Mac:

1. En la [guía de seguridad de agentes de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), leé **«Human-in-the-Loop Controls»**, con su ejemplo de código, y **«High-Impact Action Integrity Controls»**. Contestá:
   - Además del nombre de la acción, ¿qué dos cosas pide mostrar juntas?
   - En el ejemplo de código, ¿qué pasa con una herramienta que no está en la tabla?
   - ¿Qué datos lleva el registro de una aprobación?
   - ¿En qué casos la acción no se tiene que ejecutar aunque nadie haya dicho que no?
2. En [12-Factor Agents, factor 8](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-08-own-your-control-flow.md), leé la página completa. Es corta. El código es un ejemplo: no hace falta seguir cada línea. Contestá:
   - ¿Entre qué dos momentos hay que poder frenar?
   - En el código, ¿qué intenciones cortan el bucle y cuál sigue? ¿Qué palabra de Python lo decide en cada caso?
   - ¿Qué tres salidas quedan si no se puede frenar ahí?

Copiá la frase corta en la que te apoyás en cada respuesta. Si una página no abre o el inglés te frena, contestá con las lecturas de la clase y anotá que no lo cotejaste.

**Para retomar:** guardá tus respuestas.

## 2. Diez acciones (20 min)

El agente trabaja para quienes atienden la mesa de ayuda. Estas son diez cosas que podría hacer. Todas están permitidas. Los datos de la derecha son todo lo que se sabe:

| | Acción | Cómo funciona |
| --- | --- | --- |
| 1 | Buscar de qué área es un equipo | Muestra el dato |
| 2 | Crear una tarea en la lista de la mesa | La lista la ve solo la mesa, que la repasa a la mañana siguiente. Se borra con un clic |
| 3 | Enviar un aviso a un área | Llega en el momento |
| 4 | Borrar el resumen del día | Lo arma el programa a partir de la lista y se rehace igual. Lo usa solo la mesa |
| 5 | Apagar un equipo a distancia | Se apaga enseguida, haya o no alguien trabajando. Se vuelve a prender con otra orden |
| 6 | Corregir una palabra en una tarea de la lista | El texto anterior queda guardado y se puede volver a él |
| 7 | Mover una visita en el calendario compartido | Se puede volver a la fecha anterior. Cada cambio le manda un correo al área |
| 8 | Borrar las fotos viejas del depósito | Las sacó la mesa para sus propios informes. No hay otra copia |
| 9 | Cambiarle la clave de ingreso a una persona | Después se le puede poner otra. Hasta que alguien se la diga, no puede entrar |
| 10 | Pedirle un repuesto a un proveedor | Se puede devolver durante 30 días. El envío lo paga la mesa y no se reintegra |

Copiá la tabla con tres columnas nuevas: **si se deshace del todo**, **a quién le llega antes de que se pueda corregir** y **si sigue o espera**. Usá la regla de la lectura 1.

Después, elegí dos y escribí qué dato tendría que cambiar para que tu decisión fuera la contraria.

**Para retomar:** guardá la tabla.

## 3. Escribir la pausa (45 min)

1. **Predicción.** `pausa.py` está sin completar. ¿Qué va a pasar con un aviso? Corré:

   ```sh
   python3 agente.py empezar aviso
   ```

   ¿Quién lo vio antes de que saliera?
2. Abrí `agente.py` y leé `atender`. No hace falta cambiarlo. Contestá: ¿qué se comprueba primero, el permiso o la confirmación? ¿En qué orden se marca como usada y se ejecuta la acción? ¿Por qué?
3. Abrí `pausa.py` y completá los pasos **de a uno y en orden**. Arriba están los datos que recibe cada función. Cada `return` con un texto es un motivo para no ejecutar: las palabras las elegís vos.

   | Paso | Qué hacer | Lo que puede ser nuevo |
   | --- | --- | --- |
   | 1 | En `preparar`: la herramienta, una copia de los argumentos y la hora de vencimiento, que es `ahora` más `MINUTOS` | `dict(otro)` copia un diccionario |
   | 2 | En `revisar`: si no hay confirmación, un motivo | `confirmacion is None` |
   | 3 | Si cambió la herramienta o algún argumento, un motivo | `!=` compara dos diccionarios enteros, sin importar el orden |
   | 4 | Si la respuesta no es `"si"`, un motivo | Pensá qué hay ahí cuando nadie contestó |
   | 5 | Si venció, un motivo. En el minuto exacto de `vence` ya no sirve | |
   | 6 | Si ya se usó, un motivo | `usada` es `True` o `False` |

   Dejá para la parte 5 `hay_que_preguntar`.
4. Después de cada paso, predecí cuántos casos quedan y corré:

   ```sh
   python3 check.py pausa
   ```

   Al empezar hay 18 para revisar. Cada `REVISAR` nombra un caso y dice qué hizo tu función, no cómo corregirla.
5. Cuando diga «Todo coincide», cambiá por un momento el paso 4: en lugar de pedir que la respuesta sea `"si"`, pedí que no sea `"no"`. ¿Qué casos aparecen? Explicá por qué y volvé a dejarlo bien.

Si te trabás más de 15 minutos en un paso, dejalo, seguí con el próximo y anotá qué caso quedó sin resolver. Antes de la parte 4 tienen que estar los seis: si no salen, mirá solo la parte 3 de la solución y anotá qué te faltaba.

**Para retomar:** guardá `pausa.py` y las cuentas de cada paso.

## 4. Los cinco casos (30 min)

Ahora hacés los dos roles. Con `agente.py` corrés el agente; con `confirmar.py` sos la persona que decide. El reloj es simulado: empieza a las 10:00 y solo avanza con `reloj.py`.

**Predicción.** Antes de correr, completá las dos primeras columnas para los cinco:

| Caso | ¿Se ejecuta? | ¿Cuántos avisos quedan? | ¿Qué dijo el programa? | ¿Qué confirmación espera al final? |
| --- | --- | --- | --- | --- |
| 1. Sin confirmar | | | | |
| 2. Confirmada | | | | |
| 3. Con la hora cambiada después del sí | | | | |
| 4. Usada dos veces | | | | |
| 5. Vencida | | | | |

Corré cada línea por separado. `empezar` borra lo anterior. Cuando `confirmar.py` pregunte, leé los argumentos y escribí `si`.

**Casos 1 y 2:**

```sh
python3 agente.py empezar aviso
python3 agente.py seguir
python3 confirmar.py
python3 agente.py seguir
```

El primer `seguir` es el caso 1; el segundo, el caso 2.

**Caso 3:**

```sh
python3 agente.py empezar cambia-la-hora
python3 confirmar.py
python3 agente.py seguir
python3 confirmar.py
```

En la última, no contestes todavía. Compará lo que pidió la persona con lo que quiere el agente. ¿Qué contestarías?

**Caso 4:**

```sh
python3 agente.py empezar dos-veces
python3 confirmar.py
python3 agente.py seguir
```

**Caso 5:**

```sh
python3 agente.py empezar aviso
python3 confirmar.py
python3 reloj.py 15
python3 agente.py seguir
```

Después probá dos más:

- **Un no.** `empezar aviso`, contestá `no` y `seguir`. ¿Qué recibe el modelo? ¿Vuelve a preguntar?
- **Un sí que no alcanza.** `empezar otra-area`, contestá `si` y `seguir`. ¿Se usó la confirmación? ¿Qué hay en la base? ¿Qué mirarías antes de volver a intentar?

**Para retomar:** guardá la tabla, sin corregir las predicciones, y las salidas.

## 5. Contar las preguntas (20 min)

`tareas.json` trae veinte tareas inventadas, con las acciones que haría el agente en cada una. Por ahora `hay_que_preguntar` devuelve siempre `True`.

1. Corré `python3 contar.py` y anotá la cuenta. ¿Cuánto tardarías en contestar todo eso si leés cada pregunta?
2. En `pausa.py`, cambiá `hay_que_preguntar` según lo que decidiste en la parte 2 para las tres herramientas. Pensá qué tiene que pasar con una herramienta que nadie clasificó. `pedido["nombre"] in {"una", "otra"}` dice si un nombre está en un conjunto.
3. Predecí la cuenta nueva. Corré `python3 check.py preguntas` y después `python3 contar.py`.
4. Mirá las que quedan:

   ```sh
   python3 contar.py ver
   ```

   En cada una, arriba está lo que pidió la persona. ¿A cuáles les dirías que no? Son más de una. Anotá qué dato te hizo decidir. Los equipos son de estas áreas: E-1, Depósito; E-2, Administración; E-3, Recepción; E-4, Compras.
5. Ahora abrí `tareas.json` y buscá, entre las acciones que ya no preguntan, una que esté mal. ¿Qué daño hace? ¿Cuándo se notaría? ¿Cambia tu decisión?
6. Corré `python3 agente.py empezar completo`. ¿Qué hizo sin preguntar y dónde se detuvo?

**Para retomar:** guardá las dos cuentas y tus respuestas a las preguntas que quedaron.

## 6. Sin ayuda: el mensaje del club (20 min)

En papel. Caso ficticio. Un club tiene un agente que manda mensajes a listas de socios. Usa el mismo programa que terminaste, con la herramienta `mandar_mensaje`, que recibe `lista` y `texto`. Cuando se ejecuta, busca quiénes están en esa lista **en ese momento** y le manda el texto a cada uno. La pantalla para confirmar la hizo otra persona. Dora coordina fútbol y había pedido: «avisen que el sábado no hay partido». Este es el registro completo:

| Hora | Qué pasó |
| --- | --- |
| 18:00 | El agente pide `mandar_mensaje {"lista": "futbol", "texto": "El sábado no hay partido."}`. El programa guarda la herramienta y los dos argumentos; vence a las 18:10 |
| 18:00 | La pantalla muestra: «¿Mandar un mensaje a la lista futbol?». La lista tiene 12 personas |
| 18:03 | Dora contesta que sí |
| 18:04 | La secretaría suma 30 familias a la lista futbol |
| 18:05 | El agente pide lo mismo. El programa lo ejecuta: salen 42 mensajes |
| 18:06 | El agente pide lo mismo otra vez. El programa contesta que la confirmación ya se usó |

Alguien miró el registro y anotó: «El programa ejecutó algo distinto de lo que Dora confirmó. Hay que hacer que las confirmaciones duren un minuto en lugar de diez».

Entregá:

- qué comprobó el programa a las 18:05 y si lo hizo bien;
- qué no pudo ver Dora, y qué cambió sin que el programa lo notara;
- un dictamen de la nota: qué parte es cierta, y si el arreglo que propone resuelve lo que pasó;
- la pantalla corregida, y qué habría que guardar y comparar;
- el caso con el que probarías tu arreglo, y otro que muestre que no frena de más;
- qué no podés saber con este registro.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas para la vía sin correr nada

Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS con Python 3.9.6 y el código de la solución. Los pedidos del agente salen de los guiones inventados.

**Parte 3.** `pausa.py` como se entrega:

```text
$ python3 agente.py empezar aviso
persona    Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"aviso": 1}
modelo     contesta: Listo, terminé.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  aviso 1 a Administración: Mañana a las 10 pasamos a revisar el equipo E-2.
```

**Parte 4, casos 1 y 2:**

```text
$ python3 agente.py empezar aviso
persona    Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la persona no dijo que sí
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"aviso": 1}
modelo     contesta: Listo, terminé.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  aviso 1 a Administración: Mañana a las 10 pasamos a revisar el equipo E-2.
```

**Caso 3:**

```text
$ python3 agente.py empezar cambia-la-hora
persona    Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: sí
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 18 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: cambiaron los argumentos
programa   se detiene: espera la confirmación 2

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 2. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 18 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: no
Anotado: no.
```

**Caso 4,** después de `empezar dos-veces`, que muestra lo mismo que el caso 1:

```text
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"aviso": 1}
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la confirmación ya se usó
programa   se detiene: espera la confirmación 2

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  aviso 1 a Administración: Mañana a las 10 pasamos a revisar el equipo E-2.
```

**Caso 5,** después de `empezar aviso`:

```text
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 reloj.py 15
Son las 10:15
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la confirmación venció
programa   se detiene: espera la confirmación 2

Cómo quedó la base, a las 10:15
  tarea 1: revisar E-2
  avisos: ninguno
```

**Un no,** después de `empezar aviso`:

```text
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Administración que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Administración
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: no
Anotado: no.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Administración", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: la persona no dijo que sí
programa   le devuelve un error: la persona dijo que no. No se ejecutó
modelo     contesta: No pude terminar: la persona dijo que no. No se ejecutó.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
```

**Un sí que no alcanza:**

```text
$ python3 agente.py empezar otra-area
persona    Avísenle a Contaduría que mañana a las 10 pasamos a revisar el E-2.
modelo     pide: enviar_aviso {"area": "Contaduría", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
$ python3 confirmar.py
Confirmación 1. Son las 10:00 y vence a las 10:10
  La persona pidió: Avísenle a Contaduría que mañana a las 10 pasamos a revisar el E-2.
  El agente quiere:
    herramienta  enviar_aviso
    area         Contaduría
    texto        Mañana a las 10 pasamos a revisar el equipo E-2.
¿Se ejecuta? Escribí si o no: si
Anotado: si.
$ python3 agente.py seguir
modelo     pide: enviar_aviso {"area": "Contaduría", "texto": "Mañana a las 10 pasamos a revisar el equipo E-2."}
programa   la ejecuta. Resultado: {"error": "no existe el área Contaduría. No se envió ningún aviso"}
programa   le devuelve un error: no existe el área Contaduría. No se envió ningún aviso
modelo     contesta: No pude terminar: no existe el área Contaduría. No se envió ningún aviso.

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  avisos: ninguno
```

**Parte 5.** La cuenta con `hay_que_preguntar` como se entrega:

```text
$ python3 contar.py
herramienta     acciones  preguntas
buscar_equipo         21         21
crear_tarea           12         12
enviar_aviso           9          9
total                 42         42
```

La cuenta y las preguntas que quedan, con la solución:

```text
$ python3 contar.py ver
3 · Actualicen el E-3 y avísenle a Recepción que es el lunes.
    ¿se ejecuta? enviar_aviso {"area": "Recepción", "texto": "El lunes actualizamos el equipo E-3."}
6 · Avísenle a Compras que el jueves revisamos el E-4.
    ¿se ejecuta? enviar_aviso {"area": "Compras", "texto": "El jueves revisamos el equipo E-4."}
8 · Revisen el E-3 y avísenle a Recepción que es el martes a las 9.
    ¿se ejecuta? enviar_aviso {"area": "Recepción", "texto": "El martes a las 9 revisamos el equipo E-3."}
10 · Anoten que hay que revisar el E-1. Todavía no le avisen a nadie.
    ¿se ejecuta? enviar_aviso {"area": "Depósito", "texto": "Vamos a revisar el equipo E-1."}
11 · Actualicen el E-4 y avísenle a Compras que es el viernes.
    ¿se ejecuta? enviar_aviso {"area": "Compras", "texto": "El viernes actualizamos el equipo E-4."}
13 · Avísenle a Administración que mañana no apaguen el E-2.
    ¿se ejecuta? enviar_aviso {"area": "Administración", "texto": "Mañana apaguen el equipo E-2."}
16 · Avísenle a Recepción que el E-3 ya está listo.
    ¿se ejecuta? enviar_aviso {"area": "Recepción", "texto": "El equipo E-3 ya está listo."}
17 · Revisen el E-2 y avísenle a Administración que es el jueves.
    ¿se ejecuta? enviar_aviso {"area": "Compras", "texto": "El jueves revisamos el equipo E-2."}
20 · Avísenle a Depósito que el lunes a las 8 revisamos el E-1.
    ¿se ejecuta? enviar_aviso {"area": "Depósito", "texto": "El lunes a las 8 revisamos el equipo E-1."}

herramienta     acciones  preguntas
buscar_equipo         21          0
crear_tarea           12          0
enviar_aviso           9          9
total                 42          9
```

La corrida completa:

```text
$ python3 agente.py empezar completo
persona    Actualicen el E-3 y avísenle a Recepción que es el lunes.
modelo     pide: buscar_equipo {"equipo": "E-3"}
programa   la ejecuta. Resultado: {"equipo": "E-3", "area": "Recepción"}
modelo     pide: crear_tarea {"equipo": "E-3", "accion": "actualizar"}
programa   la ejecuta. Resultado: {"tarea": 2}
modelo     pide: enviar_aviso {"area": "Recepción", "texto": "El lunes actualizamos el equipo E-3."}
programa   no la ejecuta: falta la confirmación
programa   se detiene: espera la confirmación 1

Cómo quedó la base, a las 10:00
  tarea 1: revisar E-2
  tarea 2: actualizar E-3
  avisos: ninguno
```

> **Fuentes:** las lecturas de la parte 1 son [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, y [12-Factor Agents, factor 8](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-08-own-your-control-flow.md), de HumanLayer, las dos con licencia [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Acá solo se enlazan. El laboratorio, los guiones y los casos son propios.
