# Qué se contesta, a quién y cuántas veces

## Empezar por lo que hace cada persona

Si cada detalle ayuda a copiar, la primera pregunta no es de seguridad: **¿qué hace esta persona con la respuesta?** En el club de los molinos:

| Quién | Qué hace con la respuesta | Qué necesita |
| --- | --- | --- |
| Quien visita y mira la página | Sabe si hoy ve girar las aspas | «Frenar» o «girar» |
| Quien está de guardia, con cuatro molinos y dos manos | Elige cuál frenar primero | Un orden, o un puntaje que no empate |
| Quien mantiene el modelo | Compara la versión nueva con la anterior | El puntaje completo, en su computadora, donde ya está el archivo |

La página de afuera contesta la categoría. El orden queda en la pantalla del club. El puntaje completo ni siquiera pasa por la página. Nadie perdió algo que usara.

Lo contrario también es un error. Si a la guardia se le muestra solo la categoría y los cuatro molinos dicen «frenar», no sabe por dónde empezar. **Sacar detalle tiene un costo cuando alguien lo usaba.**

## Un límite por cuenta

La otra medida es un **límite de consultas** (*rate limit*): cada cuenta puede hacer hasta tantas por mes. Frena a quien pregunta mucho, sin mirar para qué pregunta. Corta también a quien tenía motivos: una feria con veinte molinos en un fin de semana, o alguien que revisa todo un año de registros.

Y se cuenta **por cuenta**. En la lectura anterior hicieron falta seis consultas para encontrar el umbral. Con un límite de dos por cuenta:

| Cuenta | Consultas |
| --- | --- |
| A | 32 y 16 |
| B | 24 y 20 |
| C | 18 y 17 |

Tres cuentas, seis respuestas, la misma tabla. Al modelo no le importa quién preguntó. Una sola cuenta también puede: dos este mes, dos el otro y dos el siguiente.

Entonces el límite no cambia **cuánto enseña** cada respuesta. Cambia **cuántas cuentas o cuántos meses** hacen falta. Eso vale algo si abrir una cuenta cuesta y si alguien mira mientras tanto.

## Qué se le suma

- **Que abrir cuentas no sea gratis:** comprobar quién la abre, o que pertenezca a un grupo conocido.
- **Un tope para todas juntas,** además del de cada una. También puede dejar sin servicio a quien no hizo nada.
- **Mirar el conjunto.** Muchas cuentas nuevas, o preguntas que recorren parejo todos los valores posibles, son un motivo para preguntar. No son una prueba: alguien puede estar revisando su depósito.
- **Una excepción que se pide.** Quien necesita más avisa, y se le sube el límite.

Ninguna garantiza que no haya copias. OWASP lo dice así: si el modelo se puede usar mucho, protegerlo de la extracción suele ser difícil.

## Antes de defender, ¿hay algo que perder?

Si los pesos están publicados, copiar no le saca nada a nadie: ya se pueden bajar. Si la copia no daña a nadie, un límite solo molesta. La defensa se justifica con la tabla de amenazas de la clase 1: qué se pierde, y quién puede hacerlo.

## Cómo se escribe el resultado

| Frase | ¿Se sostiene? |
| --- | --- |
| «Con solo la categoría, no se puede copiar» | No. Se encontró el umbral con seis consultas |
| «El límite de dos por cuenta frena la copia» | No. Alcanzan tres cuentas |
| «No sirvió de nada sacar el puntaje» | No. Con el puntaje alcanzaban dos consultas, y ahora hacen falta seis |
| «Con el puntaje, dos consultas; con la categoría, seis. Con dos por cuenta son tres cuentas o tres meses. Probamos una sola manera de copiar» | Sí |

La última dice **qué se midió, con qué manera de copiar y qué queda posible**. Otra persona puede encontrar una manera mejor: el número que mediste no es un piso.

## Ahora decidí vos

Sin ayuda. La salina va a abrir su modelo a otras salinas. Alguien propone: «Mostremos la probabilidad con un decimal y pongamos 50 consultas por cuenta. Así queda protegido». Las otras salinas solo tapan o dejan las pilas. Abrir una cuenta pide un correo y nada más. Escribí qué cambiarías y qué frase pondrías en lugar de «queda protegido». Las vas a comparar en el chequeo.

## Para llevarte

- Quien puede preguntar puede juntar respuestas y armar una copia, sin tocar el archivo.
- Menos detalle encarece la copia y no la impide. Una copia se mide con casos nuevos, contra no saber nada y con varias tandas de preguntas.
- Cada persona recibe lo que usa. Lo demás solo le sirve a quien copia.
- Un límite por cuenta corta también usos legítimos, y repartir las consultas lo esquiva. Suma tiempo y costo, no una garantía.

> **Fuentes:** dar la menor precisión que alcance para la tarea, limitar por cuenta y en total, que las cuentas múltiples esquivan el límite, encarecer abrir cuentas y que las consultas que recorren todos los valores pueden ser señal de copia y también uso legítimo salen de «OBSCURE CONFIDENCE», «RATE LIMIT», «MODEL ACCESS CONTROL», «UNWANTED INPUT SERIES HANDLING» y §2.4 de [AI Exchange](https://owaspai.org/docs/2_threats_through_use/), de OWASP, en inglés, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.es). Controlar la información que devuelve el sistema y los orígenes con demasiadas consultas, del §4.4.1 de la [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que la respuesta tiene que seguir sirviendo, del §7 de [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943), en inglés, solo enlace. Cambios: resumen con palabras propias y casos propios.
