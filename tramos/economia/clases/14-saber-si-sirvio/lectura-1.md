# Lo que habría pasado igual (8 min)

Compraste algo para que haya menos problemas, y hubo menos problemas. Es tentador terminar ahí. Pero los problemas también suben y bajan por otras razones: cambia la temporada, se va un cliente grande, la gente aprende.

La pregunta que sirve es otra: **¿cuántos habría habido sin el gasto?**

## Un caso resuelto

**Caso ficticio.** Los números de esta clase son inventados, y los montos van sin moneda.

Una ciudad tiene dos piletas municipales, Centro y Parque. En las dos, a veces alguien del personal escribe mal su contraseña varias veces y la cuenta se bloquea. Centro empezó a usar un programa que recuerda las contraseñas. Parque, no.

| Cuentas bloqueadas | Trimestre anterior | Trimestre con el programa |
| --- | --- | --- |
| Centro, con programa | 30 | 18 |
| Parque, sin programa | 28 | 24 |

Se resuelve en tres pasos:

1. **Cuánto cambió cada una.** Centro bajó 12. Parque bajó 4, sin comprar nada.
2. **Qué habría pasado en Centro sin el programa.** Si Centro hubiera cambiado igual que Parque, también habría bajado 4: 26 bloqueos.
3. **Cuánto se le puede atribuir al programa.** Con el programa hubo 18, y sin él se esperaban 26. La diferencia es 8.

Los 12 mezclan dos cosas: lo que bajó por el programa y lo que iba a bajar igual. La otra pileta sirve para separarlas.

## Cómo se llama

Lo que habría pasado sin el gasto se llama **contrafáctico** (*counterfactual*). Nunca se ve: Centro no puede vivir el mismo trimestre dos veces. Se estima, y acá se estima con Parque.

La cuenta se llama **diferencia en diferencias** (*difference-in-difference*): se resta el cambio de una y el cambio de la otra. También da lo mismo si mirás cuánto las separa:

- antes, Centro tenía 2 más que Parque;
- después, 6 menos;
- lo que las separa cambió 8.

Esta segunda forma va a ser cómoda cuando haya muchos trimestres.

## La condición

Los 8 valen **si Centro, sin el programa, hubiera cambiado igual que Parque**. Es una suposición. Se puede hacer más creíble, pero no demostrar. Para eso mirá dos cosas:

- **Qué hacían antes.** Si las dos venían subiendo y bajando juntas, es razonable pensar que iban a seguir así. No hace falta que tengan la misma cantidad: hace falta que se muevan parecido.
- **Qué más cambió.** Si ese trimestre Centro perdió a la mitad de su personal, la baja puede venir de ahí. Lo que cambia en las dos no molesta, porque se resta. Lo que cambia en una sola, sí.

También importa que la otra sede no haya recibido el gasto a medias. Si el personal de Parque ya usaba el programa por su cuenta, dejó de mostrar lo que pasa sin él.

> **Fuente:** el método, su condición y la necesidad de mirar qué más cambió salen de «A2.7. Difference-in-difference», en el [anexo A del Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-annex-a-analytical-methods-for-use-within-an-evaluation-html), de HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción, resumen y un caso propio.
