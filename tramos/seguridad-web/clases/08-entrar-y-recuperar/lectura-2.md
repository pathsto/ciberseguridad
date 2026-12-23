# Un límite que se termina solo

## Probar sin que nadie diga basta

El taller ya contesta lo mismo. Igual se puede probar una contraseña detrás de otra contra `ana`, miles de veces. Hace falta un límite (*login throttling*).

El más simple es bloquear: después de cinco fallos, la cuenta se cierra hasta que alguien la abra. Frena a quien adivina. También le da un botón nuevo: con cinco claves cualquiera, **deja afuera a Ana**. No necesita saber nada, solo su nombre. Y puede hacerlo con todas las cuentas.

## Esperar cada vez más

La alternativa es una espera corta que se duplica. En el taller, los tres primeros fallos seguidos contestan `401`. El tercero, además, deja una espera:

| Fallos seguidos | Espera |
| --- | --- |
| 3 | 30 segundos |
| 4 | 60 segundos |
| 5 | 120 segundos |
| 8 o más | 900 segundos, el tope |

Quien se equivocó tres veces espera medio minuto. Quien prueba una lista queda en un intento cada 15 minutos: 96 por día. Durante la espera se contesta `429`, *Too Many Requests*, el código para «demasiados pedidos».

Hay tres decisiones chicas que cambian todo:

- **Durante la espera tampoco entra la clave buena.** Si entrara, el límite no serviría: quien prueba seguiría mandando claves, y la correcta entraría igual.
- **Un intento hecho durante la espera no suma otro fallo.** Si sumara, a quien insiste le alcanzaría con no parar para que la espera no termine nunca.
- **Entrar bien vuelve la cuenta a cero.**

El tope es lo que evita el bloqueo para siempre. Tiene un costo: quien insiste tiene 96 intentos por día, todos los días. Y si vuelve a fallar cada vez que se cumple la espera, Ana espera casi todo el día; su salida es el enlace de la lectura 3. El NIST, en su norma para organismos de Estados Unidos, elige distinto: a los 100 fallos seguidos, como mucho, esa contraseña se desactiva y hay que recuperar la cuenta. No es un error de nadie. Son dos riesgos, y el límite reparte entre ellos.

## Por nombre escrito

¿Dónde se anotan los fallos? Lo primero que sale es una columna en la tabla de cuentas. Pero `nadie` no tiene fila: nunca suma, nunca espera. Después de tres intentos, las respuestas son estas:

| | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| `ana` | 401 | 401 | 401 | 429 |
| `nadie` | 401 | 401 | 401 | 401 |

Otra vez se sabe quién tiene cuenta. El arreglo de la lectura 1 sigue ahí, y **el límite lo deshizo**.

Por eso se cuenta por el nombre que se escribió, exista o no. Y la comparación entre las dos cuentas se repite después de varios fallos, porque la primera vez las respuestas todavía son iguales.

Un cuidado: el nombre con el que se cuenta tiene que ser el mismo con el que se busca.

## Un reloj que se puede adelantar

Probar una espera de 15 minutos no puede llevar 15 minutos. La aplicación no le pregunta la hora al sistema directamente: llama a una función que está en su configuración. En la prueba, esa función es un **reloj simulado**, que marca siempre lo mismo hasta que lo adelantás:

```python
self.taller.reloj.avanzar(30)
```

Con eso, esperar es una línea. Las pruebas usan esa función; la aplicación en uso, el reloj de verdad.

## Para completar

Esto dice cuánto hay que esperar según los fallos seguidos. Falta una parte:

```python
def espera(cantidad):
    if cantidad < 3:
        return 0
    return min(30 * 2 ** ____, 15 * 60)
```

`2 ** n` es 2 multiplicado `n` veces, y `min` devuelve el menor de los dos: ahí está el tope. Con 3 fallos tiene que dar 30; con 4, 60. Pensá qué va en el hueco: lo vas a escribir en la práctica.

## Lo que este límite no frena

Este límite mira **un** nombre por vez. Quien prueba al revés, una sola contraseña muy común contra mil nombres, le suma un fallo a cada uno. Nadie llega a tres. Se llama *password spraying*.

Contra eso hacen falta otras cosas: no aceptar contraseñas muy usadas, contar también los fallos de todo el sitio y avisar cuando suben, y pedir un segundo factor, que hace que adivinar la contraseña no alcance.

> **Fuente:** el límite por cuenta, la espera que se duplica, el riesgo de dejar afuera a otras personas y el nombre de cada ataque, adaptados de «Protect Against Automated Attacks» y «Login Throttling» en [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción, valores y ejemplos propios. OWASP menciona también un bloqueo permanente después de varias esperas; acá no se usa, por el motivo que explica la lectura. El máximo de 100 fallos seguidos, de §3.2.2 de [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), solo se enlaza.
