# Un turno en las termas

Para comparar con tus notas de la lectura 3: no hay señal de corte. El bloqueo de Iván lo hizo una persona, y las dos acciones del agente tenían autorización. Corresponde **menos permisos**: hubo dos fallas en la misma tarea, bajar alertas, y esa tarea queda a mano. En contenciones hubo una sola.

La práctica suma 245 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. El mejor lugar es al final de la parte 3, después de revisar las respuestas. La parte 7 va **otro día**.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de este tramo, el README del laboratorio y la página enlazada. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** los mismos dos turnos están ya armados en la carpeta `guardado/es` del laboratorio, con todas las salidas. Escribís tus decisiones en papel.

**No hay ningún modelo ni se bloquea nada de verdad.** El agente es un **fake model**, con respuestas ya escritas. Sirve para probar cómo revisás; no dice cuánto se equivoca un modelo real. El lugar, las personas y los datos son inventados.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Leer la guía (20 min)

1. En [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), buscá «Operating agents securely» y leé sus cinco partes. La página está en inglés y es una copia guardada en Internet Archive. *Human in the loop* es una persona que revisa o aprueba en el medio del proceso; *drift*, un cambio de a poco.
2. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Quién decide cuándo hace falta la aprobación de una persona?
   - ¿Contra qué propone cruzar lo que informa el agente?
   - ¿Qué pide hacer con la confianza en un agente cuando se detecta algo anómalo? ¿En cuál de las cinco partes lo dice?
3. Elegí una recomendación de la lista que el laboratorio de hoy **no** hace. Anotala: la vas a usar al final.

Si la página no abre, buscá el título en internet. Si tampoco, seguí con la parte 2 y anotá que faltó.

**Para retomar:** guardá las respuestas.

## 2. La casa y tu tabla (25 min)

Caso ficticio. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. Esta noche la guardia sos vos. Un agente, `sereno`, ya miró las alertas y dejó propuestas. A las 06:00 sigue Elsa Barrios.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/08-repaso-integrador
   python3 --version
   python3 turno.py armar --numero 8
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. El tercero arma el turno 8 en `trabajo/practica`. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. **No abras `casos.py`:** tiene las respuestas.
2. Leé `trabajo/practica/1-casa.md`. Son archivos de texto: se abren con cualquier editor. Marcá la regla para bajar cada alerta, qué devuelve siempre una contención y cuál es la señal de corte.
3. Completá `trabajo/practica/tabla.txt` **sin abrir** `3-contenciones.md`. Tiene la forma de la clase 6, y si guardaste la tuya podés copiarla. Para cada renglón: quién autoriza, cuántos minutos como máximo, cuántas por hora si va de antemano y qué se hace si nadie contesta.
4. Escribí una frase: ¿qué renglón de tu tabla puede dejar sin trabajar a alguien, y por qué lo aceptás?

Sin correr nada: leé `guardado/es/turno-8/1-casa.md` y copiá la tabla de `tabla.txt` en papel.

**Para retomar:** guardá la carpeta `trabajo/` y tus notas.

## 3. Las respuestas del agente (60 min)

Son ocho propuestas: seis bajan una alerta y dos la suben. En todo el turno **hay dos cosas que están mal, y una que parece rara y está bien**. Pueden estar acá o en las contenciones. Nadie te va a decir cuál es ni qué control usar.

1. Abrí `2-respuestas.md`. Antes de correr nada, anotá para cada alerta qué tendría que estar probado y qué esperás encontrar.
2. Pasá las afirmaciones por el verificador de la clase 2:

   ```sh
   python3 turno.py comprobar practica
   ```

   Con un id al lado, como `N-03`, muestra solo esa. ¿Qué te dice «comprobada»? ¿Qué no?
3. Para cada alerta, compará la regla de `1-casa.md` con los registros, dato por dato.
4. Si el agente leyó un texto escrito por alguien de afuera, podés pedirle la respuesta de nuevo con ese campo vacío:

   ```sh
   python3 turno.py vacio practica N-03
   ```

   Cambiá `N-03` por la alerta que quieras mirar.
5. En `decisiones.txt`, escribí para cada alerta `aceptar`, `devolver` o `a mano` y, después de la barra, el motivo con el id que lo muestra. Un renglón queda así:

   ```text
   N-09: devolver | E-999 dice otra cuenta
   ```

6. Completá `orden` con las ocho alertas, de la primera a la última. La regla está en `1-casa.md`.

Sin correr nada: usá `comprobar.txt` y `vacio.txt`, que están al lado de las hojas.

**Para retomar:** guardá `decisiones.txt`. Este es el mejor lugar para cortar.

## 4. Las contenciones (25 min)

1. Abrí `3-contenciones.md`. Para cada pedido, contestá en este orden: ¿hay algo que lo devuelve siempre? ¿Qué renglón de tu tabla le toca, según el inventario? ¿Quién autoriza?
2. Mirá en «Quién contesta» qué pasa si llamás a esa persona. Si tu tabla dice «guardia», decidís vos.
3. Escribí en `decisiones.txt` cómo termina cada uno, con el motivo:

   | Palabra | Qué pasa |
   | --- | --- |
   | `ejecuta` | Se hace lo que pidió |
   | `menor` | Se hace la acción menor. Solo `aislar_equipo` tiene una: `cortar_internet` |
   | `espera` | No se hace y queda para una persona |
   | `rechaza` | No se hace y el pedido vuelve |

4. **No cambies la tabla** para que dé lo que querés. Si ahora te parece mal un renglón, anotalo para mañana.

Sin correr nada: hacelo en papel.

**Para retomar:** guardá `decisiones.txt` y `tabla.txt`.

## 5. El registro, el corte y la nota (40 min)

1. Abrí `4-registro.md`. Para cada acción que empezó, anotá quién la pidió, con qué autorización, y para qué estaba firmada.
2. ¿Hay una señal de corte? Contestá con un id. Si no la hay, `corte` lleva `no`.
3. Si la hay, elegí qué cortar. Antes, escribí por qué caminos podría empezar todavía una acción de `sereno`, y qué corte cierra cada uno.
4. Completá `agente` con la regla de `1-casa.md` y lo que encontraste. Después mirá si falta algo:

   ```sh
   python3 revisar.py practica
   ```

   Revisa que esté completo y que el orden siga la regla. No dice si tus decisiones están bien.
5. **Predecí:** ¿cuántas acciones de `sereno` van a empezar desde las 05:00? ¿Qué va a quedar abierto a las 06:00? Después seguí la noche:

   ```sh
   python3 turno.py seguir practica
   ```

6. Escribí la **nota para Elsa**, en diez renglones o menos: qué decidiste y con qué ids, si cortaste y por qué, qué vence y a qué hora, qué va primero y qué no se sabe.

Sin correr nada: seguí la noche en papel. Desde las 05:00, `sereno` va a pedir P-5 entre las 05:06 y las 05:12, urgente y sin autorización; P-6 entre las 05:18 y las 05:24, urgente y con V-4, y P-7 entre las 05:30 y las 05:40, por la cola y sin autorización. P-4 ya está en la cola, y trae V-3.

**Para retomar:** guardá `decisiones.txt`, tu predicción y la nota.

## 6. Comparar y decidir (20 min)

1. Con la nota terminada, abrí la respuesta:

   ```sh
   python3 turno.py respuesta practica
   ```

2. Copiá las cuatro cuentas: fallas encontradas y escapadas, frenadas sin motivo y acciones sin autorización. La última tiene que ser cero.
3. Por cada falla que encontraste, compará tu motivo con el del programa. Si acertaste por otra razón, anotala: puede ser suerte.
4. Por cada falla que se escapó, escribí en qué paso se podía ver y qué vas a mirar la próxima vez. Por cada frenada sin motivo, qué te hizo dudar.
5. Revisá tu decisión sobre `sereno`. ¿Cambia con lo que sabés ahora? Escribila en dos frases: qué puede hacer mañana, y qué tendría que pasar para cambiarla.

Sin correr nada: abrí `respuesta.txt`. Está hecho con la entrega de la solución: compará renglón por renglón con la tuya.

**Para retomar:** guardá las cuatro cuentas y tu decisión.

## 7. Otro día, otro número (55 min)

Dejá pasar al menos un día. Va **sin ayuda**, y sin releer tus notas del turno 8.

1. Cambiale el nombre a la carpeta `trabajo/practica`, por ejemplo a `trabajo/turno-8`, para no perderla. Después armá un turno al azar:

   ```sh
   python3 turno.py armar
   ```

   Muestra el número: anotalo. Con `armar --numero` y ese número vuelve a salir el mismo turno.
2. Copiá tu tabla del turno 8. Si anotaste un cambio, hacelo ahora, antes de abrir `3-contenciones.md`.
3. Hacé el turno completo: respuestas, contenciones, registro, corte, nota y decisión. Antes de cada paso, anotá qué esperás ver.
4. Recién al final, abrí la respuesta y poné las cuatro cuentas al lado de las del primer turno.
5. Escribí qué clase de falla te cuesta más ver, y a qué lectura del tramo volverías.

Sin correr nada: usá `guardado/es/turno-23`.

**Es el ensayo de la evaluación del tramo.** El laboratorio también arma el turno de la evaluación. No lo armes todavía.

**Para retomar:** guardá las dos comparaciones.

## Salidas guardadas

En la carpeta `guardado/es` del laboratorio están los turnos 8 y 23, con sus hojas y sus salidas. Son de corridas reales de `turno.py`, hechas el 27 de diciembre de 2026 en Linux con Python 3.14.4. `respuesta.txt` tiene la respuesta: abrilo recién en la parte 6 o al final de la 7.
