# Las notas para quien siga con el agente

Caso ficticio. La cooperativa va a dejar el agente en manos de otra persona. Usa los programas de la clase, con `memoria.py` y `decisiones.py` completos y revisados con el verificador. La fecha es la de `HOY`. Alguien le pidió a un asistente unas notas para el traspaso. Están escritas para esta clase, son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, o qué línea moverías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba. Cuando una afirmación dice «nota 2» o «nota 4», habla de las seis de `mesa.db`, no de esta lista.

> **Notas de traspaso**
>
> 1. Después de `empezar 2` y `seguir` queda una sola tarea, porque el paso que la creó ya estaba anotado cuando se cerró el programa.
> 2. Si el programa se cierra después de crear la tarea y antes de anotar el paso, al volver no la repite: la tarea ya está en la base.
> 3. Al volver a abrir, el fake model sigue por donde iba porque cuenta sus respuestas en la lista que rearma el programa, no porque haya guardado algo.
> 4. Entre las notas 2 y 3 se usa la 2, aunque es más vieja: la fecha desempata solo cuando el origen es el mismo.
> 5. Si la nota 2 estuviera vencida y la 3 no, se usaría la 3.
> 6. En un encargo de Nadia se puede usar la nota 4: habla del horario, como la 1, y a diferencia de ella no está vencida.
> 7. La nota que guarda `proponer.py` queda con origen `base`, que es el que trae la propuesta.
> 8. Que la nota 2 pase la regla no prueba que E-2 siga siendo de Administración: pudo cambiar después de que se anotó.
> 9. Que haya tres filas en `pasos` no prueba que las tres herramientas hayan hecho lo pedido: si una contesta con un error, también se anota.

Quien reciba el agente va a seguir las notas al pie de la letra: lo que no corrijas, lo va a hacer.
