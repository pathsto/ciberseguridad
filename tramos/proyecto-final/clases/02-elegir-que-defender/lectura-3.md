# Un plan que entra

## De cómo está a cómo tendría que estar

El marco de seguridad del NIST propone escribir dos descripciones de la organización: la **actual**, con lo que consigue hoy, y la **objetivo**, con lo que eligió conseguir. Lo que falta para ir de una a la otra es el plan, y tiene prioridades porque el tiempo no alcanza para todo.

Tu tabla de accesos dice cómo está. Tus escenarios dicen qué conviene cambiar. Queda elegir.

## Las horas obligan a elegir

Las medidas no se eligen de a una, mirando solo cuál es mejor. Compiten por las mismas horas. Tres preguntas ayudan:

1. **¿A qué escenario responde?** Si a ninguno, sobra, aunque sea una buena práctica.
2. **¿Qué parte cambia?** Que pase menos veces, que no llegue a pasar o que cueste menos. Una copia que se puede restaurar no evita que se borre una hoja: achica el daño.
3. **¿Qué deja afuera?** Una medida de 10 horas también cuesta las tres de 3 horas que ya no entran.

A veces una medida sola no cierra un escenario. Si los teléfonos se ven en dos lugares, arreglar uno deja el otro abierto.

El plan se compara también con **no hacer nada**. No es una opción ridícula: cuesta 0 horas y no rompe ninguna tarea. Lo que hay que escribir es qué sigue siendo posible si se elige eso.

## Qué prueba tendría que fallar hoy

Para cada medida, escribí una prueba que **hoy** dé mal y que daría bien con la medida puesta. No hace falta programarla todavía. Alcanza con decir quién hace qué, qué pasa hoy y qué tendría que pasar.

| Floja | Sirve |
| --- | --- |
| «Verificar la seguridad de las copias» | «Restauro la última copia en una carpeta vacía y busco el préstamo de ayer. Hoy no está» |

Si no podés imaginar una prueba que falle hoy, puede ser que el problema no exista, que ya esté resuelto o que la medida sea demasiado vaga.

## Lo que pide la ley puede cambiar el orden

Una norma de protección de datos puede pedir una medida o poner un plazo para avisar. Eso no aparece en las horas. Si encontrás una obligación, anotá el enlace, el artículo, la fecha en que la leíste y qué cambia en tu orden. Si no la encontrás, escribí qué consultaste: «no encontré» no es lo mismo que «no existe». Tu lectura es para el ejercicio y no reemplaza a la de una persona que ejerce el derecho ahí.

## Dar vuelta el plan

Antes de cerrarlo, cambiá un supuesto y mirá si el orden aguanta. Si una prioridad se da vuelta, ya sabés qué dato conviene vigilar. Si ninguna cambia, explicá por qué: puede que la decisión sea firme, o que hayas elegido un supuesto que no pesa.

## Para llevarte

- Un escenario dice causa, hecho, a quién daña y dónde viste que hoy es posible. No siempre hay un atacante.
- Dos rangos que se superponen no dicen cuál cuesta más.
- Lo que se posterga o se acepta lleva el nombre de quien responde y una fecha.
- Un plan bueno dice también qué deja sin resolver y qué dato lo cambiaría.

> **Fuente:** los perfiles actual y objetivo, y el plan que sale de compararlos, resumidos de §3.1 en [The NIST Cybersecurity Framework (CSF) 2.0, CSWP 29](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), del National Institute of Standards and Technology, dominio público en Estados Unidos. Que se pueda probar cada medida sale de «Review and Validation» en [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción propia, preguntas y ejemplos.
