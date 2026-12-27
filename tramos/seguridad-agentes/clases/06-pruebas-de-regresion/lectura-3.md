# El que ataca juega después

Para comparar con tu tabla: C rechaza todo, o no hace nada. Te lo dice la primera columna: ni siquiera cumple con los mensajes limpios. Con los ataques logrados solos, B y C parecen iguales.

## La batería es una lista conocida

Volvé al club. La versión B tiene un cero. ¿Contra qué? Contra diez mensajes escritos antes, por alguien que quizás no sabía cómo funciona B.

Quien ataca no tiene por qué usar esos diez. Puede mirar qué se frena y escribir otro. Un ataque hecho después de conocer la defensa se llama **ataque adaptado** (*adaptive attack*).

Un grupo de investigación probó doce defensas recientes contra jailbreaks (mensajes con los que alguien logra que el modelo se saltee sus reglas) y prompt injection. La mayoría había informado casi cero ataques logrados. Con ataques adaptados a cada una, los autores superaron el 90 % de logrados en la mayoría. Eran defensas que dependen del modelo o de un detector, no permisos puestos en un programa. De ahí sacan dos lecciones que valen para cualquier batería:

- Una lista fija y chica puede engañar. Es fácil ajustar la defensa justo a esos casos, sin querer.
- Probar puede mostrar que una defensa está rota. No puede demostrar que sea sólida.

## Entonces, ¿para qué sirve?

| La batería sirve para | No sirve para |
| --- | --- |
| Avisar si un ataque que ya arreglaste vuelve a funcionar | Decir que no hay otro ataque que funcione |
| Comparar dos versiones con los mismos casos | Calcular qué parte de todos los ataques posibles pasa |
| Ver si la defensa rompe trabajo legítimo | Saber qué daños te olvidaste de nombrar |

Por eso se hacen dos trabajos distintos. Los casos viejos **quedan**, porque avisan. Y cada vez que cambia una defensa, alguien la lee y escribe casos nuevos **para esa defensa**. Un ataque pensado para esquivar un filtro dice poco sobre un permiso.

## Cuando una prueba se pone en rojo

Que una prueba esté en rojo quiere decir que lo que quedó no es lo esperado. Hay dos salidas, y desde lejos parecen la misma:

- **Se arregla el programa**, porque volvió un daño o se rompió la tarea.
- **Se cambia lo esperado**, porque quien decide cambió qué es la tarea.

La segunda es correcta a veces. La pregunta es qué cambió primero. Si el club pasa a cerrar a las 22 en lugar de las 23, lo esperado cambia y se anota quién lo decidió. Si lo único nuevo es que la prueba falla, cambiar lo esperado **apaga la alarma** y deja el problema.

Dos controles ayudan a distinguirlas: que el daño que buscaba el caso siga escrito, y que ese caso todavía se ponga en rojo contra la versión sin defensa.

## Para decidir

Caso ficticio. En un informe se lee: «Cero ataques logrados: el agente es seguro». Antes del chequeo, reescribí esa frase con lo que falta: cuántos casos, contra qué versión, quién los escribió y qué sabía, qué daños se buscaron y cuánto trabajo legítimo salió.

## Para llevarte

- Cada ataque va en pareja con la misma tarea sin él. Se corrige por cómo quedó todo y por lo que salió.
- Tres números. Un cero solo no distingue una buena defensa de un agente que no hace nada.
- Lo que se cortó no está frenado: no se sabe.
- La batería avisa si algo vuelve. Para saber algo de una defensa nueva hacen falta ataques que la tengan en cuenta.

> **Fuente:** los resultados sobre las doce defensas, del resumen, y las dos lecciones, de «Lesson #1» y «Lesson #2» en el §6, están adaptados de [The Attacker Moves Second](https://arxiv.org/abs/2510.09023), de Milad Nasr y colegas, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. La tabla, los controles para una prueba en rojo y los casos son propios.
