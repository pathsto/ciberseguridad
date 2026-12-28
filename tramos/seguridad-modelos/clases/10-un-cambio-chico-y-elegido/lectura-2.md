# Muchos cambios chicos, todos para el mismo lado

## Un modelo de cuatro puntos

El modelo de la quesería (caso ficticio) hace una cuenta sencilla: multiplica cada punto por su peso y suma todo. Al resultado lo llamamos **puntaje**. Si es más de cero, contesta `lisa`; si no, `rajada`.

Para verlo a mano, imaginá una foto de cuatro puntos:

| | Punto 1 | Punto 2 | Punto 3 | Punto 4 | Puntaje |
| --- | --- | --- | --- | --- | --- |
| Foto | 40 | 50 | 20 | 10 | |
| Peso | +2 | −1 | +1 | −2 | |
| Peso × punto | +80 | −50 | +20 | −20 | **30**, `lisa` |

**Un cambio al azar de 10.** La moneda dio +10, +10, −10 y +10. Cada punto aporta su peso por lo que se movió: +20, −10, −10 y −20. Suman −20. El puntaje baja de 30 a 10: sigue siendo `lisa`. Uno de los aportes canceló a otro.

**Un cambio elegido de 10.** Quien quiere `rajada` necesita que **todos** los aportes resten. Mira el signo de cada peso: si es positivo, baja el punto; si es negativo, lo sube. Queda −10, +10, −10 y +10, y los aportes son −20, −10, −10 y −20. Suman −60. El puntaje pasa de 30 a −30: `rajada`.

Ningún punto se movió más en un caso que en el otro. En el segundo, nada se cancela.

## Por qué importa la cantidad de puntos

El aporte de todos juntos, cuando el cambio es elegido, es el tamaño multiplicado por la suma de los pesos **sin signo**. Acá, 10 × (2 + 1 + 1 + 2) = 60.

Esa suma crece con cada punto que se agrega. Una foto de 16 por 16 tiene 256 puntos. Con pesos parecidos a estos, de 1,5 en promedio sin signo, un cambio elegido de 10 mueve el puntaje hasta 10 × 1,5 × 256 = 3840. Y ningún punto se movió más de 10. Al azar, en cambio, casi la mitad de los aportes suma y casi la mitad resta: lo que queda suele ser mucho más chico.

Por eso no alcanza con decir «el cambio es chico». Es chico **en cada punto**. En la suma puede ser enorme.

Dos aclaraciones:

- **Hay un borde.** Un punto que ya está en 0 no puede bajar. El cambio real suele quedar por debajo de esa cuenta.
- **Este modelo es una suma.** Las redes neuronales hacen algo más complicado, pero les pasa algo parecido: quienes explicaron esto en 2014 propusieron que se comportan de manera bastante parecida a una suma. Acá medimos solo un modelo que suma.

## Uno para completar

La misma foto, con puntaje 30, y un cambio elegido para que diga `rajada`. Completá en papel:

| Tamaño | Lo que restan los cuatro puntos | Puntaje nuevo | Contesta |
| --- | --- | --- | --- |
| 10 | 10 × 6 = 60 | −30 | `rajada` |
| 4 | ¿…? | ¿…? | ¿…? |
| 5 | ¿…? | ¿…? | ¿…? |

Y una razón: con tamaño 4 el cambio también era elegido. ¿Por qué el resultado es otro?

Guardá tus cuentas: las vas a comparar en el chequeo.

> **Fuente:** que el mayor cambio del puntaje sale del signo de cada peso, y que crece con la cantidad de puntos aunque ninguno se mueva más, está en §3 de [Explaining and Harnessing Adversarial Examples](https://arxiv.org/abs/1412.6572), de Ian J. Goodfellow, Jonathon Shlens y Christian Szegedy; que en las redes neuronales pasa algo parecido es la hipótesis de §4. Solo enlace; contado con palabras propias. Los números son inventados.
