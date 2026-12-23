# El mismo número, dos veces

## Los avisos de los nidos

Caso ficticio. Un grupo cuida nidos de halcón en una sierra. En cada nido hay un puesto: una cámara, una computadora chica y una radio. El puesto avisa cuántos huevos hay y dónde. Cualquiera puede escuchar la radio, y hay gente que roba huevos. Por eso los avisos van cifrados.

**Cifrar** es transformar un texto con una **clave** para que solo se lea con ella. El resultado es el **texto cifrado** (*ciphertext*). El puesto y la oficina tienen la misma clave.

La manera de cifrar de esta lectura es **AES-CTR**: AES es el algoritmo y CTR, el modo de usarlo. Con la clave arma una **secuencia** de bytes que parece al azar y la combina con el texto, lugar por lugar. Un **byte** son ocho ceros o unos, y alcanza para una letra sin acento. Con una sola clave saldría siempre la misma secuencia. Para que cambie se agrega un **nonce**: un número que acompaña a cada aviso. Otro nonce, otra secuencia.

El nonce viaja a la vista, porque la oficina lo necesita para armar la misma secuencia. Que alguien lo vea no es un problema: sin la clave, no puede armarla. El problema aparece si **se repite con la misma clave**.

## Combinar dos veces deshace

La operación que combina se llama **XOR**. Compara dos bits (ceros o unos): si son iguales da 0, y si son distintos da 1.

```text
texto       0011
secuencia   1100
cifrado     1111
```

Si al cifrado le combinás otra vez la secuencia, vuelve el texto: `1111` con `1100` da `0011`. Lo que se combina dos veces desaparece.

## Un caso resuelto

El puesto mandó dos números, cada uno cifrado en cuatro bits. Por una falla usó la misma clave y el mismo nonce, así que la secuencia fue la misma. Una persona escuchó los dos avisos y sabe que el primero decía 3, `0011`, porque se publicó. No tiene la clave ni conoce la secuencia.

| Lo que tiene | Bits |
| --- | --- |
| Cifrado del primero | `1111` |
| Cifrado del segundo | `1001` |
| Texto del primero | `0011` |

1. **Combina los dos cifrados.** `1111` con `1001` da `0110`. Cada cifrado llevaba la secuencia adentro. Al combinarlos, la secuencia entró dos veces y desapareció: queda el primer texto combinado con el segundo.
2. **Saca el texto que conoce.** `0110` con `0011` da `0101`.
3. **Lee el resultado.** `0101` es 5.

**Comprobación:** cifrar un 5 con la secuencia, `0101` con `1100`, da `1001`. Es el segundo cifrado.

Nadie averiguó la clave y AES no se rompió. Alcanzó con usar dos veces el mismo número.

## Hasta dónde llega

- **Si conoce uno de los dos textos,** recupera el otro hasta el largo del que conoce. Para el resto no tiene con qué sacar la secuencia.
- **Si no conoce ninguno,** igual consigue algo. Donde los dos textos tienen la misma letra, los cifrados combinados dan cero. Si los avisos empiezan igual, se nota, y se puede ir probando con palabras probables.
- **Si el nonce es distinto,** cada cifrado lleva otra secuencia. Al combinarlos no se cancela nada.

## Con cifrado autenticado es peor

Un sistema de verdad no usa AES-CTR solo, porque no detecta cambios. Usa **cifrado autenticado**, como **AES-GCM**. Al cifrar agrega un código de 16 bytes, el **tag**. Quien abre lo comprueba con la clave y rechaza un aviso alterado.

AES-GCM cifra por dentro con una variante de CTR. Si se repite el nonce con textos distintos, pasan dos cosas:

- **Los dos avisos quedan expuestos**, con la misma cuenta de recién.
- **El tag deja de ser confiable para esa clave.** Con los dos cifrados, quien escucha puede averiguar un valor interno que sirve para fabricar tags. Desde ahí puede armar avisos falsos que abren bien. Esto alcanza a todo lo que use esa clave, no solo a los dos avisos.

La cuenta de la segunda parte es matemática que acá no hace falta. Alcanza con el resultado, y con otro dato: quien abre no recibe ninguna señal. Los dos avisos abren bien.

> **Fuente:** qué se pierde al repetir un nonce en GCM, del §5.1.1 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), que solo se enlaza. Que repetir en modo contador expone los datos y que en GCM permite falsificar sin que quien abre lo note, del apéndice A de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), de Morris Dworkin (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: paráfrasis, traducción y ejemplo propio. El caso y las cuentas de cuatro bits son propios.
