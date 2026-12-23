# Un código que pide una clave

## El problema

**Caso ficticio.** Una panadería tiene dos sucursales, la del centro y la del puerto, y una **cuadra**, el lugar donde se hornea. Cuando falta pan, un programa de la sucursal le manda a la cuadra un aviso como este:

```json
{"sucursal":"puerto","pan":"figaza","bandejas":4}
```

Está escrito en **JSON**, una manera común de poner datos en un texto: nombres y valores entre llaves, separados por comas. Un aviso que un programa le manda a otro apenas pasa algo suele llamarse *webhook*. La cuadra lo recibe en una dirección a la que cualquiera puede mandarle algo.

¿Cómo sabe la cuadra que nadie cambió el 4 por un 40 en el camino? Podría viajar un hash al lado. Pero un hash se calcula sin ninguna clave: quien cambia el 4 calcula el hash nuevo, reemplaza los dos y el control da bien.

## Sumar una clave a la cuenta

Un **MAC** (*message authentication code*, código de autenticación de mensaje) es un código corto que se calcula con dos cosas: el mensaje y una **clave secreta**. Quien manda lo calcula y lo pone al lado. Quien recibe hace la misma cuenta con su copia de la clave y compara.

**HMAC** es una manera normalizada de hacer un MAC con una función hash. Con SHA-256 se llama HMAC-SHA-256 y da 32 bytes, que se escriben como 64 dígitos hexadecimales (del 0 al 9 y de la `a` a la `f`, dos por byte). No hay que programar la cuenta: Python la trae en el módulo `hmac`.

Este MAC no tiene nada que ver con la dirección MAC de una placa de red. Solo comparten las siglas.

## Un caso resuelto

La cuadra recibe cuatro avisos y comprueba cada uno. Vamos de a uno.

1. **Intacto.** Llegan los mismos bytes que se mandaron, con su MAC. La cuadra repite la cuenta y le da igual: **pasa**.
2. **Alterado.** Alguien cambia 4 por 40. No tiene la clave, así que el MAC que ponga no va a ser el de ese mensaje: **no pasa**.
3. **Reescrito.** Un programa intermedio lee el JSON y lo vuelve a escribir con un espacio después de cada coma. Dice lo mismo, pero son otros bytes: **no pasa**.
4. **Repetido.** Llega otra vez el primero, con su mismo MAC. La cuenta vuelve a dar igual: **pasa**.

El tercero sorprende a mucha gente. El MAC se calcula sobre **bytes**, los números de 0 a 255 con los que se guarda un texto, y un espacio es un byte más. La cuenta no sabe qué quiere decir el aviso.

De ahí sale una regla práctica: **se comprueba lo que llegó, tal como llegó, antes de leerlo**. Un programa que primero interpreta el JSON, lo vuelve a escribir y recién entonces comprueba va a rechazar avisos que nadie tocó. La guía de OWASP sobre webhooks lo advierte: cambiar el orden de los campos, los espacios, los saltos de línea o la codificación del texto invalida el código.

> **Fuente:** adaptado de «Signature Verification», en [Webhook Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y caso propio.

## Qué queda afirmado

Cuando el MAC pasa, la cuadra puede decir: **este código lo calculó, para estos bytes exactos, alguien que tiene la clave**. Esa frase tiene tres límites:

- **No esconde nada.** El aviso viaja a la vista. Quien lo intercepte lee «puerto, figaza, 4». Para que no se lea hace falta cifrar.
- **No opina.** Si en el puerto escribieron 4 y querían 14, el MAC pasa igual.
- **No tiene fecha.** El cuarto aviso es tan auténtico como el primero.

Una aclaración para cuando leas sobre webhooks: ahí al resultado de HMAC se lo llama «firma» (*signature*). En este tramo le decimos MAC, porque una firma digital es otra cosa: la calcula quien tiene una clave privada y la comprueba cualquiera con la clave pública. Con un MAC, la clave para comprobar y la clave para calcular son la misma.
