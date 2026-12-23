# Qué demuestra una passkey

## Una firma en lugar de un código

Omar trabaja en el mismo centro y entra al panel con una **passkey**. Al activarla, su teléfono creó dos claves que forman pareja:

- La **clave privada** hace firmas. Queda en el teléfono o en el gestor que guarda sus passkeys.
- La **clave pública** comprueba firmas. Es lo único que guarda el panel.

De la pública no se puede sacar la privada con ningún método práctico conocido. Quien copie la lista de claves públicas del panel no puede firmar con ella. Es una diferencia grande con los códigos.

Cuando Omar quiere entrar, el panel manda un **desafío** (*challenge*): un texto largo al azar, nuevo cada vez. El navegador se lo pasa al teléfono, Omar lo desbloquea y el teléfono firma. Su huella digital o su PIN no viajan: el panel recibe solo un aviso de que se comprobaron.

## Qué se firma

Se firman dos partes juntas. Si cambia algo en cualquiera, la firma deja de pasar.

| Parte | Quién la escribe | Qué dice |
| --- | --- | --- |
| Datos del cliente | El navegador | El tipo de respuesta, el desafío y el **origen**: la dirección de la página que pidió la firma |
| Datos del autenticador | El teléfono o la llave | La huella del **RP ID** y las **banderas** |

- **Origen** es la dirección hasta antes de la primera barra: `https://panel.anillado.example`. Otro nombre u otro puerto es otro origen.
- **RP ID** es el nombre del sitio para el que se creó la passkey. RP viene de *relying party*, el sitio que confía en ella. Llega como una huella: el hash SHA-256 de ese nombre.
- **Banderas** son avisos de sí o no guardados en un solo número. **Presencia** (*user presence*) vale 1: alguien tocó o aprobó. **Verificación** (*user verification*) vale 4: el dispositivo comprobó a la persona, por ejemplo con el PIN. Las dos juntas suman 5. Hay otras: 8 y 16 dicen que la passkey se puede copiar a otros dispositivos y que ya tiene una copia. Por eso una respuesta correcta puede traer 29.

## Un caso resuelto

El panel mandó el desafío `Tym8pr…`. Espera el origen `https://panel.anillado.example` y el RP ID `panel.anillado.example`. Llega esto, y la firma pasa con la clave guardada de Omar:

```text
tipo webauthn.get · desafío Tym8pr… · banderas 5
origen https://mapas.panel.anillado.example · RP ID panel.anillado.example
```

1. **¿Es una respuesta de ingreso?** Sí: `webauthn.get`. La de registro dice `webauthn.create`.
2. **¿Es el desafío de este ingreso?** Sí.
3. **¿El origen está en la lista?** No: es la página de los mapas. **Se rechaza.**

La firma está bien hecha. Dice, con toda honestidad, que se firmó en otra página. Si el panel mirara solo la firma, aceptaría. Lo que protege es que la firma pase **y** que lo firmado sea lo que el panel esperaba.

Un navegador permite este caso: una página puede pedir firmas para su propio nombre o para el que está por encima. Por eso conviene elegir el RP ID más angosto que sirva y comparar el origen completo.

## Para completar

Las cuatro respuestas tienen el tipo, el origen y el algoritmo correctos, y la firma pasa. El panel exige presencia y verificación. La primera fila está resuelta. Completá las otras:

| Desafío | RP ID | Banderas | ¿Se acepta? ¿Por qué? |
| --- | --- | --- | --- |
| El de este ingreso | `panel.anillado.example` | 1 | No: hubo presencia y falta la verificación |
| El que se usó ayer | `panel.anillado.example` | 5 | … |
| El de este ingreso | `panel.anillado.example` | 29 | … |
| El de este ingreso | `anillado.example` | 5 | … |

> **Fuente:** la lista de lo que comprueba el servidor, el RP ID más angosto y la diferencia entre presencia y verificación, de la [Passkey Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), adaptada: traducción, recorte y caso propio. Qué manda el sitio y qué devuelve el navegador, de [Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es), en paráfrasis. Qué se firma y cuánto vale cada bandera, de los §§6.1 y 7.2 de [Web Authentication, nivel 3](https://www.w3.org/TR/webauthn-3/), del W3C, que solo se enlaza.
