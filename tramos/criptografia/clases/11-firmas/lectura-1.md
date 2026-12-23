# Qué dice una firma que pasa

## Una orden para una compuerta

Caso ficticio. Un consorcio de riego reparte el agua de un canal entre varios campos. Un **agente**, es decir, un programa que recibe tareas y las hace con las herramientas que le dieron, abre y cierra las compuertas del norte. Se llama `riego-norte`. Irene trabaja en la oficina y le manda órdenes:

```text
Abrir la compuerta 3 durante 40 minutos
```

El mensaje cruza una red que usa mucha gente. El agente necesita saber si la orden es la que mandó Irene. Para eso, Irene la **firma**.

Una **firma digital** usa dos claves que se crean juntas:

- La **clave privada** hace firmas. La tiene solo Irene.
- La **clave pública** comprueba firmas. La puede tener cualquiera.

De la pública no se puede sacar la privada con ningún método práctico conocido. Por eso la pública se puede repartir.

En esta clase usamos **ML-DSA**, un algoritmo que normalizó el NIST, el organismo de estándares de Estados Unidos. Está pensado para resistir también a quien tenga una computadora cuántica grande. No vas a ver su matemática: lo usa una biblioteca, y vos tenés que saber qué te contesta.

## Qué se firma: los bytes

Una computadora guarda un texto como una fila de números chicos, los **bytes**. La firma se calcula sobre esos bytes, no sobre lo que quieren decir.

Comprobar una firma necesita tres cosas: los bytes que llegaron, la firma y la clave pública. La respuesta es una de dos: **pasa** o **no pasa**. Esto es una salida real del laboratorio:

```text
PASA     Abrir la compuerta 3 durante 40 minutos
NO PASA  Abrir la compuerta 3 durante 90 minutos
```

La segunda orden llevaba la firma de la primera. Con un solo carácter distinto ya no pasa. Tampoco pasaría si alguien agregara un espacio que no cambia el sentido.

## Un caso resuelto

Llega la orden de los 40 minutos, con una firma que pasa con la clave pública de Irene. ¿Qué se puede afirmar?

| Afirmación | ¿Lo dice la firma? | Por qué |
| --- | --- | --- |
| Estos bytes son los que se firmaron | Sí | Si hubieran cambiado, no pasaría |
| Los firmó quien tenía la clave privada de Irene | Sí | Sin ella no se puede hacer una firma que pase |
| Los firmó Irene en persona | No del todo | Alguien pudo copiarle la clave o usar su computadora |
| Abrir la compuerta 3 es lo correcto | No | Irene pudo equivocarse de compuerta |
| La orden es de hoy y no se cumplió todavía | No | Los mismos bytes con la misma firma pasan hoy, mañana y dentro de un año |

Las dos primeras filas son lo que una firma promete. Las otras hay que resolverlas de otra manera: cuidando la clave, revisando el contenido y anotando qué se cumplió.

## Quién puede fabricar una

Hay otra forma de saber si un mensaje cambió: un **MAC** (*message authentication code*). Se calcula con el mensaje y una clave **secreta compartida**: la misma en los dos lados. Quien recibe repite el cálculo y compara.

Ahí está la diferencia. Para comprobar un MAC hay que tener la misma clave que sirve para hacerlo. Si el agente puede comprobar un MAC de Irene, también puede fabricar uno. Con una firma, el agente tiene solo la clave pública: comprueba y no puede firmar por ella.

| | MAC | Firma |
| --- | --- | --- |
| Clave para hacerla | La compartida | La privada |
| Clave para comprobarla | La misma | La pública |
| ¿Quien comprueba puede fabricar? | Sí | No |

Un MAC no está mal: es más corto y más rápido, y alcanza cuando los dos lados confían entre sí. No alcanza cuando después hay que mostrar cuál de los dos lo escribió.

Antes del chequeo, tapá las dos tablas y decí de memoria qué dos cosas afirma una firma que pasa.

> **Fuente:** para qué sirve cada clave, que solo quien tiene la privada puede firmar y que todo depende de que siga secreta, del §4.2.3 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español y caso propio. Que las firmas cuestan más que un MAC, del comienzo de su §4.2. Que ML-DSA está pensado para resistir a una computadora cuántica grande, de la presentación del [FIPS 204](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf), del NIST, dominio público en Estados Unidos. Que quien puede comprobar un MAC también puede fabricarlo, de la pregunta 6 de [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), adaptado. La salida es del laboratorio de esta clase, recortada.
