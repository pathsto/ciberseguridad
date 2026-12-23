# Cuándo nace, cuándo cambia y cuánto dura

## Qué guarda la tabla

El navegador recibe un **identificador**: 32 bytes al azar, escritos como texto. La base guarda esto:

| Columna | Qué es |
| --- | --- |
| `huella` | El hash SHA-256 del identificador |
| `cuenta_id` | De quién es, o vacío si todavía nadie entró |
| `destino` | La página que quería ver antes de entrar |
| `creada`, `usada` | Cuándo empezó y cuándo llegó el último pedido |

¿Por qué la huella y no el identificador? Porque quien lea la tabla, por ejemplo en una copia de respaldo, no puede usar lo que ve: el servidor espera un texto cuyo hash dé eso. Alcanza con un hash rápido. Una contraseña necesita uno lento porque la eligió una persona y se puede adivinar probando. Un texto de 32 bytes al azar, no.

La huella cuida la **tabla**. No sirve contra quien copió la cookie, que tiene el identificador entero.

## Nace antes de lo que parece

Fijate en `cuenta_id`: puede estar vacío. Alguien sin cuenta pide la reparación 1, y la aplicación lo manda a ingresar. Para llevarlo después a esa página, abre una sesión y anota el destino. **Ya hay cookie, y todavía no entró nadie.**

Cuando la persona escribe bien su contraseña, lo más corto es completar esa fila con su cuenta. Es lo que hace la tabla que vas a recibir, y tiene un problema:

1. Alguien usa la computadora del mostrador, sin cuenta, y se queda con una copia de la cookie.
2. Más tarde, Ana entra desde esa computadora. La fila pasa a ser de Ana.
3. La copia tiene el mismo identificador. Ahora también es de Ana.

Nadie robó la cookie de una persona que había entrado. Conocía el identificador **de antes**, y el ingreso le dio valor. Cuando alguien prepara eso a propósito se llama **session fixation**.

**Al entrar, el identificador se cambia y el anterior deja de existir.** La regla vale para cualquier cambio en lo que esa sesión puede hacer: un ingreso, una contraseña nueva, un rol distinto.

## Dos relojes

Hay salidas que no pasan nunca: la persona cierra la tapa y se va. Por eso cada sesión tiene dos plazos, y termina con el primero que se cumpla.

- **Por falta de uso** (*idle timeout*): cuánto pasó desde el último pedido. Cubre la computadora que quedó sola.
- **Por tiempo total** (*absolute timeout*): cuánto pasó desde que entró, la use o no.

El segundo parece de más y no lo es. Quien tiene una copia puede usarla cada diez minutos, y cada pedido vuelve a poner el primer reloj en cero. Contra eso, solo cuenta el total.

¿Cuánto? Depende de qué se cuida y de cómo se trabaja. OWASP da como ejemplos entre 15 y 30 minutos sin uso para aplicaciones de poco riesgo, y entre 4 y 8 horas en total si se usa toda la jornada. Aclara que son ejemplos y no límites. El taller eligió 30 minutos y 8 horas.

Los dos relojes van **en el servidor**. Una cookie también puede llevar una fecha de vencimiento, pero esa la cumple el navegador. Quien tiene una copia no tiene por qué cumplirla.

## Probar ocho horas sin esperar

La aplicación no llama directo a la hora del sistema. Usa `AHORA`, una función que recibe en su configuración. En la prueba se le da otra, un **reloj simulado**, que se adelanta con una línea:

```python
taller.reloj.adelantar(31 * MINUTO)
```

Con dos relojes, cada prueba tiene que dejar que actúe uno solo. Si adelantás nueve horas de golpe, vencen los dos y no sabés cuál cerró.

## Para completar: la biblioteca

En la aplicación de una biblioteca, una sesión dura 10 minutos sin uso y 2 horas en total. Falta una parte:

```python
SIN_USO = 10 * 60
TOTAL = 2 * 3600


def vigente(fila, ahora):
    return ahora - fila["usada"] <= SIN_USO and ____
```

Pensá qué va en el hueco, y qué cambiaría si en lugar de `and` dijera `or`.

> **Fuente:** guardar el hash de un identificador al azar, cambiarlo al entrar y destruir el anterior, los dos vencimientos, sus rangos y que se cumplen en el servidor, adaptados de «Server-Side Session Token Storage», «Renew the Session ID After Any Privilege Level Change» y «Session Expiration» en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Los programas son propios.
