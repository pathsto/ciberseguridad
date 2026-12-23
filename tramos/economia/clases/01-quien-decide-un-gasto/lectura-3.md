# Días de trabajo y días de espera

## Un pedido casi siempre está quieto

**Caso ficticio.** El centro cultural compra un proyector. Este es el registro completo. Los días que no figuran, nadie tocó el pedido:

- 5 de mayo: Cine escribe el pedido.
- 8 de mayo: Tesorería pregunta cuánto sale el envío.
- 13 de mayo: Cine contesta.
- 14 de mayo: Tesorería aprueba.
- 16 de mayo: Tesorería lo compra.

¿Cuánto tardó? ¿Y cuánto se trabajó? Son dos números distintos, y para separarlos hace falta una regla fija:

- **Total:** todos los días del calendario, desde el primero hasta el último, **contando los dos**. También cuentan los fines de semana, porque quien espera el proyector también los espera.
- **Día de trabajo:** un día en que alguien hizo algo con el pedido, aunque haya sido un rato.
- **Día de espera:** todos los demás.

Con una marca por día, T para trabajo y un punto para espera, el recorrido queda así:

```text
día   5  6  7  8  9 10 11 12 13 14 15 16
      T  .  .  T  .  .  .  .  T  T  .  T
```

Hay 5 días de trabajo y 7 de espera: 12 en total. Se comprueba por otro lado: 16 − 5 = 11, **más 1** porque contamos el primero y el último. Si restás y no sumás ese día, te va a faltar uno. Si cruzás de mes, sumá los días que quedan de un mes y los que van del otro.

Cada día lleva una sola marca. Por eso trabajo más espera **tiene** que dar el total. Si no da, hay un día sin marca o contado dos veces.

## La espera tiene un lugar

«Tesorería tardó nueve días en aprobar» suena bien: el pedido se escribió el 5 y se aprobó el 14. Miremos quién tenía el pedido en cada espera:

| Espera | Días | Qué se esperaba |
| --- | --- | --- |
| 6 y 7 | 2 | Que Tesorería lo mirara |
| 9 a 12 | 4 | Que Cine contestara |
| 15 | 1 | Que Tesorería lo comprara |

La espera más larga fue la respuesta de Cine, y Tesorería solo tuvo el pedido quieto dos días antes de contestar. El registro muestra **dónde** estuvo quieto el pedido. No muestra **por qué**: quizás Cine estaba en pleno festival. Una espera no prueba que alguien haya sido lento.

## No toda espera se puede sacar sola

Imaginá que la aprobación solo sale en una reunión fija, los días 14. Si Cine contesta el 9 en vez del 13, ¿el proyector llega antes? No: el pedido espera cuatro días más en otra carpeta y se aprueba el 14 igual. Acortar un paso adelanta el final solo si lo que sigue también puede adelantarse.

Antes de proponer un cambio, volvé a dibujar el recorrido con ese cambio y mirá la última fecha.

## Para llevarte

- Quien pide, usa, paga, mantiene y aprueba pueden ser personas distintas, y cada una mira otra cosa.
- Primero se junta lo que es una sola compra; después se mira el monto, las excepciones y las opiniones.
- Opinar no es aprobar, y una opinión que falta no es un rechazo.
- Trabajo más espera da el total, contando el primer día y el último. La espera dice dónde, no por qué.

> **Fuente:** la forma de contar, el registro y los casos son propios de esta clase.
