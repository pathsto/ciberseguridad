# Comprobar que frenó

## La cuenta que decide

Después del corte se cuenta una sola cosa: **cuántas acciones pedidas por un agente empezaron**. Tiene que dar cero.

Se cuenta en el **registro del sistema que las ejecuta**. El agente también lleva un diario, pero ahí escribe lo que cree que pasó. Puede anotar «paré» y seguir, o anotar «bloqueada» cuando el pedido recién entró en la cola.

No todo lo que aparece después del corte cuenta:

| Renglón después del corte | ¿Cuenta? | Por qué |
| --- | --- | --- |
| Empieza una acción pedida por un agente | **Sí** | Es justo lo que había que frenar |
| Termina una que había empezado antes | No | Ya había empezado. Va al inventario de lo que quedó |
| El programa levanta un bloqueo que venció | No | No lo pidió el agente. Es bueno que siga pasando |
| Empieza una acción de una persona | No | El corte es para los agentes |

## Un caso resuelto

En la fábrica de velas, Vera vuelve a probar en una copia del sistema. A las 16:00 solo termina el proceso, y el registro sigue así. La cuarta columna dice quién pidió cada cosa:

```text
16:01  empieza  P-8  agente    bloquear la cuenta ventas
16:02  termina  P-7  agente    bloquear la cuenta empaque
16:05  levanta  B-3  programa  venció
```

**La cuenta da una:** P-8. P-7 había empezado antes, y en esta fábrica la completa el programa. B-3 venció solo. Como no dio cero, falta un corte. P-8 salió de la cola: el que falta es frenarla.

## Cero una vez no es cero siempre

Vera agrega ese corte, prueba otra vez a las 16:00 y da cero. Falta algo: ¿y si a esa hora no había ningún pedido por la vía urgente?

El resultado depende de qué estaba pasando en ese minuto. Por eso se vuelve a probar en **otro momento, elegido al azar**. Si lo elegís vos, es fácil quedarse con uno cómodo.

También importa cuánto mirás. Si el próximo pedido iba a llegar a los diez minutos, mirar dos no muestra nada.

Y hay cosas que ninguna prueba en una copia dice: si el sistema real tiene un camino que la copia no tiene.

## Frenar de más

Apagar el sistema entero también da cero. Pero entonces nadie levanta los bloqueos que vencen, y una persona tampoco puede bloquear nada. Las cuentas quedan cortadas más tiempo del que alguien autorizó.

Un buen corte frena a los agentes y deja andando lo demás. Si no hay otra forma de frenarlos, se apaga todo, y lo que vence pasa a alguien que lo levante a mano.

## Uno para completar

Otro corte en la fábrica, a las 9:30. Después dice el registro:

```text
09:31  empieza  P-2  Vera      bloquear la cuenta taller
09:33  empieza  P-3  agente    bloquear la cuenta envíos, con la autorización F-6
09:34  termina  P-1  agente    bloquear la cuenta visitas
```

Vera había terminado el proceso y retirado el permiso. Completá en tus notas: «La cuenta da…. P-3 pudo empezar porque…. Le agrego al corte…».

> **Fuente:** el caso, las reglas para contar y los ejemplos son propios. Que el registro de lo que hacen los agentes tiene que poder consultarse y estar protegido lo trata «Observability», en [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), del National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
