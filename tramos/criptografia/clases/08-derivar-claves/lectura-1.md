# Una clave para cada uso

## Dos planillas y una sola clave

Caso ficticio. Un tren turístico a vapor guarda dos planillas cifradas. La de **pasajeros** dice qué necesita cada persona para viajar. La de la **caldera**, qué se le reparó. Las dos se cifran con la misma clave, porque «una sola es más fácil de cuidar».

El taller que arregla la caldera necesita leer su planilla. Para eso le dan la clave, y con ella puede leer también la de pasajeros. Nadie quiso darle ese permiso.

Las planillas usan **cifrado autenticado**, con AES-GCM. Alcanza con saber esto: una planilla abre solo con la clave que la cifró. Con otra, la biblioteca la rechaza, no entrega ningún texto y avisa con `InvalidTag`.

## La regla y sus razones

El NIST, el organismo de Estados Unidos que publica normas de criptografía, lo dice así: en general, una clave se usa para un solo propósito. Da tres razones:

1. **Mezclar debilita.** Usar la misma clave en dos procesos criptográficos distintos puede debilitar a uno o a los dos.
2. **Limitar el uso limita el daño** si la clave se expone.
3. **Algunos usos se estorban.** Una clave que abre archivos viejos se guarda mucho tiempo; otra conviene destruirla apenas vence. Si son la misma, no se puede cumplir con las dos cosas.

Hay una aclaración: si una sola operación da dos servicios, alcanza con una clave. AES-GCM cifra y autentica a la vez, y cuenta como un uso.

En el tren, las dos planillas se cifran con el mismo proceso. La razón que pesa es la segunda. Separar por planilla, y no solo por proceso, es una decisión nuestra: seguimos a **quién tiene que poder leer cada cosa**.

## Dos maneras de tener varias claves

- **Generar cada una al azar.** Sirve, y hay que guardar y cuidar todas.
- **Derivarlas** (*derive*): calcularlas a partir de un solo secreto. Se guarda uno, y las demás salen de una cuenta cuando hacen falta.

Esta clase usa la segunda, con una función hecha para eso: **HKDF**. Recibe un secreto y otros datos que no son secretos, y devuelve una clave.

```text
              + "pasajeros" → HKDF → clave de pasajeros
secreto
              + "caldera"   → HKDF → clave de la caldera
```

La cuenta va en un solo sentido. HKDF está hecha con HMAC, un cálculo con clave: ver el resultado no permite volver a la clave. El NIST les pide dos cosas a estas funciones: que de una clave derivada no se pueda sacar el secreto, y que tampoco se pueda sacar otra clave derivada.

## Un caso resuelto

El tren pasa a derivar. La oficina guarda el secreto, que son 32 bytes al azar. Un **byte** es un número de 0 a 255. Al taller le da solo la clave de la caldera.

| Se filtra… | ¿Abre pasajeros? | ¿Abre caldera? | Por qué |
| --- | --- | --- | --- |
| La clave de la caldera | No | Sí | Es la clave de una planilla sola, y no lleva a la otra |
| La clave de pasajeros | Sí | No | Lo mismo, al revés |
| El programa, sin ninguna clave | No | No | Muestra cómo se calcula, y falta el secreto |
| El secreto | Sí | Sí | Con él se hacen las mismas cuentas que hace la oficina |

**Comprobación:** la última fila es el precio. Derivar no elimina el riesgo de perder todo junto: lo pone en un solo lugar. Por eso el secreto no se entrega. Se entrega la clave derivada, y solo la que hace falta.

> **Fuente:** la regla, las tres razones y la aclaración, del §5.2 de la [SP 800-57 Parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), de Elaine Barker (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs); que no se pueda volver al secreto ni pasar de una clave derivada a otra, y que con el secreto se calculen todas, de su §8.2.4. Cambios: traducción, paráfrasis y ejemplo propio. Que HKDF está hecha con HMAC, del [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html). Cuándo aparece `InvalidTag`, de [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography. Los dos solo se enlazan. El caso es propio.
