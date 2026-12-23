# Una resolución de referencia

Las salidas son del laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3. Tus tokens, tus horas y tus tiempos van a ser otros.

## 1. Contar a mano

**La tabla de la segunda lectura:**

| Cómo se fabrica | Valores para probar | Por qué |
| --- | --- | --- |
| `random` con la hora en segundos | 7.201 | Una semilla por segundo |
| SHA-256 de la hora en segundos | 7.201 | Una entrada por segundo; el hash no agrega ninguna |
| `random` con la hora en milisegundos | Unos 7,2 millones | Mil semillas por segundo. Más trabajo, y sigue siendo poco |
| Con la hora en segundos y `BDN` al final | 7.201 | Lo fijo es conocido: no agrega nada |
| `secrets.token_hex(16)` | 2¹²⁸ | La hora no interviene |

**Los tres casos de la tercera lectura:**

- **12 dígitos hexadecimales en un enlace: no.** Son 12 × 4 = 48 bits, y la regla pide 128 para un enlace.
- **7 dígitos junto con el correo: sí.** Son 10 millones de valores, con tope de fallos, vencimiento y un solo uso.
- **SHA-256 del número de cliente: no.** Falla el primer punto. Quien conoce el número, o prueba todos, hace la misma cuenta. Los 64 dígitos no cambian nada.

**Las cuentas del punto 2:**

| Caso | Valores | Bits |
| --- | --- | --- |
| De 9:00:00 a 9:09:59 | 600 | Entre 9 (512) y 10 (1.024) |
| Un día entero | 86.400 | Entre 16 (65.536) y 17 (131.072) |
| Cinco cifras | 100.000 | Entre 16 y 17 |

Si en la primera te dio 599, restaste las horas y te faltó contar una de las dos puntas.

**El RFC 4086:**

- §3.4: en algunos sistemas el reloj promete microsegundos y los dígitos de más abajo salen siempre iguales, o el reloj avanza con saltos más grandes. Se muestran más cifras de las que cambian.
- §6.1.1: que pueda averiguar cuál es la cuenta que se hace, y que la semilla no tenga suficiente incertidumbre (*entropy*). Con las dos juntas, una cuenta complicada no ayuda.
- Los 128 bits existen y están escritos, pero el espacio que hay que recorrer (*search space*) es chico: un valor por cada hora posible.

## 2. Correr un programa

`con_semilla(5)` da dos veces lo mismo. `con_semilla(6)` da otro token que no se parece en nada, aunque 5 y 6 sean vecinos: por eso mirar el resultado no delata la semilla. `con_secrets()` da uno distinto cada vez.

`con_semilla` recibe un dato y `con_secrets` no. El resultado de la primera depende solo de ese dato: quien lo tiene, repite el token. En la segunda no hay ningún dato para repetir.

**Lo que esto no demuestra:** que los valores de `secrets` no se puedan adivinar. Viste dos distintos, nada más. La confianza sale de cómo está hecho, no de verlos.

## 3. El token de la hora

Las dos líneas que faltaban:

```python
        if con_semilla(semilla) == token:
            return semilla, intentos
```

- **Máximo de intentos:** 7.201, porque las dos puntas cuentan.
- **Dónde aparece:** la hora real está entre 0 y 1.799 segundos después de la aproximada, y la búsqueda empezó 3.600 antes. Tiene que caer entre el intento 3.601 y el 5.400. En la salida guardada, 3.949.
- **Tiempo:** centésimas de segundo.
- **Con el dato mejor:** `desde` es la hora aproximada y `hasta`, esa hora más 1.799. Son 1.800 candidatos. El intento es la semilla menos `desde`, más 1: 1798047348 − 1798047000 + 1 = 349.

Saber mejor la hora no cambió el token, y achicó el trabajo cuatro veces.

**Lo que demuestra:** que con el programa y la hora aproximada alcanza para reproducir este token. **Lo que no:** que un sistema real use la hora. Eso se lee en su código.

## 4. Lo que no aparece

- **Punto 1:** no. Los dos tienen 32 dígitos hexadecimales sin un orden visible.
- **Puntos 2 y 3:** los dos contestan `No apareció. Intentos: 7201`.
- **Punto 4:** ninguno lo dice. La misma respuesta salió para un token bueno y para uno que se puede buscar.
- **Punto 5:** 1.800 segundos por 1.000 son 1.800.000 candidatos, 250 veces los de la primera búsqueda. En la salida guardada apareció en el intento 349.301 y tardó 2,73 segundos. En el peor caso de esa máquina habrían sido unos 14.

| Que el de `secrets` no aparezca demuestra | No demuestra |
| --- | --- |
| Que no salió de `con_semilla` con ninguno de esos 7.201 segundos | Que no se pueda adivinar de otra manera |
| (Porque la búsqueda funciona: en la parte 3 encontró uno) | Que el token esté bien hecho: el de milisegundos tampoco apareció |

Para saber si un token está bien hecho hay que mirar el código que lo fabrica: de dónde sale el azar y cuánto se pide.

## 5. Cuatro formatos

```python
    return math.log2(simbolos ** largo)
```

`largo * math.log2(simbolos)` da lo mismo y también vale.

| | Bits | Enlace que trae solo el token | Código junto con la cuenta |
| --- | --- | --- | --- |
| C | 12,8: 7.201 valores | No: no sale de un generador para secretos | No, por lo mismo |
| A | 19,9: `bits(10, 6)` | No: menos de 128 | Sí: un millón de valores y tope de fallos |
| D | 41,4: `bits(36, 8)` | No: menos de 128 | Sí: 2,8 billones de valores y tope de fallos |
| B | 128: 16 bytes × 8 | Sí | Sí por la regla, aunque escribir 22 caracteres a mano es incómodo |

Están ordenados del más fácil al más difícil.

En **C** no se puede usar la función con los caracteres que se ven: `bits(16, 64)` da 256, pero los caracteres no se eligieron al azar, uno por uno. Salen todos de la hora. En **B**, `bits(64, 22)` da 132 y son 128: el último carácter no puede tomar cualquier valor. Ahí la cuenta que vale es la de los bytes que se pidieron.

El orden cambia si cambia lo que sabe quien ataca. Si pide la recuperación él mismo y ve la hora exacta, C baja a unos pocos valores. A, B y D no se mueven.

## 6. La propuesta del ticket

**Dictamen: no se aprueba así.**

- **Qué hay para probar.** `BDN`, la fecha y el número de reparación se conocen o se averiguan. Quedan las cuatro letras: 26 × 26 × 26 × 26 = **456.976 valores**, casi 19 bits.
- **Como enlace** no llega a los 128 bits. **Como código con tope de fallos** tampoco: la regla pide un millón de valores.
- **Con 100 fallos** por reparación, la chance contra una reparación es de 100 en 456.976, más o menos 1 en 4.570. Y el número de reparación se puede cambiar: quien prueba 100 combinaciones en cada una de 4.570 reparaciones con un pedido abierto acierta en promedio una vez.
- **Los 23 caracteres** no cuentan: 19 ya se saben.
- **Los 10.000 enlaces al azar** muestran que no entra quien prueba a ciegas. Nadie que conozca el formato va a cambiar la parte que ya sabe. La prueba no se parece a lo que haría quien ataca.
- **Lo que está bien:** `secrets`, el vencimiento, el uso único y el tope. No hay que tocarlo.

**El cambio más chico.** Vale cualquiera que cumpla la regla. Los más cortos:

1. Tratarlo como código junto con la reparación. Se puede, aunque vaya en un enlace, porque el enlace dice de qué reparación es y hay dónde contar los fallos. Alcanza con dejar cuatro caracteres y elegirlos entre 26 letras y 10 dígitos: 36⁴ = 1.679.616 valores. O con sumar una letra: 26⁵ = 11.881.376. Los dos cumplen, con el tope que ya tiene, y se siguen pudiendo leer por teléfono. Con seis letras en total, 309 millones, queda más lejos de quien prueba en muchas reparaciones.
2. Tratarlo como enlace: reemplazar las cuatro letras por `secrets.token_urlsafe(16)`. Ya no se lee por teléfono.

**Lo que no se puede saber con lo que hay:** si la página de verdad corta a los 100 fallos y anula el enlace usado. Está escrito en la propuesta; habría que probarlo en el sistema propio.
