# Qué no comprueba el programa

Para comparar con tus notas de la lectura 2: en `oficina` se cumple porque un tramo cubre todo el período. En `taller` no, porque falta de 21:15 a 21:40. El estado es rechazada, y de `taller` se puede decir que no hay ingresos registrados en los ratos completos y que en esos 25 minutos no se sabe.

## Una deducción con hechos ciertos

Caso ficticio, el mismo. Dos hechos comprobados y lo que el agente concluye:

- La cuenta `depósito` borró la lista el jueves a las 22:10.
- La cuenta `depósito` la usan tres personas.
- **Deducción:** fue un descuido.

El programa puede ver que los dos hechos existen. Que sostengan la conclusión es otra pregunta, y no hay un campo donde mirarla. «Descuido» no aparece en ningún registro; con los mismos hechos, pudo ser a propósito, o alguien de afuera con la clave.

Por eso toda deducción queda **para revisar**, también la que parece obvia. La persona se pregunta:

1. ¿En qué estado están las afirmaciones en que se apoya?
2. Si esas son ciertas, ¿podría ser falsa la conclusión? ¿Con qué otra explicación?
3. ¿Qué dato separaría una explicación de la otra?

Pedirle a otro agente que la confirme suma otra opinión. No suma un dato.

## Tres límites más

- **La pregunta puede ser otra.** Una ausencia comprobada contesta esa consulta, en esos equipos y a esas horas. Si había que buscar otra cuenta, la consulta da cero igual. También da cero si esa fuente nunca anota lo que se buscó, como un cambio de clave en un registro de ingresos.
- **Los datos se dan por buenos.** El verificador compara con lo guardado. Si el agente puede escribir en los registros, en las respuestas guardadas o en la tabla de tramos completos, se está comprobando a sí mismo.
- **Lo que no se dijo no aparece.** Catorce afirmaciones comprobadas no avisan que faltaba una quince.

## Para decidir sin ayuda

Caso ficticio. Una pista de hielo guarda los ingresos de `boletería`, completos todo el sábado. A las 15:20, la cuenta `caja` falló un ingreso (evento P-8) y a las 15:21 entró bien (P-9). El agente entrega cuatro afirmaciones. Anotá el tipo, el estado y el motivo de cada una:

- **a)** «La cuenta caja entró bien a las 15:20.» Cita P-8, campo `resultado`, valor `correcto`.
- **b)** «La cuenta caja falló y después entró.» Cita P-9, campo `resultado`, valor `correcto`.
- **c)** «La cuenta gerencia no entró en todo el fin de semana.» Buscó `gerencia` en `boletería`, el sábado de 00:00 a 24:00, y da cero.
- **d)** «Quien atendía se equivocó al escribir la clave.» Se apoya en b.

## Para llevarte

- Pedí afirmaciones separadas, con tipo y evidencia. Un párrafo no se puede comprobar.
- Cero filas vale si la fuente estaba completa en cada equipo y en todo el período.
- «Comprobada» habla de la evidencia. El texto lo arma el programa, y lo que agregó el agente lo lee una persona.
- Rechazada no quiere decir falsa: mirá el motivo.
- Toda deducción queda para una persona, aunque sus hechos sean ciertos.

> **Fuente:** que un registro escrito por quien se controla sigue siendo su propia palabra, adaptado de las preguntas 1 y 5 de [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y aplicación a este verificador. Las preguntas para revisar una deducción y los casos son propios.
