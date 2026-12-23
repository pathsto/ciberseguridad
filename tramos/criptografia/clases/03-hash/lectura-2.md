# Dos tareas que parecen la misma (8 min)

Si las huellas tienen un largo fijo y los archivos posibles no se terminan nunca, tiene que haber archivos distintos con la misma huella. A dos así se los llama **colisión** (*collision*). Una huella no sirve porque las colisiones no existan, sino porque nadie puede encontrarlas en un tiempo razonable.

Para ver cuánto cuesta encontrarlas vamos a recortar la huella: de los 64 dígitos nos quedamos con los primeros 6. Es una **demostración insegura**, hecha para que se pueda contar en tu máquina. No se usa para proteger nada.

Cada dígito hexadecimal tiene 16 valores posibles, o sea 4 bits. Seis dígitos son 24 bits:

```text
16 x 16 x 16 x 16 x 16 x 16 = 2^24 = 16.777.216 huellas posibles
```

## Tarea 1: igualar uno dado

Ya existe una plantilla y querés **otra** que dé la misma huella recortada. Probás textos de a uno. Cada intento tiene 1 posibilidad en 16.777.216 de acertar, así que en promedio hacen falta unos **16,8 millones** de intentos. A veces salen muchos menos y a veces muchos más: es como esperar un número en un dado de 16.777.216 caras.

Encontrar un segundo archivo que coincida con uno dado se llama hallar una **segunda preimagen** (*second preimage*).

## Tarea 2: una pareja cualquiera

Ahora no hay ninguna plantilla de partida. Te sirven **dos textos cualesquiera** que coincidan entre sí. Parece igual de difícil, y no lo es.

Pensalo con cumpleaños. En un curso de 30 personas, la probabilidad de que alguna haya nacido el 16 de septiembre es de un 7,9 %. La de que haya dos que cumplan el mismo día, cualquiera sea, es de alrededor del 70 %. En el primer caso comparás a cada persona con una fecha. En el segundo, a cada persona con todas las demás.

Con las huellas pasa lo mismo. El intento número 5.000 se compara con los 4.999 anteriores. Sumando todos, a esa altura ya comparaste unos 12,5 millones de parejas, con solo 5.000 cálculos.

La cuenta que resume esto es: en promedio, **1,25 por la raíz cuadrada de la cantidad de huellas posibles**. Acá, la raíz de 16.777.216 es 4.096, y 1,25 x 4.096 da unos **5.100** intentos. La otra tarea pide más de 3.000 veces eso.

> **Fuente:** cuenta adaptada de [Ataque de cumpleaños](https://es.wikipedia.org/wiki/Ataque_de_cumplea%C3%B1os), Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El ejemplo del curso de 30 personas y el valor 1,25 salen de la edición en inglés del mismo artículo. Cambios: traducción, recorte, comparación con las parejas y aplicación a 24 bits.

## Completá vos el caso de 4 dígitos

Alguien recorta la huella a 4 dígitos hexadecimales, 16 bits. Las huellas posibles son 65.536, y la raíz cuadrada de ese número es 256.

- Igualar una huella dada pide, en promedio, unos ______ intentos.
- Encontrar una pareja cualquiera pide unos ______ intentos.
- Si se agrega un dígito, la primera tarea se multiplica por 16 y la segunda por ______, porque ______.

Escribilo antes de seguir. Lo vas a usar en el chequeo.

## Qué cambia con la huella entera

Con los 256 bits, la tarea fácil pide del orden de 2^128 intentos. A mil millones por segundo son unos 10^22 años. Nadie llega probando.

Lo que sí puede pasar es que alguien encuentre un camino más corto que probar, y con **MD5**, un algoritmo de 1992, pasó. Un documento técnico de 2011, el RFC 6151, junta los resultados: ya se encontraban colisiones en segundos con una computadora común, y dice que MD5 no se acepta donde hace falta resistencia a colisiones, como en las firmas digitales. En cambio, para dar con un archivo a partir de una huella, el mejor ataque que cita seguía pidiendo alrededor de 2^123 intentos.

La diferencia importa cuando **la misma persona prepara los dos archivos**. Puede fabricar una pareja, mostrarte el archivo bueno para que lo apruebes y entregar después el otro, con la misma huella. Tu lista, bien guardada, diría `OK`.

Que la otra tarea siguiera siendo cara en 2011 no es un permiso para elegir MD5 hoy. Para una lista nueva, usá SHA-256 entero.

> **Solo consulta:** [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html), §§2, 2.1 y 2.2, S. Turner y L. Chen, en inglés. Paráfrasis; el ejemplo de los dos archivos es propio.
