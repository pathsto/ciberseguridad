# El ensayo del oral

**Ayuda permitida: sin ayuda.** Podés usar papel, la terminal y `diagnostico.py`. Nada de apuntes ni buscadores. No leas «El caso» hasta tener el reloj listo. Es ficticio.

Es un ensayo: te muestra dónde te trabás y no vale como oral del tramo, aunque lo hagas con otra persona. No incluye los desafíos, que todavía no están publicados, ni las preguntas de dos tramos anteriores. Para esas, otro día, elegí una pregunta de la autoevaluación final de dos tramos que ya cursaste y contestala en voz alta.

## Preparar (5 min)

En la carpeta del laboratorio, corré `bash preparar.sh`. Después elegí cómo lo vas a hacer:

- **Con otra persona.** No hace falta que sepa del tema. Mira el reloj, y antes de cada orden te pregunta: «¿qué esperás que salga?». Al final te hace una repregunta.
- **Sin otra persona.** Hablá en voz alta igual, como si se lo explicaras a alguien. Decí lo que esperás **antes** de apretar Enter. Si podés, grabate, y borrá la grabación al terminar.
- **Si no hablás o ahora no podés hacerlo en voz alta.** Elegí una de las dos de arriba y hacelo como te comunicás siempre: en señas, con una aplicación que lea lo que escribís o escribiendo de corrido. Si tu forma lleva más tiempo, seguí hasta terminar y anotá cuánto usaste.

**Sin Python,** decí igual qué esperás de cada orden. La otra persona te lee la salida, que está en la solución; si no hay nadie, tapá la solución con una hoja y bajala de a un punto.

Este reparto del tiempo es nuestro. Quien tome tu oral puede usar otro.

| Minutos | Qué hacés |
| --- | --- |
| 0 a 4 | Punto 1: leés una captura |
| 4 a 13 | Puntos 2 y 3: diagnosticás y reparás |
| 13 a 17 | Punto 4: predecís un cambio y lo comprobás |
| 17 a 20 | Punto 5 y una repregunta |

## Qué se mira

- Decís qué esperás **antes** de cada prueba y de cada cambio.
- Separás lo que viste de lo que deducís.
- Para cada mensaje, decís quién lo pudo mandar.
- Proponés dos causas y una prueba que las separe.
- Hacés un cambio por vez y repetís el mismo pedido.
- Tu reparación no permite nada que la tabla no pida.
- Cuando no sabés, lo decís y contás cómo lo averiguarías.

## El caso (20 min)

Poné el reloj y recién ahí leé.

Un refugio de montaña tiene dos redes unidas por `r1`. En `puerta` está `guardia`, `10.160.10.21`. En `sala` está `camas`, `10.160.20.14`, con el programa que dice qué camas hay libres, en TCP 7700, por HTTP. En las dos redes, `r1` tiene la dirección que termina en 1. Solo usan IPv4. La tabla tiene una fila: `puerta` → `camas`, TCP 7700, sí. Lo demás, no. `guardia` no puede abrir la página, y hay más de una falla.

1. Ayer alguien probó y guardó esta captura, tomada en `guardia` y armada por `diagnostico.py`. Anotó al lado: «`camas` rechaza la conexión». Explicá los dos renglones, decí de dónde salen `seq 0` y `ack 1001`, y si la nota está bien.

   ```text
   IP (ttl 64) 10.160.10.21.41000 > 10.160.10.1.7700: Flags [S], seq 1000, length 0
   IP (ttl 64) 10.160.10.1.7700 > 10.160.10.21.41000: Flags [R.], seq 0, ack 1001, length 0
   ```

2. Hacé el pedido como corresponde. Decí dos causas para lo que ves y elegí una prueba que las separe. Reparalo en `trabajo/refugio.txt`.

   ```sh
   R=trabajo/refugio.txt
   python3 diagnostico.py pedir $R guardia http://10.160.20.14:7700/
   python3 diagnostico.py capturar $R guardia 10.160.20.14 7700 camas
   python3 diagnostico.py mostrar $R r1
   ```

3. Repetí el pedido. Decí qué cambió, qué queda descartado y cuál es la causa que sigue. Reparala y corré `bash check.sh refugio`.
4. Agregá **al final** de las reglas de `r1` esta línea. Predecí si `guardia` sigue abriendo la página y si cambia algo de lo que pasa. Comprobalo con el pedido y con `check.sh`.

   ```text
   regla iifname "puerta" ip daddr 10.160.20.0/24 drop
   ```

5. Contá una decisión de tu proyecto y qué te haría cambiarla. Si no lo empezaste, decí qué tres redes pondrías y una fila del «no» que probarías primero.

**Repreguntas, para elegir una.** Si no hay otra persona, con un dado: 1 o 2, la primera; 3 o 4, la segunda; 5 o 6, la tercera. «¿Por qué un `ping` a `camas` no te sirve acá?». «Ya anda. ¿Qué te falta comprobar?». «¿Cómo sabés que ese RST lo mandó `camas`?».

Si te trabás más de un minuto, anotá dónde y pasá al siguiente. A los 20 minutos pará, salvo que tu forma lleve más tiempo. Lo que quedó sin hacer también es un resultado.

## Anotar y comparar (15 min)

1. Sin corregir nada, escribí en una línea qué dijiste en cada punto y dónde te trabaste. Al lado, tu seguridad de 1 a 5.
2. Guardá esas líneas en el sitio y recién después abrí la solución. Al lado de cada renglón de su lista, copiá la frase que dijiste. Si no hay frase, ese punto falta.

El caso y el reparto del tiempo son propios. Lo que piden la práctica en vivo y el oral sale del [plan del tramo](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/tramo.json).
