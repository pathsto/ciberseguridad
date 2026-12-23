# Cifrar no avisa

## La libreta de la comparsa

Caso ficticio. Una comparsa de esquila recorre campos y cobra por animal. La oficina guarda en una carpeta compartida cuánto le paga a cada persona. Como ahí entra mucha gente, guarda cada pago cifrado.

**Cifrar** es transformar un texto con una **clave** para que solo se pueda leer con ella. El resultado es el **texto cifrado** (*ciphertext*). Acá se usa la misma clave para cifrar y para descifrar, y la tiene solo la oficina.

El algoritmo es **AES**. Un algoritmo de cifrado se usa siempre de una manera determinada, que se llama **modo**. Esta lectura usa el modo **CTR** (*Counter*, contador). Pide además un **nonce**: un valor que no es secreto y que no se puede repetir con la misma clave.

Con eso, quien entra a la carpeta y no tiene la clave no puede leer los montos. ¿Tampoco puede cambiarlos?

## Un dígito por dentro

La computadora guarda texto como **bytes**: números de 0 a 255, en este caso uno por carácter. Cada byte son ocho **bits**, ceros o unos. En los bytes de los dígitos, los primeros cuatro bits son siempre `0011` y los últimos cuatro son el número:

| Dígito | Últimos 4 bits | Dígito | Últimos 4 bits |
| --- | --- | --- | --- |
| 0 | `0000` | 5 | `0101` |
| 1 | `0001` | 6 | `0110` |
| 2 | `0010` | 7 | `0111` |
| 3 | `0011` | 8 | `1000` |
| 4 | `0100` | 9 | `1001` |

De izquierda a derecha, esos cuatro lugares valen 8, 4, 2 y 1. **Dar vuelta** un bit es pasarlo de 0 a 1 o de 1 a 0. En el 0, dar vuelta el que vale 8 da `1000`, o sea 8. En el 9 hace lo contrario: `1001` pasa a `0001`, que es 1. No es una suma.

## Lo que hace CTR

Con la clave y el nonce, AES arma una secuencia de bytes que parece al azar. CTR combina cada byte del texto con el byte de la secuencia que está en el mismo lugar. Donde la secuencia tiene un 1, el bit del texto se da vuelta; donde tiene un 0, queda igual. Esa operación se llama **XOR**. Para descifrar se arma la misma secuencia y se dan vuelta los mismos bits.

De ahí sale el problema. Si alguien da vuelta un bit del texto cifrado, al descifrar aparece dado vuelta **ese mismo bit** del texto, y ningún otro.

## Un caso resuelto

El pago es `monto=0100 pesos; octubre`. Alguien que no tiene la clave quiere que diga más.

1. **¿Dónde está el monto?** Contando desde 0, `monto=` ocupa los lugares 0 a 5. El primer dígito está en el lugar 6.
2. **¿Qué dice ahí?** Un 0, que termina en `0000`.
3. **¿Qué bit da vuelta?** El que vale 8, para que quede `1000`.
4. **Predicción:** el monto va a decir 8100.

Esta es una salida real del laboratorio de la clase. Muestra los bytes con dos caracteres cada uno, en hexadecimal:

```text
texto original:    monto=0100 pesos; octubre
texto cifrado:     43 3c 95 9e ed c6 f4 a2 4c f5 1e 89 e4 94 4b 9b dc 94 c8 d7 25 6a d5 57 bf
cifrado alterado:  43 3c 95 9e ed c6 fc a2 4c f5 1e 89 e4 94 4b 9b dc 94 c8 d7 25 6a d5 57 bf
se descifra como:  monto=8100 pesos; octubre
```

Cambió un solo byte, el del lugar 6: `f4` pasó a `fc`. El programa descifró sin ningún error y mostró un pago prolijo y falso.

**Comprobación:** AES no se rompió. Nadie averiguó la clave ni leyó el texto. CTR cumplió lo que promete, que es que no se lea. Detectar cambios no es parte de su promesa.

## Qué tuvo que saber

Para elegir el 8, quien lo cambió supo dos cosas: en qué lugar estaba el dígito y qué decía. No hace falta la clave para ninguna de las dos si el formato es siempre igual y el monto se conoce por otro lado. Sin saber qué decía, igual puede cambiarlo, pero no elegir en qué se convierte.

> **Fuente:** que en el modo contador dar vuelta un bit del texto cifrado da vuelta el mismo bit del texto, del apéndice A de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), de Morris Dworkin (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: paráfrasis, traducción y ejemplo propio. Que cifrar así da secreto y no autenticidad, y que el nonce de CTR no es secreto y no se puede repetir, de [Symmetric encryption](https://cryptography.io/en/stable/hazmat/primitives/symmetric-encryption/), de la biblioteca cryptography; solo se enlaza. El caso es propio. La salida es de `ctr.py`, corrido en macOS con Python 3.12.8 y cryptography 51.0.1.
