# Las notas del mostrador

Caso ficticio. Quien programó el préstamo de equipos del grupo de espeleología le dejó estas notas a la próxima persona. La base es la de la práctica: el equipo 1 es el taladro y queda uno. Todas las sesiones usan el modo por defecto de PostgreSQL. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué escribe cada ventana, en qué orden, qué esperás ver y qué se vio. Sin máquina virtual, citá el paso de una transcripción de la práctica. Para las correctas, escribí qué la sostiene.

> **Notas para dos ventanas**
>
> 1. Dentro de una misma transacción, el mismo `SELECT` puede dar primero 1 y después 0.
> 2. Si A descontó el taladro y todavía no confirmó, B lo sigue viendo disponible y no recibe ningún aviso.
> 3. Después de un `UPDATE 0`, la transacción sigue abierta, y un `INSERT` del préstamo entraría igual.
> 4. Con `BEGIN` antes de leer, el número que leíste no cambia hasta tu `COMMIT`.
> 5. Mientras A tiene reservado el taladro, B puede prestar un casco sin esperar.
> 6. Quien esperó con `FOR UPDATE` recibe el número que había cuando preguntó, así que le conviene leer de nuevo antes de decidir.
> 7. Con la condición adentro del `UPDATE` y mirando cuántas filas cambió, no hace falta un `SELECT` previo para no prestar de más.
> 8. Si B espera con la condición en el `UPDATE` y A cancela, B se puede llevar el taladro.
> 9. Alcanza con que A lea con `FOR UPDATE`. B puede seguir como en la parte 3 de la práctica, porque su `UPDATE` espera.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
