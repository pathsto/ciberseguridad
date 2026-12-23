# Válida no quiere decir vigente

Para comparar con tu tabla de la lectura 2: ninguna de las tres pasa. La de Bruno era un simulacro. La que dice `irene` la firmó Bruno, y no pasa con la clave de Irene. `carla` no está en la lista.

## La misma orden, otra vez

El lunes Irene firma «Abrir la compuerta 3 durante 40 minutos» y el agente la cumple. El martes, alguien que había copiado el mensaje lo manda de nuevo. No cambió nada: mismo texto, misma firma, misma clave. **Pasa.** Si el agente mira solo la firma, inunda un campo.

A esto se le dice **repetición** (*replay*). Una firma no se gasta al usarla ni se entera de que pasó el tiempo. Tampoco deja de pasar porque Irene cambie de idea. Lo que hace falta para notarlo tiene que estar **dentro de lo firmado**, y el agente tiene que mirarlo:

| Dato dentro de la orden | Qué mira el agente | Qué frena |
| --- | --- | --- |
| Un número que no se repite | Si ya lo aceptó | La misma orden, dos veces |
| Hasta cuándo vale | Su propio reloj | Una orden vieja que nunca llegó a cumplirse |
| Para quién es | Su propio nombre | Una orden de otro agente |

Si estos datos viajaran al lado del texto, sin firmar, quien copia el mensaje los cambiaría.

La orden completa queda así:

```text
{"orden": 41, "para": "riego-norte", "accion": "abrir", "compuerta": 3, "minutos": 40, "vence": "2026-12-10 12:00"}
```

## Recordar el número, no la firma

Parece más simple guardar las firmas ya vistas y rechazar la que vuelva. Pero ML-DSA, usado como viene, mezcla un dato al azar en cada firma. Si Irene firma dos veces la misma orden, salen dos firmas distintas, y las dos pasan. Basta con que apriete «enviar» de nuevo porque no vio respuesta. Lo que identifica a la orden es su número.

Esa memoria tiene que sobrevivir a un reinicio. Si el agente la pierde, una orden que todavía no venció vuelve a parecer nueva.

## El orden de las preguntas

1. ¿Pasa la firma, con la clave de la lista y para este uso?
2. ¿Es para mí?
3. ¿Sigue vigente?
4. ¿Es la primera vez que veo este número?

La firma va primero porque, hasta comprobarla, el texto puede haberlo escrito cualquiera. Un agente que anota el número **antes** deja que un extraño mande una orden falsa con el número 42 y haga rechazar la 42 verdadera.

## Lo que se firmó y nada más

Se aprobaron esos bytes. Si la orden dice «compuerta 3», Irene aprobó ese número. Cuál es la compuerta 3 lo dice una tabla que está en otro lado y que la firma no cubre.

Con todo en orden, la instrucción puede ser mala. Una orden de 400 minutos firmada por Irene pasa las cuatro preguntas. Si hay un máximo razonable, es otro control, y lo pone el programa.

También pasa al revés. El agente puede firmar su propio registro: «abrí la compuerta 3 a las 10:05». Esa firma dice que lo afirmó la clave del agente. No dice que la compuerta se haya abierto.

## Para decidir sin ayuda

Caso ficticio. En un depósito de decorados de teatro, un agente mueve las grúas con órdenes firmadas por la jefa de escena. Las órdenes traen número y destinatario. No traen vencimiento. El agente guarda los números que ya cumplió y no los pierde.

El viernes, la red se cortó y una orden no llegó. La jefa movió el decorado a mano. El lunes vuelve la red y la orden del viernes llega por primera vez.

Antes del chequeo, escribí qué va a hacer el agente, por qué, y qué cambiarías. La lectura no lo resuelve.

## Para llevarte

- Una firma que pasa une unos bytes, una clave y un uso. No dice que la orden sea correcta ni que siga vigente.
- La clave sale de una lista que se guarda aparte, no del mensaje.
- Número, vencimiento y destinatario van dentro de lo firmado, y alguien tiene que mirarlos.
- Quien comprueba una firma no puede fabricarla. Quien comprueba un MAC, sí.

> **Fuente:** que ML-DSA usa por defecto un dato nuevo al azar en cada firma, del §3.4 del [FIPS 204](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf), del NIST, dominio público en Estados Unidos. Que muchas veces importa saber cuándo se firmó, del §4.2.3 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST, dominio público en Estados Unidos. Que un registro firmado no prueba que la acción haya ocurrido, y que hay que comprobar por separado a qué ejecución se refiere, de [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios en los tres: paráfrasis en español. Los casos y el orden de las cuatro preguntas son propios.
