# Un informe con dos lectores

## Quien decide y quien mantiene

El mismo trabajo se cuenta dos veces. Quien coordina tiene que **decidir**: qué se hace, cuánto cuesta y qué riesgo acepta. Quien administra los sistemas tiene que **mantenerlo**: repetir una comprobación, entender un cambio, saber qué mirar el mes que viene.

Si le das a la primera persona el detalle de la segunda, no decide: te cree, o deja el informe para después. Si le das a la segunda el resumen de la primera, no puede hacer nada con él.

Por eso van separados. Una página adelante, que se entiende sola. El resto, atrás.

## Una decisión, su costo y lo que queda

Un hallazgo no es una decisión. «La puerta del depósito no cierra» informa. «Cambiar la cerradura: dos horas y la llave nueva la tiene una sola persona» se puede contestar con un sí o un no.

Cada decisión lleva tres cosas:

- **Qué proponés.** Una acción, no un tema. «Seguridad de las cuentas» es un tema.
- **Cuánto cuesta.** En la unidad que esa persona maneja. Si no sabés una parte, decí cuál.
- **Qué riesgo queda aunque diga que sí.** Es lo que más se olvida. Sin eso, un «sí» suena a «problema terminado».

## Un caso resuelto

Caso ficticio. Una huerta comunitaria riega con un programa que abre las canillas de noche. Alguien lo revisó y escribió esta primera página:

> Se detectó que el controlador no validaba el origen de las peticiones en la LAN, por lo que se procedió a la implementación de un ACL. Se recomienda evaluar la redundancia del sensor. El sistema quedó securizado.

Rosario, que coordina la huerta, no puede hacer nada con eso. La segunda versión:

> Hasta el martes, cualquiera con la clave del wifi podía abrir las canillas. Lo corregí: ahora solo se abren desde el teléfono de Damián.
>
> Necesito que decidas si compramos un segundo sensor de humedad. Son cuatro horas de trabajo. Si se rompe el que hay, el programa riega como si la tierra estuviera seca. Con dos, eso se nota. Lo que ninguno de los dos evita es un corte de luz.

Mirá qué cambió:

1. **Aparece quién hace cada cosa.** «Se procedió a la implementación» no dice quién. «Lo corregí», sí.
2. **El problema se cuenta por lo que podía pasar**, y no por el nombre de la pieza.
3. **Las siglas se fueron.** Damián las va a encontrar en la parte técnica, donde le sirven.
4. **La recomendación se volvió una pregunta que se contesta.** Tiene costo y tiene lo que queda sin resolver.
5. **«Quedó securizado» desapareció.** Era la frase más tranquilizadora, y ninguna prueba la sostenía.

Escribir claro no es decir menos. La segunda versión tiene un dato que la primera escondía: qué pasa si el sensor se rompe.

> **Fuente:** separar un resumen para quien dirige, sin jerga y contado por su efecto, de los hallazgos para el equipo técnico sale de las secciones 2 y 3 de [Reporting Structure](https://wstg.owasp.org/latest/18-Reporting/01-Reporting_Structure/), en la Web Security Testing Guide de la OWASP Foundation, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Decir quién hace qué y sacar los verbos escondidos, de [Writing for understanding](https://digital.gov/guides/plain-language/writing), de Digital.gov, dominio público en Estados Unidos. Cambios: resumen, traducción propia y ejemplo.
