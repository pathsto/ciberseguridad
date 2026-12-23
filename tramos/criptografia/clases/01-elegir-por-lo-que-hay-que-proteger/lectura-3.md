# El secreto va en la clave

## «Nadie sabe cómo funciona»

Un algoritmo es la lista de pasos que sigue la herramienta. Suena razonable que esconderlo agregue seguridad. El criterio del oficio es el contrario, y viene de 1883: **un sistema tiene que seguir siendo seguro aunque se conozca todo de él, menos la clave**. Se llama principio de Kerckhoffs.

Hay tres razones para seguirlo:

- **Una clave se cambia; un algoritmo, no tan fácil.** Si se filtra la clave, hacés otra. Si lo secreto era el método, hay que inventar uno nuevo y cambiarlo en todos los programas que lo usan.
- **El método se termina conociendo.** Está en cada computadora que lo usa, y lo sabe quien lo escribió, aunque se vaya.
- **Si nadie lo revisó, no se sabe si resiste.** Que quien lo inventó no pueda romperlo dice poco. Un algoritmo publicado lo puede estudiar mucha gente que busca fallas que a su autor no se le ocurrieron.

Por eso no se inventa uno propio ni se escribe a mano uno conocido: se usa una biblioteca mantenida. La guía de OWASP sobre algoritmos propios tiene una sola frase: *Don't do this*, no lo hagas.

Lo inverso también vale. Que alguien sepa qué algoritmo usás no es una falla. Que la clave esté dentro de un programa que se le da a todo el mundo, sí: ya no es secreta.

## Lo que ninguna de las cinco resuelve

- **Que el dato sea cierto.** Si alguien anota mal un peso y después se calcula el MAC, el MAC da bien. Protege desde que se calcula, no antes.
- **Que sea nuevo.** Un aviso auténtico del mes pasado sigue siendo auténtico. Si importa, hay que meter la fecha o un número adentro de lo que se protege, y mirarlos.
- **Que no se pierda.** Cifrar una copia no evita que se borre. Y si se pierde la clave, se pierde la copia.
- **Que la clave esté bien guardada.** Con la clave, cualquiera pasa por quien no es.

Cuando un pedido cae acá, la respuesta correcta es «ninguna de estas», más la medida que sí corresponde: pesar delante de dos personas, hacer otra copia, guardar mejor la clave.

## Cómo se contesta un pedido

Una buena respuesta entra en cuatro renglones:

1. qué hay que proteger y contra quién;
2. quién va a tener una clave, si hace falta;
3. la herramienta, y por qué no alcanza la que pide menos;
4. qué queda sin cubrir.

Si el pedido no dice alguno de esos datos, no lo adivines: preguntá.

## Para llevarte

1. Primero qué hay que proteger, contra quién y quién puede tener una clave. Después, la herramienta.
2. Codificar no protege, y un hash lo recalcula cualquiera.
3. Quien puede comprobar un MAC también puede fabricarlo. Si eso molesta, hace falta una firma.
4. El secreto va en la clave, no en el método. Y ninguna herramienta vuelve cierto un dato falso.

> **Fuente:** el principio, de [Principios de Kerckhoffs](https://es.wikipedia.org/wiki/Principios_de_Kerckhoffs), y las razones, de la página en inglés, que está en la bibliografía; las dos, de autores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. No usar algoritmos propios, de «Custom Algorithms», en [Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción de la frase. Que un MAC no detecta errores anteriores a su cálculo y que su clave tiene que seguir secreta, del §4.2.2 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), NIST, dominio público en EE. UU. Que un mensaje auténtico se puede repetir y cómo se rechaza, de «Replay Attack Protection», en [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), de OWASP, CC BY-SA 4.0. Cambios: resumen.
