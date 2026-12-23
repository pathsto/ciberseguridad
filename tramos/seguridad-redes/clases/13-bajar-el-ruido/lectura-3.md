# Elegir un cambio que se pueda revisar (8 min)

Exceptuar a `monitor` parece perfecto: se va el ruido y no se pierde ningún caso nuevo. Pero esa cuenta habla de **una mañana que ya pasó**. Dice que ninguno de los problemas conocidos venía de `monitor`, no que nunca vaya a venir uno.

Si mañana alguien usa `monitor` para entrar a otra consola, la regla se calla. Y como nadie recibe un aviso de lo que no avisó, tampoco se nota.

## Tres cosas que se anotan

- **Motivo.** Qué avisos quita y por qué no sirven: ¿la regla se equivoca o acierta sobre algo permitido?
- **Alcance.** La parte más chica que resuelve el ruido: qué regla, qué equipo, para qué.
- **Fecha de revisión.** El día en que alguien vuelve a mirar si todavía hace falta. La guía del NIST pide revisar los ajustes cada tanto, y nombra en especial las listas de excepciones.

Compará dos fichas del taller, un caso ficticio:

| | Ficha 1 | Ficha 2 |
| --- | --- | --- |
| Motivo | Hace mucho ruido | `monitor` revisa la caldera cada hora; está en su lista de tareas |
| Alcance | `monitor`, en todas las reglas | `monitor` hacia `caldera:8080`, en esta regla |
| Revisión | | 1 de marzo, o antes si cambia la tarea |

Las dos quitan los mismos tres avisos de aquella mañana. La cuenta sola no las distingue. La diferencia aparece el día en que `monitor` hace otra cosa.

## Lo habitual no es un permiso

Cuando se describe lo habitual de una red, sus valores y horarios de siempre, aparecen cosas que se repiten todos los días. Que algo se repita ayuda a encontrar qué preguntar. No contesta la pregunta: una conexión que nadie pidió también puede pasar todas las noches. Una excepción se apoya en quién lo permitió, no en cuántas veces pasó.

## Probar con otra semana

Si elegís el cambio mirando una semana y lo medís con esa misma semana, va a dar bien: lo hiciste a medida. Por eso conviene:

1. elegirlo con unos avisos;
2. medirlo con **otros**, que no miraste al elegir;
3. contar los tres números las dos veces.

Eso tampoco prueba que no se vaya a perder nada. Prueba que funcionó con dos semanas en lugar de una.

Una ayuda más: callar un aviso no siempre obliga a borrar el dato. La guía del NIST cuenta que en algunos productos apagar una alerta también apaga la detección, y en otros se sigue detectando sin avisar. Saber cuál es tu caso te dice si después vas a poder buscar qué se calló.

## Para llevarte

- Qué parte de la cola sirve depende de la regla y de cuántos problemas hay para encontrar.
- Se cuentan tres números: útiles, inútiles y casos perdidos. Un aviso menos no siempre es un caso menos.
- Si la regla se equivocó, se corrige. Si acertó sobre algo permitido, se exceptúa solo eso.
- «No se perdió nada» quiere decir «nada de lo que conocemos, en los días que miramos». Por eso el cambio lleva motivo, alcance y fecha.

> **Solo consulta:** [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §3.2.3, en inglés. Paráfrasis; el caso y las fichas son propios.
