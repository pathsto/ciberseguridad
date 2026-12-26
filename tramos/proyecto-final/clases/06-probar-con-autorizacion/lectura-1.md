# Reglas antes que pruebas

## Poder no es tener permiso

Probar un sistema es intentar que haga algo que no debería. Desde afuera se parece mucho a atacarlo. La diferencia no está en la herramienta ni en la intención: está en que alguien que puede autorizarlo dijo que sí, a qué y hasta dónde.

Una clave no es ese permiso. Quien te dio una cuenta para trabajar te dejó usar el sistema, no buscarle fallas. Tampoco alcanza con «probá lo que quieras», dicho en un pasillo: cuando algo se rompa, cada uno va a recordar una frase distinta.

Quien autoriza solo puede autorizar **lo suyo**. La web de una asociación puede correr en la computadora de otra empresa, cobrar con un banco y usar un modelo de un tercero. Cada uno decide sobre su parte.

## Lo que se escribe

Las reglas contestan siete preguntas:

1. **Quién autoriza y para qué.** Con nombre.
2. **Qué entra y qué se le puede hacer.** Abrir páginas con una cuenta de prueba no es lo mismo que mandar diez mil pedidos.
3. **Qué queda excluido.** Con nombre también. Sirve sobre todo para lo que alguien podría creer incluido.
4. **Cuándo.** Días, horas y huso horario. Si pasa algo raro fuera de esa hora, no fue la prueba.
5. **Con qué cuentas y qué datos.** Y qué no se copia aunque se vea.
6. **Cuándo se frena y cómo se sigue.**
7. **Cómo se reconoce una prueba,** y qué se hace con lo que deja.

La sexta es la que más se escribe mal. «Frenamos si hay problemas» obliga a decidir en el peor momento qué es un problema. Una señal sirve si dos personas que la miran contestan lo mismo.

## Un caso resuelto

Caso ficticio. Un cineclub tiene una web para reservar butacas. Las entradas se pagan en la página de una empresa de cobros. Bruno la coordina y le pide a Ema que pruebe si un socio puede cambiar la reserva de otro. Ema propone esto:

| Parte | Lo que escribió primero | Cómo quedó |
| --- | --- | --- |
| Alcance | La web del cineclub | La copia de prueba de la web. Ver, hacer y cancelar reservas con las cuentas `socio1` y `socio2` |
| Excluido | Todo lo demás | La página de cobros, que es de otra empresa. La web que usan los socios. Los correos: no se le escribe a nadie |
| Horario | El fin de semana | Sábado 6 y domingo 7 de marzo de 2027, de 9 a 13, hora de Montevideo |
| Se frena | Si algo sale mal | Si aparece el nombre de un socio de verdad, o si la copia tarda más de diez segundos en contestar |
| Qué se hace al frenar | — | Cortar, no borrar nada, anotar la hora y avisar a Bruno. Se sigue cuando Bruno contesta |

Mirá las decisiones:

1. **La página de cobros se nombra.** Está a un clic de distancia, y «todo lo demás» no le avisa a nadie que ya cambió de sistema. Bruno no puede autorizar a probarla.
2. **Hay dos cuentas de prueba.** Una sola no alcanza para ver si alguien cambia lo de otro, y usar la de un socio sería meterse con sus datos.
3. **Que aparezca un nombre real frena.** Quiere decir que la copia no tenía solo datos inventados. Ema no sigue mirando para confirmarlo: con uno alcanza.
4. **También está escrito cómo se sigue.** Si no, la prueba se retoma cuando a quien prueba le parece que ya está.

> **Fuente:** las partes salen del modelo del apéndice B de [SP 800-115](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf), de Karen Scarfone, Murugiah Souppaya, Amanda Cody y Angela Orebaugh, publicado por el National Institute of Standards and Technology. Solo enlace. Cambios: resumen con palabras propias, otro orden y ejemplo. El original trae más partes y aclara que cada organización lo adapta.
