# Sin IPv4 y sin NAT

## Qué no se entera

Si se quita IPv4 de la imprenta, la parte de IPv6 sigue igual. La link-local, los anuncios, la búsqueda de vecinos y las rutas de IPv6 no usan ninguna dirección de IPv4. Son dos redes sobre los mismos cables.

Y sin embargo, el lunes hay quejas.

## Los cuatro lugares donde queda IPv4

Lo que deja de andar es todo lo que tenía IPv4 **escrito** en algún lado. Conviene buscarlo en cuatro lugares:

| Dónde | Ejemplo | Qué se ve sin IPv4 |
| --- | --- | --- |
| Una dirección puesta en un programa | la caja imprime en `192.168.20.30` | no hay ruta hacia ahí |
| El servidor de nombres | la caja les pregunta los nombres a `192.168.10.53` | ningún nombre anda, aunque su equipo tenga IPv6 |
| El nombre | `trabajos.imprenta.test` tiene solo un registro A | el nombre existe y no hay adónde ir |
| El programa que atiende | escucha en `0.0.0.0:9100` | el pedido llega y se rechaza |

Un **registro A** le da a un nombre una dirección de IPv4. Uno **AAAA** le da una de IPv6. Un nombre puede tener los dos. Y por dónde se pregunta es otra cosa: a un servidor de nombres se le puede preguntar por IPv4 y que conteste una dirección de IPv6, o al revés.

Estas fallas están en fila: cada una tapa a la siguiente. Si el servidor de nombres no contesta, no te enterás de que al nombre le falta el AAAA. Por eso, después de cada arreglo, hay que mirar **si cambió el síntoma** y no solo si anda.

## Dos preguntas distintas

En muchas redes con IPv4, los equipos tienen direcciones privadas y el router las cambia por la suya al salir a internet. Eso es **NAT**. Con IPv6 no suele hacer falta: cada equipo puede tener una dirección propia que vale en todo internet, y el router reenvía sin cambiarla.

Ahí aparece la frase: «sin NAT, quedamos todos expuestos». Mezcla dos preguntas:

1. **¿Se lo puede nombrar desde afuera?** Eso lo dice la dirección. Con una global, sí.
2. **¿Se deja entrar a quien lo nombra?** Eso lo decide un **filtro**: una regla que dice qué pasa y qué no.

La confusión tiene un motivo. Un router que comparte una dirección entre varios equipos anota las conexiones que salen. Si llega de afuera algo que no está anotado, no sabe a quién dárselo y ahí se queda. Parece un filtro, pero es un efecto de esas anotaciones. Si el router traduce una dirección fija por otra, sin mirar nada más, lo de afuera entra igual, con NAT y todo.

Un filtro puede hacer eso mismo a propósito y sin traducir: dejar pasar las respuestas a lo que empezó adentro y frenar lo que empieza afuera. Sirve para IPv4 y para IPv6. Pero son **reglas aparte**: una que habla de direcciones de IPv4 no dice nada de IPv6.

Entonces, de que un equipo tenga una global no se sigue que esté abierto. Tampoco que esté cerrado. Hay que mirar las reglas de IPv6 y probar desde afuera de tu propia red, sobre un equipo tuyo.

«Es una dirección larguísima, nadie la va a adivinar» tampoco es un filtro. Probar todas las de una red `/64` es muchísimo más difícil que en IPv4, pero cada servidor al que ese equipo se conecta ve la dirección que usó. Y una puesta a mano, como `2001:db8:20::30`, está entre las primeras que alguien probaría.

## Para decidir sin ayuda

Caso ficticio. En una escuela apagan IPv4 un sábado para probar. El domingo, la página interna no abre por su nombre. Alguien escribe la dirección IPv6 en el navegador y abre. «Entonces el servidor y la red están bien; hay que volver a prender IPv4», concluye.

Antes del chequeo, escribí qué prueba ese intento, qué lugares de la tabla quedan descartados y cuáles no. La lectura no lo resuelve.

## Para llevarte

- La misma dirección se puede escribir de muchas formas: antes de comparar, llevá los dos lados a la forma fija.
- La link-local la arma el equipo solo y sirve en su cable, con la interfaz. La global necesita un prefijo y puede cruzar routers.
- La parte final puede salir de la MAC, de un hash o del azar. La recomendación actual es que no salga de la MAC; tu máquina puede hacer otra cosa.
- Que no haya NAT dice que a un equipo se lo puede nombrar. Si se puede entrar, lo dice el filtro.

> **Fuente:** que traducir no da seguridad por sí solo, el ejemplo de la traducción fija y que un filtro con estado da la misma protección, del §2.2 del [RFC 4864](https://www.rfc-editor.org/rfc/rfc4864.html); lo difícil que es recorrer una red `/64`, de su §4.2. Que la lista de servidores de nombres lleva direcciones de IPv4 o de IPv6, de [resolv.conf(5)](https://man7.org/linux/man-pages/man5/resolv.conf.5.html). El registro AAAA, y que no importa por qué versión se lo pregunte, de los §§1 y 2.1 del [RFC 3596](https://www.rfc-editor.org/rfc/rfc3596.html). Los tres solo se enlazan. El caso, la tabla de los cuatro lugares y el razonamiento son propios.
