# Abre, ¿y quién la mandó?

## Un archivo que abre bien

Sigue el caso ficticio. En la carpeta compartida aparece la copia de `visitas.txt`. El taller la abre con su clave privada, sin ningún error, y lee: «Martes, San Roque: dejar la puerta abierta para el flete».

¿Lo escribió Odilia? No se sabe. La copia se hace con la clave pública, y **la clave pública la puede tener cualquiera**. Alguien que la vio y puede escribir en esa carpeta fabrica un archivo falso, y el falso abre tan bien como el verdadero.

Con una sola clave compartida, que un mensaje abra dice que lo cifró alguien que tiene la clave. Acá la clave para cifrar no es secreta, así que ese dato no distingue a nadie.

## Qué dice una copia que abre

| Afirmación | ¿Lo dice? |
| --- | --- |
| La cifraron para esta clave del taller | Sí |
| No cambió desde que la cifraron | Sí |
| La cifró la notebook de Odilia | No |
| Es la última que se hizo | No |

La especificación lo dice en su §9.1. HPKE tiene cuatro modos. En tres, quien manda usa además un secreto: una clave privada suya o una clave que comparte con quien recibe. El que queda es el modo **Base**, y no prueba quién mandó. Es el que usa la biblioteca de esta clase: su función para cifrar no pide ninguna clave de quien manda, y su manual avisa que el remitente es anónimo.

## El campo info

HPKE acepta un dato más, el campo **info**: un texto que dice para qué es la copia. Se pasa al cifrar y hay que pasar **los mismos bytes** al abrir. Si no coinciden, no abre. El programa del taller usa el uso y el nombre del archivo:

```text
taller/respaldo/v1/visitas.txt
```

Con eso, si alguien pone la copia de `medidas.txt` en el lugar de `visitas.txt`, el taller la rechaza: busca las visitas, pasa el info de las visitas, y esa copia se hizo con otro.

Tres cosas para no confundirse:

- **No viaja adentro de la copia.** Quien abre lo arma por su cuenta, con lo que está buscando.
- **No es un secreto ni una firma.** Quien fabrica un archivo falso escribe el info correcto.
- **Protege lo que dice y nada más.** Si no lleva fecha, no distingue la copia de hoy de la del mes pasado.

## La copia vieja

Alguien guarda la copia de hoy y dentro de un mes la pone en el lugar de la nueva. Es auténtica, tiene el nombre correcto y **abre**. HPKE no lo nota, y su §9.7.3 lo avisa.

Para notarlo, el taller tiene que saber qué espera: por ejemplo, un número de copia dentro del info, comparado con el que sigue según su propio registro.

## Qué falta para saber quién fue

Hace falta algo que solo pueda hacer quien manda. Lo más común es una **firma digital**: la notebook tiene otro par de claves, firma cada copia con su clave privada y el taller la comprueba con la pública, que guardó en una lista propia. Una firma dice con qué clave se hizo. Si roban la notebook, también se llevan esa clave de firmar, y hay que sacarla de la lista.

La duda existe también del otro lado. Si alguien cambia la clave pública que hay en la notebook por una suya, las copias salen cifradas para esa persona. Por eso, al instalarla, se compara su huella completa con la que da el taller por otro canal, por ejemplo en persona.

## Para completar

Copiá la tabla. La primera fila está resuelta. Completá las otras antes del chequeo:

| Qué hizo alguien que no tiene la clave privada | ¿Abre en el taller? ¿Por qué? |
| --- | --- |
| Cambió un byte de la copia de `visitas.txt` | No: es cifrado autenticado y el control no coincide |
| Puso la copia de `presupuesto.txt` en el lugar de `visitas.txt` | … |
| Cifró un `visitas.txt` propio, con el info correcto | … |
| Repuso la copia de `visitas.txt` del mes pasado | … |

> **Fuente:** los modos que prueban quién mandó, del §9.1 del [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html); el uso del campo info, del §8.1; las repeticiones, del §9.7.3, y que en el modo Base no se autentica a la otra parte, del §9.8. Que el remitente es anónimo y para qué sirve info, de [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/), de la biblioteca cryptography. Los dos solo se enlazan. El caso y las tablas son propios.
