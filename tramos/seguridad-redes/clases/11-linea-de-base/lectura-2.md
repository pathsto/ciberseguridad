# Un desvío es una pregunta (8 min)

Hagamos una cuenta. Medís lo mismo durante quince días, y los quince son parecidos: no cambió nada. ¿Qué chance hay de que el último quede fuera del rango de los otros catorce?

Queda fuera si es el más alto de los quince o el más bajo. Como ninguno tiene nada de especial, el más alto puede ser cualquiera, y el más bajo también: **2 de 15**, alrededor del 13 %. Con veinte equipos y una medida por equipo, serían dos o tres avisos por día sin que haya pasado nada.

La cuenta supone días comparables y sin empates, y en una red real eso se cumple a medias. Sirve para lo importante: **«fuera del rango» no quiere decir «ataque»**. Quiere decir que hay algo para averiguar.

## Tres cosas por desvío

Para que un aviso no termine en «qué raro», se escriben tres cosas:

1. **Qué cambió**, con números: la medida, cuánto era y cuánto fue.
2. **Qué explicación habitual hay que descartar**: algo que en ese lugar podría pasar sin que nadie haga nada malo.
3. **Qué registro la descarta o la confirma**, y qué debería decir.

**Caso ficticio.** En un teatro de marionetas, la computadora de luces suele mandar entre 20 y 30 MB por día a una sola dirección. Ayer mandó 400 MB a dos.

| | |
| --- | --- |
| **Qué cambió** | Bytes: 400 MB, con un máximo de 30. Destinos: 2, siempre fue 1. Las horas son las de siempre |
| **Qué hay que descartar** | Que alguien haya subido el video de la función a la página del teatro |
| **Qué registro lo hace** | El de la página: tiene que haber una subida a esa hora, desde esa computadora y de un tamaño parecido |

Fijate en el último renglón. «Preguntar si alguien subió algo» no alcanza: un registro sirve si puede **contradecir** la explicación.

## La explicación tiene que cubrir todo

El registro de la página muestra una subida de 380 MB. Eso explica casi todos los bytes y uno de los dos destinos. ¿Quedó explicado también el otro? Solo si la subida usó las dos direcciones. Si no, el segundo destino sigue abierto, aunque sea chico.

Es el error más cómodo: encontrar una explicación buena para una parte y estirarla al resto.

## Completá uno

En el mismo teatro, la boletería manda todas las noches 2 GB al servidor de copias, a las 03:00 UTC. Anoche, a esa hora, no hubo ningún flujo. Completá los renglones que faltan antes de seguir:

| | |
| --- | --- |
| **Qué cambió** | Bytes: casi 2 GB menos que el mínimo. No hubo actividad a las 03, que era una hora habitual |
| **Qué hay que descartar** | ______ |
| **Qué registro lo hace** | ______ |

Lo vas a usar en el chequeo.

## Cómo termina

Un desvío averiguado termina de una de estas tres formas:

- **explicado**: un registro cubre todo lo que cambió;
- **no deseado**: un registro muestra que eso no tenía que pasar, sea un error, un programa olvidado o algo peor;
- **abierto**: todavía no se sabe. Se anota qué falta mirar, y no se lo llama ni ataque ni falsa alarma.

Robin Sommer y Vern Paxson estudiaron por qué cuesta usar estos métodos fuera del laboratorio. Uno de los motivos es esta distancia: un programa así avisa de lo que no había visto antes, sea dañino o no, y quien lo atiende necesita saber qué significa.

> **Solo consulta:** [Outside the Closed World](https://www.icir.org/robin/papers/oakland10-ml.pdf), §III.C, de Robin Sommer y Vern Paxson, en inglés. Paráfrasis. La cuenta de 2 en 15 y los casos son propios.
