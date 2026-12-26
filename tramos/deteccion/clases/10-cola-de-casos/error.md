# La nota del cambio de turno

Caso ficticio. Un taller de relojes de torre arma su cola de casos con reglas escritas. Alguien la dejó lista para el turno siguiente, con una nota.

**Las reglas del taller:**

- Dos alertas van juntas si tienen la misma identidad conocida, el mismo equipo y hasta 30 minutos desde la anterior de ese caso.
- Cada factor vale 3, 2 o 1, como en la lectura. Un dato que falta cuenta 3, y el puntaje lleva un signo de pregunta.
- Pesos: importancia 3, evidencia 1, espera 2.
- Si dos casos empatan, va antes el que empezó antes.

**La cola:**

| Lugar | Caso | Horas | Alertas | Identidad | Equipo | Importancia | Evidencia | Espera | Puntaje |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | C2 | 09:05 | 1 | sin dato | planos | alta | dos fuentes | sin dato | 18? |
| 2 | C4 | 09:30 a 09:35 | 2 | taller (compartida) | pedidos | media | dos fuentes | ahora | 15 |
| 3 | C5 | 10:20 | 1 | nora | planos | alta | una fuente | hoy | 15 |
| 4 | C6 | 10:30 a 10:45 | 4 | agente-turnos | turnos | sin dato | indicio | hoy | 14? |
| 5 | C1 | 09:00 a 09:40 | 3 | nora | planos | alta | una fuente | igual | 13 |
| 6 | C3 | 09:10 a 09:50 | 14 | limpieza | impresora | baja | indicio | igual | 6 |

La nota suena segura. **Tres de sus nueve afirmaciones están equivocadas:** la tabla y las reglas las contradicen, o no alcanzan para sostenerlas.

> 1. C1 y C5 son de la misma identidad y del mismo equipo, y está bien que sean dos casos.
> 2. C4 y C5 empatan, y C4 va antes porque empezó antes.
> 3. C2 va primero porque su problema sigue y cada rato es peor.
> 4. Si se averigua que `turnos` tiene importancia baja, C6 pasa al último lugar.
> 5. Si se averigua que en C2 esperar no cambia nada, C2 pasa al tercer lugar.
> 6. C3 tiene más alertas que todos los otros casos juntos, y eso no le suma puntos.
> 7. Si el peso de la evidencia pasa de 1 a 2, C1 pasa a estar antes que C6.
> 8. Las dos alertas de C4 las provocó una misma persona, porque están en un mismo caso.
> 9. Que la cola salga igual cada vez no muestra que los pesos estén bien elegidos.

Para cada afirmación, decidí si se sostiene. Para cada equivocada, escribí **la evidencia que la refuta** (una celda de la tabla o una regla) y **la prueba mínima** que lo mostraría: qué cuenta harías o qué dato buscarías. Para las otras, escribí qué las sostiene.
