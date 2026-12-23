# Sumar el camino completo

## Qué va antes de qué

Con los límites escritos, falta saber si el plan llega. Se hace en cuatro pasos:

1. **Partí del servicio** y anotá qué necesita para volver, y qué necesita cada una de esas cosas. Esa fila es la **cadena**.
2. **Poné un orden** en el que nada empiece antes que lo que necesita.
3. **Sumá las horas** hasta que el servicio esté de vuelta.
4. **Compará** con el límite. Si da igual o menos, cumple.

El error más común está en el paso 3: parar la cuenta cuando la pantalla vuelve a encender. Mientras el sistema no andaba, el trabajo siguió en papel, y hay que cargarlo. Hasta ese momento, los pedidos nuevos están en un lado y los de la mañana en otro.

Por eso cada sistema tiene que volver **antes** que el límite del servicio. Las guías llaman a ese plazo tiempo de recuperación (*recovery time objective*, RTO). En el taller, si el límite es de 5 horas y la carga lleva media, el formulario tiene que andar a las 4 horas y media.

## Un caso para completar

Seguimos en el taller ficticio. Arregla una sola persona, que hace una cosa por vez.

| Qué | Cuánto lleva | Qué necesita antes |
| --- | --- | --- |
| Red | 1 h | Nada |
| Agenda | 2 h | Red |
| Formulario | 1 h | Agenda |
| Facturación | 2 h | Red |
| Cargar lo anotado en papel | 30 min | Formulario |

La cadena de «recibir pedidos» es red → agenda → formulario → carga. Facturación no está en la cadena: hace falta, pero no para recibir pedidos.

| Orden | Cuándo se reciben pedidos, con todo cargado | ¿Entra en 5 horas? |
| --- | --- | --- |
| Red, agenda, formulario, **carga**, facturación | 1 + 2 + 1 + 0,5 = 4 h 30 | Sí |
| Red, agenda, formulario, facturación, **carga** | 1 + 2 + 1 + 2 + 0,5 = 6 h 30 | No |
| Red, facturación, agenda, formulario, **carga** | ___ | ___ |

Todos los órdenes hacen el mismo trabajo y terminan a la misma hora. Lo que cambia es **qué está listo primero**. Completá la última fila en tu hoja: la vas a contestar en el chequeo.

## Qué acorta y qué no

- **Achicar algo de la cadena** adelanta el servicio. Si la agenda vuelve en 1 hora, se gana 1 hora.
- **Sacar de en medio lo que no es de la cadena** también.
- **Sumar una persona** adelanta solo si le saca trabajo a la cadena. Quien espera que termine lo anterior no gana nada por estar acompañado.
- **Copiar más seguido** no adelanta nada: achica lo que se pierde. Al revés, recuperar más rápido no trae de vuelta lo que no estaba en la copia.

> **Fuente:** que el RTO va antes que el límite del servicio porque también lleva tiempo procesar lo pendiente está en [SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), §3.2.1, página 17, del NIST, en inglés, [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: traducción y resumen. Los cuatro pasos y el caso son propios.
