# Cuándo se puede decir «antes» (9 min)

En el planetario entraron dos personas más o menos cuando se apagó el proyector. Estas son las horas ya corregidas:

```text
P1  puerta   21:00:50 ±4  Delia sale
P2  puerta   21:03:11 ±4  Hugo entra
P3  puerta   21:03:13 ±4  Nora entra
C1  consola  21:03:15 ±3  la cuenta turno apaga el proyector
```

La lista está ordenada. Una lista siempre lo está: algún renglón tiene que ir arriba. Eso no quiere decir que el orden se sepa.

## Dos relojes distintos: mirar si los márgenes se tocan

P2 pasó entre las 21:03:07 y las 21:03:15. C1, entre las 21:03:12 y las 21:03:18.

```text
P2  Hugo entra    21:03:07 |--------| 21:03:15
C1  se apaga           21:03:12 |------| 21:03:18
```

Hay un rato que está en los dos. Hugo pudo entrar antes o después del apagón, y las horas no lo dicen. No hace falta dibujar cada vez:

> **Si la distancia es menor o igual que la suma de los márgenes, el orden queda en duda.**

| Par | Distancia | Suma de márgenes | ¿Se sabe el orden? |
| --- | --- | --- | --- |
| P1 y C1 | 145 s | 7 s | Sí: Delia salió antes |
| P2 y C1 | 4 s | 7 s | No |
| P3 y C1 | 2 s | 7 s | No |

Cuando la distancia es **igual** a la suma, los márgenes se tocan en un punto y las dos cosas pudieron pasar a la vez. Por eso ese borde también es duda.

## El mismo reloj: el error es el mismo

P2 y P3 están a 2 segundos, y sus márgenes suman 8. Con la regla de recién quedarían en duda. Pero los anotó **el mismo reloj**. Si adelantaba 203 segundos cuando entró Hugo, también adelantaba 203 cuando entró Nora: las dos horas se corren juntas. Hugo entró antes.

> **Dos eventos del mismo reloj, con horas distintas y sin un ajuste en el medio, conservan su orden.**

Lo que cuenta es el **reloj**, no el archivo. Dos registros que escribe la misma computadora comparten el error. Si alguien puso en hora el reloj entre los dos eventos, las marcas ya no se pueden comparar así nomás: primero se corrige cada una con el error que valía en su momento.

## Dudas que no se encadenan

A es de las 10:00:00, B de las 10:00:05 y C de las 10:00:10. Son tres relojes y todos tienen ±3. A y B están en duda, porque 5 es menos que 6. B y C, también. ¿Y A con C? Están a 10 segundos: A fue antes, seguro. Cada par se mira solo.

## Lo que ordena la lógica

A veces los relojes no alcanzan y otra cosa sí. Para que un servidor entregue un archivo, alguien tuvo que pedírselo: el pedido va primero, aunque las horas corregidas digan lo contrario por un segundo.

Ese orden sirve, y hay que decir de dónde sale. Va escrito como **deducción**, con su motivo. La lista de pares en duda dice solo lo que permiten los relojes.

## Para completar

Más tarde esa noche pasaron dos cosas más. El reloj de la puerta se puso en hora cuando marcaba las 21:30:00. Desde ahí, marca de más 0 segundos, con ±1.

```text
P4  puerta   marcada 22:04:58  Delia entra
C2  consola  marcada 22:04:20  la cuenta turno borra el informe de la función
```

Completá en papel, antes del chequeo:

- P4, corregida: ______ ± ___. Usé la fila de ______ porque ______.
- C2, corregida: ______ ± ___.
- Distancia: ___. Suma de márgenes: ___.
- ¿Se puede decir cuál fue primero? ______

La respuesta está al final de la solución de la práctica.

> **Fuente:** las dos reglas son propias y salen de la cuenta con intervalos. Que con registros de varios equipos el orden aparente puede ser falso, de «Inconsistent Timestamps», §2.3.1 de la [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), del NIST, dominio público en Estados Unidos.
