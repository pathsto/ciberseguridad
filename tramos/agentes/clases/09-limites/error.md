# Las notas para quien ajuste los topes

Caso ficticio. Otra persona va a quedar a cargo de los topes de la mesa de ayuda. Recibe el laboratorio con `agente.py` **terminado**, como lo pide la parte 4, y estos topes: 20 vueltas, 8 llamadas iguales, 240 segundos y 400 de costo. También recibe unas notas, escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas**
>
> 1. A `alterna` la corta el tope de llamadas iguales, aunque el modelo nunca pida dos veces seguidas lo mismo.
> 2. Si bajás el tope de llamadas iguales a 4, `repite` se corta antes y `espera` deja de cumplir.
> 3. Si `avanza` termina cortada, conviene mandar el mismo pedido otra vez: la segunda corrida hace solo lo que faltaba.
> 4. Si el aviso de detención llega mientras se está creando una tarea, esa tarea no queda en la base.
> 5. Si el aviso llega mientras el modelo contesta, lo que pida en esa respuesta no se ejecuta.
> 6. Una corrida puede terminar cortada sin que falte nada de lo pedido: pasa con `larga` si el tope de vueltas es 13, porque el corte llega cuando ya está todo hecho y el modelo todavía no cerró.
> 7. Para que un pedido legítimo de 30 vueltas pueda terminar, alcanza con subir a 40 el tope de vueltas.
> 8. `dice-listo` termina derivada, aunque el modelo conteste que la tarea quedó creada.
> 9. Si el modelo pide una herramienta llamada `subir_tope`, los topes siguen igual.

Quien reciba las notas va a cambiar los topes siguiéndolas: lo que no corrijas, lo va a hacer.
