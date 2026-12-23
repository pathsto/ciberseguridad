# Tres preguntas antes de la herramienta

## El pedido casi nunca es el problema

Caso ficticio. Una cooperativa cosecha algas en la costa. Delia lleva la oficina; Rufino, la lancha. Rufino pide: «Cifren el mapa de las playas con más algas». Es un pedido con la herramienta ya elegida, y falta saber qué quiere evitar.

Antes de elegir se contestan tres preguntas:

1. **¿Qué tiene que pasar?** Que nadie de afuera lo lea, que se note si cambió o que se pueda comprobar de quién viene. Cada una es una **propiedad** distinta.
2. **¿Contra quién?** Una mala señal que corta el archivo, alguien que lo cambia a propósito, alguien que ya trabaja con vos. No pueden hacer lo mismo.
3. **¿Quién puede tener una clave?** Una **clave** es un dato secreto que usa la herramienta. Lo que importa es quién la tiene, quién no y si alguno de los que la tienen no debería poder hacerse pasar por otro.

## Las propiedades

| Propiedad | Qué promete | Ejemplo |
| --- | --- | --- |
| **Confidencialidad** (*confidentiality*) | Solo lo lee quien tiene la clave | Las cuentas bancarias de las socias |
| **Integridad** (*integrity*) | Si cambió, se nota | La tabla de mareas que se descarga |
| **Autenticidad del origen** (*source authentication*) | Se puede comprobar de quién viene | El aviso de que una playa está cerrada |

No vienen juntas. Un aviso puede ser público y necesitar un origen comprobable. Un archivo puede estar cifrado y que nadie note que lo cambiaron.

Fijate también en lo que promete la integridad: que el cambio **se note**. No lo impide.

## Codificar no protege

**Codificar** (*encoding*) es escribir los mismos datos de otra forma, con una regla que conoce todo el mundo. **Base64** escribe cualquier archivo solo con letras, números y unos pocos signos, para que pase por lugares que aceptan nada más que texto. `Algas` queda así:

```text
QWxnYXM=
```

Parece un secreto, pero no hay ninguna clave: cualquiera aplica la regla al revés. Sirve para que el dato **llegue**, no para que quede protegido.

## Un caso resuelto

Volvamos al mapa de Rufino.

1. **¿Qué tiene que pasar?** Le preguntás y cuenta: lo manda desde la lancha por un grupo de mensajes donde también hay gente de otras empresas. No quiere que ellos lo lean. Además, si alguien lo cambia, la gente iría a la playa equivocada. Son dos propiedades: confidencialidad e integridad.
2. **¿Contra quién?** Personas que pueden ver el mensaje y reenviar otro cambiado. No es una falla de la señal.
3. **¿Quién puede tener una clave?** Rufino y Delia. Los dos arman y leen mapas, y ninguno desconfía del otro. Pueden tener la misma.

**La decisión:** cifrado autenticado, una herramienta que con una sola clave impide leer y hace notar los cambios. La próxima lectura la compara con las demás.

**Qué queda sin cubrir:** que alguien reenvíe un mapa viejo, que estaba bien hecho. Y si se pierde el teléfono con la clave, quien lo encuentre puede leer los mapas.

Rufino había pedido «cifren», y se terminó cifrando. Pero ahora se sabe por qué, y apareció algo que no había dicho: los cambios.

> **Fuente:** las propiedades, de los §§4.1 y 4.2 de la [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), de Elaine Barker, NIST, dominio público en EE. UU. Cambios: traducción, resumen y ejemplos propios. Que Base64 no da confidencialidad, del §12 del [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), que solo se enlaza. Las tres preguntas y el caso son propios.
