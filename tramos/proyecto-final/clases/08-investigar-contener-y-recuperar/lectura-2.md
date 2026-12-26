# Varias explicaciones y lo que contradice a cada una

## Buscar lo que no encaja

La primera explicación que aparece tiene ventaja: todo lo que encontrás después parece darle la razón. Si pensás «entraron con la clave de Marta», cada renglón con esa cuenta suma. Pero ese renglón estaría igual si hubiera sido la propia Marta.

Lo que sirve es preguntarse, para cada explicación, **qué tendría que haber si fuera cierta** y **qué renglón no podría estar**. Con tres explicaciones escritas antes de buscar, es más difícil enamorarse de una.

Cada una termina de alguna de estas formas:

- **Se sostiene:** está lo que esperabas y nada la contradice. No quiere decir que esté demostrada.
- **Contradicha:** hay algo que no puede ser cierto junto con ella.
- **No se puede decidir:** lo que la separaría de otra no está en la evidencia.

La tercera no es un fracaso. Las guías de investigación la aceptan como resultado, y dice qué falta: preguntarle a alguien, pedirle un registro a otra empresa, esperar.

## Probada, contradicha, sin sustento

Con las frases de otros pasa algo parecido, y conviene separar dos cosas que suenan igual:

- «En los registros no aparece que haya bajado la lista»: la frase «bajó la lista» queda **sin sustento**.
- «Los registros muestran que a esa hora la lista todavía no existía»: queda **contradicha**.

En la primera falta evidencia. En la segunda, hay evidencia en contra. Si a la primera la llamás falsa, estás afirmando algo que tampoco viste.

## Un caso resuelto

Caso ficticio. En una radio comunitaria se borró el programa del viernes. Hay un registro del disco, uno de ingresos a la sala y uno del programa que ordena los archivos. El de la sala no anotó entre las 20 y las 23.

| Explicación | Esperaba ver | En contra | Estado |
| --- | --- | --- | --- |
| Lo borró a mano alguien desde la sala | Un borrado hecho con una cuenta de persona | El borrado de las 21:10 lo hizo la cuenta `orden` (`disco.txt:52`) | contradicha |
| Lo borró el programa que ordena, porque el nombre parecía de prueba | Un borrado de `orden` y un aviso de «prueba» en su registro | Nada. El aviso está (`orden.txt:17`) | se sostiene |
| Alguien cambió el nombre a propósito para que el programa lo borrara | Un cambio de nombre antes de las 21:10 | Nada. El cambio está (`disco.txt:49`), y el registro no dice para qué | no se puede decidir |

Después, un asistente resume: «El programa de orden borró el archivo. Fue un descuido: nadie quiso perderlo». La primera frase está **probada**. La segunda está **sin sustento**: ningún registro muestra la intención. Suena igual de segura que la otra, y viene pegada.

Mirá también lo que no se escribió: «alguien entró en la sala a las 21». Ese registro no estaba anotando. Que no haya nadie en la lista no dice que la sala estuviera vacía.

> **Fuente:** para considerar cada explicación posible y aceptar que a veces no se puede concluir, leé las secciones 3.3 y 3.4 de [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), del NIST. Solo enlace: el resumen y el ejemplo son propios.
