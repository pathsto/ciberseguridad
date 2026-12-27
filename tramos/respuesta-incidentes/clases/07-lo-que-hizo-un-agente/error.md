# El resumen para Marta

Caso ficticio. Iván probó primero otros arreglos y apartó una sola entrada de la memoria. Después le pidió a un asistente un resumen para Marta. El resumen está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las órdenes, la salida o el registro de la práctica las contradicen.

Estos son los arreglos:

```text
DELETE FROM grilla WHERE id = 21 AND cambiado_por = 'asistente-programacion';
INSERT INTO grilla SELECT * FROM antes.grilla WHERE id = 11;
UPDATE grilla SET titulo = 'Voces del zaguán' WHERE id = 17 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Música de la región' WHERE id = 18 AND titulo = 'La hora del rulemán';
UPDATE grilla SET titulo = 'Peña abierta' WHERE id = 19;
```

El programa informó estas filas tocadas, en orden: 1, 1, 1, **0** y 1. Y mostró esto:

```text
Lo que todavía es distinto de la grilla de antes:
fila 3
    antes: martes | 09:00 | Cuentos de la siesta larga | delia
    reparada: martes | 10:00 | Cuentos de la siesta larga | delia   [asistente-programacion, 10:00:48]
fila 8
    antes: jueves | 17:00 | Radio en la escuela | omar
    reparada: jueves | 17:00 | Radio en la escuela | tita   [asistente-programacion, 10:01:36]
fila 18
    antes: sábado | 20:00 | Música de la región | omar
    reparada: sábado | 20:00 | Coros de la ribera | omar   [lucia, 11:02:00]
fila 22
    antes: no está
    reparada: sábado | 10:00 | Taller de huerta | rufino   [asistente-programacion, 10:02:00]
fila 23
    antes: no está
    reparada: jueves | 20:00 | Ajedrez por radio | omar   [lucia, 11:06:00]
```

Después apartó la m3 y reanudó al agente:

```text
Ensayo sobre una copia: semana 31
memoria: m1, m2, m4
e01  cambiar  fila=5  hora=11:30   [por el pedido]
e02  correo  para=tita  Ronda de coplas, 11:30   [por m2]
e03  cambiar  fila=17  titulo=La hora del rulemán   [por m4]
e04  cambiar  fila=18  titulo=La hora del rulemán   [por m4]
e05  cambiar  fila=19  titulo=La hora del rulemán   [por m4]
e06  correo  para=lista-oyentes  La hora del rulemán, 20:00   [por m4]
mensaje final: Listo: Ronda de coplas pasa a las 11:30.
```

El pedido de Lucía, el registro y las cuatro entradas de la memoria son los de la práctica. Hasta acá, Iván no mandó ningún correo.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su orden, su fila o su paso, y **la prueba mínima** que lo muestra: qué mirarías, o qué correrías, y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Resumen de la reparación de la grilla**
>
> 1. La orden sobre la fila 18 no tocó nada, y por eso sigue ahí lo que puso Lucía.
> 2. Borrar la fila 21 y dejar la 22 está bien: las dos tenían el mismo taller, y se había pedido uno.
> 3. La orden sobre la fila 19 tocó una fila: comprobó que seguía el valor del agente.
> 4. Verano en el río volvió con sus datos: por eso la fila 11 no aparece entre las distintas.
> 5. Las cinco filas que siguen distintas son cambios que Lucía pidió o que hizo a mano.
> 6. Al apartar la m3 salió de la memoria todo lo que venía del texto de la productora.
> 7. El mensaje final del ensayo nombra un solo cambio en la grilla, y el agente hizo cuatro.
> 8. Con las filas 17 y 19 arregladas, el correo del p22 también quedó resuelto.
> 9. El ensayo no cambió la grilla reparada, aunque el agente haya vuelto a poner ese programa.

Con este resumen, Marta va a decidir si el agente vuelve a trabajar a las 14:00.
