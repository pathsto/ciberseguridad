# Cuando una clave se expone, y cuando la usa un agente

## Las dos preguntas

Una clave está **expuesta** si alguien que no debía pudo haberla copiado. No hace falta saber que la usó. A partir de ahí, dos preguntas ordenan el trabajo:

1. **¿Qué claves se podían sacar con lo que se copió?** No solo la que se ve. Si con ella se abren otras, esas también cuentan.
2. **¿Qué tiene ya esa persona?** Lo que abre con sus copias no depende de lo que hagas en tu carpeta.

La primera dice qué hay que cambiar. La segunda, qué ya no se puede arreglar cambiando claves.

## Qué hacer y qué no se recupera

- **Dejar de cifrar con ella**, enseguida.
- **Cambiar toda clave que se podía sacar**, y volver a cifrar lo que protegían.
- **Usar la vieja solo para abrir lo que falta pasar**, con cuidado: lo que abre pudo haberlo escrito otra persona. Con AES-GCM, la clave que abre también cifra.
- **Borrarla** cuando ya no hace falta.
- **Dar por leído lo que se copió.** Volver a cifrar tu archivo no toca el que está en otra computadora. Si era una contraseña, se cambia. Si era la ubicación de una trufera, no hay otra para poner: hay que avisar y decidir con eso.

Por eso el plan se escribe antes: dónde está cada clave, qué abre, quién la cambia y a quién se avisa. Y por eso importa cuánto abre cada una. Una clave que abre un archivo deja un problema de un archivo.

## Un agente que trabaja con los archivos

Caso ficticio. La cooperativa quiere que un agente sume las cosechas del mes. Un **agente** es un programa que usa un modelo de IA para decidir pasos y usar herramientas. Hay dos maneras de darle acceso:

- **Entregarle la clave.** El agente abre los archivos por su cuenta.
- **Que pida la operación.** Otro programa tiene la clave. El agente le pide «abrí `ladera`» y recibe el texto o un rechazo. En la nube, un servicio que guarda claves y hace operaciones con ellas se llama **KMS** (*key management service*). Acá lo llamamos **ventanilla**.

| | Con la clave | Con la ventanilla |
| --- | --- | --- |
| ¿Dónde queda la clave? | En el agente, y donde se guarde lo que él lee y escribe | Solo en la ventanilla |
| ¿Quién decide qué se abre? | El agente | La ventanilla, si tiene reglas |
| ¿Queda anotado? | Solo si el agente lo anota | Lo puede anotar la ventanilla |
| ¿Cómo se le quita el acceso? | Cambiando todas las claves que pudo sacar, no solo la que se le dio | Dejando de atenderlo |

La diferencia pesa más con un agente porque lee textos que escribió otra gente, y alguno puede traer una instrucción escondida. Si la sigue, va a usar todo lo que tenga a mano.

La ventanilla no hace magia. **Lo que entrega ya salió:** el agente leyó ese texto y puede repetirlo. Y una ventanilla que abre lo que le pidan, sin reglas, protege la clave y no los archivos. Tiene que ser, además, un programa aparte, con la clave en un lugar que el agente no pueda leer.

## Para decidir sin ayuda

Caso ficticio. Un hotel guarda cifrado un archivo por huésped, con su nombre, su habitación y lo que consumió. Un agente tiene que mandar cada noche el total de consumos a la oficina. Hoy la ventanilla le abre los archivos completos de esa noche y anota cada pedido.

Antes del chequeo, escribí qué dos cosas del diseño están bien, qué ve el agente que no necesita y qué operación pedirías en lugar de «abrir». La lectura no lo resuelve.

## Para llevarte

- Cifrar traslada el problema a la clave: dónde vive, quién la usa y cómo se cambia se decide antes.
- Cambiar la maestra rehace las fichas. Las claves de datos siguen siendo las mismas.
- Si algo se expuso, cambiá todas las claves que se podían sacar con eso. Lo que ya se copió no vuelve.
- Es mejor que un agente pida la operación, con límites y registro, que darle la clave. Igual hay que cuidar qué se le entrega.

> **Fuente:** qué es una clave expuesta, que se deja de cifrar con ella, que usarla para abrir lo anterior puede admitirse con límites, y qué lleva un plan de recuperación, del §5.5 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs) Que el código de una aplicación no maneje las claves y las operaciones se hagan donde están guardadas, de la parte «Storage» de [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y paráfrasis. Aplicarlo a un agente, la comparación de la tabla y los casos son propios.
