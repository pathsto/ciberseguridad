# Dónde va cada dato

## Todas las piezas, y una falla

Sigue el caso ficticio. El taller abrió dos locales, `centro` y `puerto`. Cada noche les manda los precios a los dos. No tienen que leerlos los competidores, y nadie de afuera tiene que poder cambiarlos. El taller y los locales comparten una clave, y usan AES-GCM. Este es un mensaje:

```text
local     centro
semana    2027-14
nonce     8f1c…
cifrado   51d0…
```

Un día, alguien que puede escribir en la carpeta compartida cambia `centro` por `puerto`. El local del puerto recibe el mensaje, lo abre sin ningún error y cobra los precios del centro.

La pieza es buena y está bien usada: AES-GCM cuidó lo que le dieron. El nombre del local **viajó al lado**, y nadie lo comprobó.

## Mirar campo por campo

En un intercambio que ya funciona, la falla casi nunca está en el algoritmo. Está entre los campos. Hacé una tabla con un renglón por cada dato que viaja:

| Campo | ¿Quién puede cambiarlo? | ¿Contra qué se comprueba? | ¿Quién lo puede leer? |
| --- | --- | --- | --- |
| `local` | Cualquiera que escriba en la carpeta | **Contra nada** | Cualquiera que la lea |
| `cifrado` | Cualquiera, pero se nota | La clave compartida | El taller y los locales |

Un dato que **cambia una decisión** y no se comprueba contra nada es una falla. Un dato **secreto** que se lee sin clave, también.

La tercera columna tiene una trampa. «Se comprueba» no alcanza: hay que decir **contra qué**. Un hash que viaja al lado se compara contra algo que escribió la misma persona que pudo cambiar el archivo.

## Corregir sin sumar

Alguien propone agregar un MAC con otra clave. Funcionaría. Pero AES-GCM ya trae lugar para esto: los **datos asociados** (*associated data*), que no se cifran y entran en la comprobación. Si el taller pone ahí el nombre del local, y cada local pasa **su propio nombre** al abrir, el mensaje cambiado se rechaza. No hay una clave nueva ni una pieza nueva: se movió un dato.

Antes de agregar algo, probá en este orden:

1. **Usar lo que ya está y nadie mira.** Una lista escrita que el programa no consulta, un error que se ignora.
2. **Mover un dato** adentro de lo que ya se comprueba, o adentro de lo que ya se cifra.
3. **Sacar** lo que no comprueba nada.
4. **Recién ahí, sumar una pieza,** si queda una necesidad que ninguna de las que hay puede cubrir.

## Cuándo sí hace falta una pieza

Los locales comparten la clave. Entonces la encargada del puerto puede fabricar un mensaje con precios para el centro, y va a abrir. ¿Se arregla moviendo un dato? No. Lo que hay es una clave que hacen tres, y ningún campo distingue cuál de los tres la usó. Si eso importa, hay que cambiar algo de verdad: una clave distinta para cada local, o una firma del taller.

La pregunta que separa los dos casos: **¿alguna de las piezas que tengo podría detectarlo, si le diera el dato?**

## Para completar

La primera fila está resuelta. Completá las otras antes del chequeo:

| Lo que pasa con los mensajes del taller | ¿Mover, usar o sumar? |
| --- | --- |
| El mensaje de `centro` abre en `puerto` | Mover: el local pasa a los datos asociados |
| Alguien repone el mensaje de la semana 13 en la 14. La semana viaja al lado | … |
| El título «Liquidación por cierre» viaja al lado, y se lee desde la calle | … |
| Hay que mostrarle a un juez que un precio lo escribió el taller y no un local | … |

> **Fuente:** qué son los datos asociados y que se autentican sin cifrarse, del §2.1 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), que solo se enlaza. Que quien puede comprobar un MAC también puede fabricarlo, de la pregunta 6 de [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), adaptado: paráfrasis en español. La tabla de campos, el orden para corregir y el caso son propios.
