# Contá los valores, no los caracteres

## Un enlace que parece imposible de adivinar

Caso ficticio. Un taller que repara bandoneones tiene una página donde cada cliente sigue su reparación. Quien olvidó la contraseña pide un enlace, y le llega por correo:

```text
https://cuenta.taller.test/recuperar?t=3870a237ed18fd659bd4fb83552f474b
```

Lo que va después de `t=` es un **token**: un valor que alcanza con presentar para que el sistema te deje pasar. Quien lo tiene, entra. Por eso no se tiene que poder adivinar.

Ese token mide 32 caracteres. Cada uno es un dígito **hexadecimal**: del 0 al 9 o de la `a` a la `f`, 16 símbolos posibles. A primera vista hay 16 × 16 × 16… treinta y dos veces. Es un número de 39 cifras.

## Lo que hizo el programa

Pero el programa del taller no elige entre todos esos valores. Hace una cuenta que empieza con la hora del pedido, en segundos, y con la misma hora siempre da el mismo token.

Alguien quiere entrar a la cuenta de una clienta. Pide la recuperación en nombre de ella, a las 14:35, y no recibe el correo: le llega a la clienta. Pero sabe a qué hora lo pidió. Supongamos que no confía en el reloj del servidor y se da una hora de margen para cada lado. ¿Cuántos tokens tiene que probar?

1. De 13:35 a 15:35 hay 2 horas: 7.200 segundos.
2. Contando el primer segundo y también el último, son **7.201 horas posibles**.
3. Cada hora da un solo token: hay, como mucho, **7.201 tokens para probar**.

El token tiene 32 caracteres, y para esta persona vale lo mismo que un número entre 1 y 7.201. Cómo se ve no cambió nada.

> Un token vale por la cantidad de valores que tendría que probar alguien que sabe cómo se fabrica y conoce lo que se puede averiguar.

Hay que suponer que lo sabe. El programa se puede filtrar, lo puede contar alguien que trabajó ahí o puede ser el mismo que usan otros mil sitios.

## Bits: una forma corta de decir «cuántos»

Para no escribir números de 39 cifras se usan **bits**. Un bit son dos posibilidades, y cada bit más las duplica:

| Bits | Valores posibles |
| --- | --- |
| 1 | 2 |
| 2 | 4 |
| 10 | 1.024 |
| 20 | 1.048.576, algo más de un millón |
| 64 | unos 18 trillones: un 18 y dieciocho cifras más |
| 128 | un número de 39 cifras |

Un dígito hexadecimal elegido al azar son 4 bits, porque 2 × 2 × 2 × 2 = 16. Treinta y dos dígitos elegidos al azar son 32 × 4 = **128 bits**.

Nuestros 7.201 valores están entre 2¹² = 4.096 y 2¹³ = 8.192: algo menos de **13 bits**. El token está escrito con 128 bits y tiene menos de 13.

Dos cuentas que vas a usar toda la clase:

- **Quien busca no siempre llega al final.** Si todos los valores son igual de probables, en promedio lo encuentra a mitad de camino.
- **Un bit más duplica el trabajo.** Pasar de 13 a 14 bits no suma un intento: suma otros 8.192.

> **Fuente:** que la hora del reloj aporta menos de lo que parece, y que quien la conoce de manera aproximada tiene pocos valores para probar, de los §§3.4 y 6.1.1 del [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html). Medir en bits la incertidumbre de quien ataca, del glosario («entropy») de la [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) del NIST. Los dos solo se enlazan. El caso y las cuentas son propios; el token salió del laboratorio de esta clase.
