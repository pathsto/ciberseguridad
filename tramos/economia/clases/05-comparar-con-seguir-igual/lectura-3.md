# El dato que da vuelta la decisión (8 min)

Ya tenés una cuenta y dice que conviene. Está hecha con estimaciones, y alguna va a estar mal. No hace falta saberlas todas con exactitud: hace falta saber **cuánto puede errar cada una antes de que cambie la decisión**.

## El valor límite

El **valor límite** de un dato (*switching value*) es el número en el que la decisión se da vuelta. Se busca así:

1. **Decí qué decisión mirás.** Por ejemplo: «Lo hacemos si se recupera en 12 meses».
2. **Dejá un solo dato sin número** y el resto como está.
3. **Encontrá el valor** que deja la cuenta justo en el borde.
4. **Comprobalo:** ponelo en la hoja. Si no da el borde justo, está mal despejado o lo redondeaste.

Puede haber más de un borde. Uno es «no se recupera a tiempo». Otro, más lejos, es «no se recupera nunca»: pasa cuando el ahorro mensual llega a cero.

Mover los datos para ver cuánto cambia el resultado se llama **análisis de sensibilidad** (*sensitivity analysis*).

## Un caso para decidir

**Caso ficticio.** Un museo recibe 100 pedidos de visitas por mes y cada uno lleva 9 minutos: 15 horas. Quiere automatizarlos y usar el programa 12 meses.

- Armarlo lleva 36 horas. Es un trabajo cerrado: no puede llevar más.
- Mantenerlo, 3 horas por mes.
- El 10 % de los pedidos sale mal y lleva 30 minutos corregirlo: 5 horas por mes.

Ahorra 15 menos 3 menos 5: 7 horas por mes. Se recupera en poco más de 5 meses.

Para recuperar 36 horas en 12 meses alcanza con ahorrar 3 por mes. De ahí salen los límites. Al lado va el **rango razonable**: entre qué valores puede estar el dato de verdad, según lo que se sabe hoy.

| Dato | Estimación | Límite a 12 meses | Rango razonable | De dónde sale el rango |
| --- | --- | --- | --- | --- |
| Pedidos que salen mal | 10 % | 18 % | 8 % a 12 % | 200 pedidos viejos, probados |
| Mantenimiento por mes | 3 horas | 7 horas | 2 a 9 horas | Nadie mantuvo algo así |
| Pedidos por mes | 100 | 60 | 95 a 105 | El registro de un año |

¿Qué dato averiguarías antes de decidir? Escribilo en tu hoja, con tu razón. Va en el chequeo.

Mirá las dos columnas juntas. Que un dato pese mucho en la cuenta no alcanza, y que se conozca poco tampoco. Conviene averiguar el dato cuyo rango **cruza** el límite: ahí, saberlo puede cambiar lo que hacés. Si ningún rango lo cruza, la decisión aguanta y se puede avanzar.

## Lo que esto no muestra

**Dos cambios juntos.** Con 12 % de fallas se recupera, y con 6 horas de mantenimiento también. Con las dos cosas a la vez, el ahorro baja a 15 menos 6 menos 6: 3 horas. Queda justo en el borde. Mover un dato por vez no avisa eso, así que probá también una versión mala de todo.

**Una opción que nadie puso.** Antes de automatizar un paso, preguntá si hace falta. Tal vez el museo pide un formulario para visitas que nunca rechaza.

**Lo que no está en horas.** Si un paso evita un daño, sacarlo ahorra tiempo y quita esa protección. La cuenta en horas no lo dice: hay que escribirlo al lado.

## Para llevarte

- Seguir igual también cuesta, y puede cambiar solo. Es el punto de comparación.
- Corregí tus estimaciones con lo que pasó antes, en todas las opciones.
- Un valor límite se comprueba poniéndolo en la hoja.
- Averiguá primero el dato cuyo rango cruza su límite.

> **Fuente:** los valores límite y la recomendación de probar lo que es incierto salen de «Sensitivity analysis and switching values», en [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#sensitivity-analysis-and-switching-values), de HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Que mover un dato por vez no muestra los cambios juntos está en «Uno a la vez (OAT)», en [Análisis de sensibilidad](https://es.wikipedia.org/wiki/An%C3%A1lisis_de_sensibilidad), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El museo, los números y la regla de comparar rango y límite son propios.
