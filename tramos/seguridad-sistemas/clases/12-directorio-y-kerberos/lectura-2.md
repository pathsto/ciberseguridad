# Dos tickets y varias claves

## Los nombres

En Kerberos, el lugar central es el **KDC** (*Key Distribution Center*, centro de distribución de claves). Todo lo que administra es un **reino** (*realm*), que se escribe en mayúsculas: `MAREAS.EXAMPLE`. Cada persona y cada servicio es un **principal**, un nombre dentro del reino:

```text
celia@MAREAS.EXAMPLE
planillas/faro.example@MAREAS.EXAMPLE      el servicio planillas, en el equipo faro.example
```

Cada principal tiene una clave secreta que también conoce el KDC. La de Celia se calcula a partir de su contraseña. La de un servicio es al azar y se guarda en un archivo de su equipo, el **keytab**.

## Los pedidos, en orden

La idea es que Celia muestre su contraseña una vez, y a nadie más que a su propia computadora.

1. **El ticket inicial.** La computadora de Celia le pide uno al KDC. Le manda la hora cifrada con la clave de Celia: quien no sabe la contraseña no la puede cifrar así. El KDC contesta con un **ticket inicial**, el TGT (*ticket-granting ticket*): un ticket para pedir tickets.
2. **El ticket del servicio.** Cuando Celia quiere usar `planillas`, su computadora le muestra al KDC el ticket inicial y le pide uno para ese servicio. Ya no hace falta la contraseña.
3. **La entrada.** Su computadora le manda a `planillas` el ticket y un **autenticador**: la hora de ese momento, cifrada. El servicio abre el ticket con su propia clave y comprueba el autenticador.

En el paso 3, `planillas` no habla con el KDC y no recibe ninguna contraseña.

## Por qué el servicio puede creerle

Un ticket va cifrado, y Celia lo lleva sin poder leerlo. Adentro dice quién es, hasta cuándo vale y trae una **clave de sesión**, hecha para esa conversación. Celia recibió su copia de esa clave por separado.

| Qué | Con qué clave va cifrado | Quién lo puede abrir |
| --- | --- | --- |
| El ticket inicial | La del propio KDC | El KDC |
| El ticket de `planillas` | La de `planillas` | `planillas` y el KDC |
| El autenticador | La clave de sesión que viene en el ticket | Quien pueda abrir ese ticket y quien tenga la sesión |

Si `planillas` abre el ticket con su clave, lo hizo alguien que la conoce: el KDC. Si además el autenticador abre con la clave de sesión, quien manda el pedido es quien recibió ese ticket, y no alguien que copió el ticket solo al pasar. La hora sirve para notar un pedido viejo o repetido. Por eso los relojes tienen que ir parecidos.

Todas estas claves son secretos compartidos: no hay claves públicas, así que en esta clase no hace falta elegir una curva como P-384.

## Lo que un ticket no dice

Que el ticket sea bueno dice **quién** es. **Qué puede hacer** lo decide el servicio, por ejemplo con una lista propia. El RFC 4120 lo aclara: tener el ticket de un servicio no autoriza, por sí solo, a usarlo.

Y un ticket guardado es un archivo. Quien copie los tickets de Celia con sus claves de sesión puede actuar como ella hasta que venzan. Por eso duran horas y no meses.

## Para completar

Celia usa `planillas` a la mañana y `boyas` a la tarde, con un ticket inicial que dura todo el día. La primera fila está resuelta. Completá las otras:

| Momento | ¿Escribe la contraseña? | ¿Habla con el KDC? ¿Para qué? |
| --- | --- | --- |
| 9:00, prende la computadora | Sí | Sí: para el ticket inicial |
| 9:05, entra a `planillas` por primera vez | … | … |
| 11:00, vuelve a entrar a `planillas` | … | … |
| 15:00, entra a `boyas` por primera vez | … | … |

> **Fuente:** el intercambio, el ticket, el autenticador y su hora, del §1.1 del [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html); que un ticket no autoriza por sí solo, del §1.4; que los relojes tienen que estar aproximadamente sincronizados, del §1.6. Que la hora cifrada es la forma de demostrar que se sabe la contraseña antes de recibir el ticket, del §5.2.7.2. Solo se enlaza; el texto es propio. Qué es un keytab, de la [documentación de MIT Kerberos](https://web.mit.edu/kerberos/krb5-latest/doc/basic/keytab_def.html), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen con palabras propias.
