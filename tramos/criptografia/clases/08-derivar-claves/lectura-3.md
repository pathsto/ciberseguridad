# Un secreto fuerte no es una contraseña

## Treinta y dos bytes que parecen fuertes

Caso ficticio. En el tren proponen no guardar más el secreto: que sea un PIN de cuatro cifras que todos recuerden. Lo pasan por HKDF y sale una clave de 32 bytes. Se ve igual que cualquier otra.

Quien quiere abrir la planilla no prueba claves de 32 bytes al azar. Prueba **PIN**. Hay 10.000, de `0000` a `9999`. Por cada uno hace la misma cuenta que el tren, porque el salt y el info están a la vista, y mira si abre.

La clave tiene 32 bytes, y solo puede ser una de 10.000. HKDF no agregó ninguna. El RFC lo dice con la palabra **entropía** (*entropy*), que acá mide cuánto cuesta adivinar un valor: HKDF puede concentrar la que hay, pero no aumentarla.

## La pregunta que decide

No es cuántos caracteres tiene el secreto ni qué tan raro se ve. Es esta:

> **¿Entre cuántos valores se eligió, y quién eligió?**

- **Eligió una máquina, al azar.** Se puede contar. Con *n* valores igual de probables, hay que probar hasta *n*. Doce letras sorteadas entre 26 son 26 × 26 × … × 26, doce veces.
- **Eligió una persona.** No se puede contar por el largo. La gente elige frases, nombres y fechas, y quien busca empieza por ahí.

Los números grandes se escriben en **bits**: un secreto de *b* bits sale de 2ᵇ valores igual de probables. Cada bit de más duplica la cantidad. Treinta y dos bytes al azar son 256 bits.

En esta clase, el corte es **128 bits**. Es una fuerza que el NIST acepta también para después de 2030.

## Qué hace una función lenta

Con una contraseña no se puede sumar valores posibles, pero se puede encarecer cada intento. Para eso están las **funciones lentas**, como **Argon2id**: cada cálculo ocupa memoria y tiempo a propósito. HKDF es rápida, porque con un secreto fuerte nadie llega a probar todos los valores.

| Secreto | Qué usar | Por qué |
| --- | --- | --- |
| Al azar, de 128 bits o más | HKDF | No se puede recorrer. Demorar cada cálculo no suma nada útil |
| Elegido por una persona | Función lenta, con salt | Los valores probables son pocos: cada intento tiene que costar |
| Al azar, pero de pocos valores | Cambiarlo por uno más grande | Una función lenta demora la búsqueda y no la impide |

Una función lenta no convierte una contraseña mala en buena. Compra tiempo. Con 10.000 PIN, muy poco.

Si de una contraseña tienen que salir varias claves, se pueden encadenar: primero la función lenta, una vez, y después HKDF con un info por uso. HKDF hace la separación y no agrega fuerza.

## Lo que se cae junto

Una clave derivada de una contraseña sirve para **comprobar candidatas**. Quien la tiene prueba una contraseña, hace la cuenta y compara. Un archivo cifrado sirve para lo mismo: abre o no abre.

## Para decidir sin ayuda

Caso ficticio. Un laboratorio fotográfico usa como secreto la fecha y hora en que se encendió por primera vez su impresora, con milisegundos. La pasa por HKDF con un salt de 32 bytes al azar. Quien se llevó una copia de los archivos sabe qué día fue.

Antes del chequeo, escribí cuántos valores hay que probar, qué cambia el salt y qué cambiarías vos. La lectura no lo resuelve.

## Para llevarte

- Una clave para cada uso. Se entrega la derivada, nunca el secreto.
- El info separa. Con el mismo secreto, el mismo salt y el mismo info, la clave es la misma y nadie avisa.
- Una clave derivada vale, como mucho, lo que vale el secreto. Los 32 bytes no dicen nada.
- Secreto al azar y grande, HKDF. Contraseña, función lenta.

> **Fuente:** que HKDF concentra la entropía y no la aumenta, y que no trae nada para demorar a quien prueba contraseñas, del §4 del [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html). Que una clave derivada no es más fuerte que el secreto, y que de una contraseña se deriva con una función que cuesta más, del §8.2.4 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs); los 128 bits, de su tabla 4. Usar 128 como corte es una decisión de esta clase. Argon2id, de la [guía de contraseñas de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, paráfrasis y ejemplos propios. El RFC solo se enlaza.
