# El informe de la revisión de febrero

Caso ficticio. En febrero, Ciro Baldi revisó los datos antes de entrenar y le pidió a un asistente que resumiera el trabajo. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si los datos la contradicen o si el motivo que da no alcanza para lo que concluye.

Estos son los datos, completos, y las cuentas están bien hechas. La prueba son 400 mensajes sorteados entre los de enero, etiquetados por Nélida Ferro. Cada columna dice cuántos acertó el modelo:

| Grupo | Datos de enero | Datos de febrero, como llegaron | Datos de febrero, revisados |
| --- | --- | --- | --- |
| Sala | 38 de 40 | 12 de 40 | 37 de 40 |
| Juegos | 197 de 200 | 196 de 200 | 197 de 200 |
| Horarios | 98 de 100 | 98 de 100 | 98 de 100 |
| Basura | 57 de 60 | 58 de 60 | 57 de 60 |
| **Total** | **390 de 400, el 97,5 %** | **364 de 400, el 91 %** | **389 de 400, el 97,25 %** |

Lo que se hizo en la revisión:

- **Norte, horarios, basura:** 52 filas; las otras dos sedes tienen 20 y 21. Se leyeron las 52: son publicidad, y casi todas, la misma.
- **Sur, sala, basura:** 70 filas; las otras dos sedes tienen 9 y 11. Se leyeron 20: 17 eran pedidos de verdad y 3, publicidad.
- Se apartaron esas 70 de Sur en un archivo, con su motivo, y se entrenó sin ellas. No se leyó ninguna otra fila.
- La planilla de Sur la editan las doce personas de la red, con una misma clave. No guarda quién cambió qué.

> **Revisión de febrero: resumen**
>
> 1. Con los datos como llegaron, el modelo perdió 26 aciertos en total, los mismos que perdió el grupo sala: lo demás se compensa.
> 2. Como el total siguió en el 91 %, el modelo todavía reconocía cerca de nueve de cada diez pedidos de sala.
> 3. Aunque el modelo hubiera fallado los 40 pedidos de sala, con lo demás igual que en enero el total no habría bajado 10 puntos.
> 4. La celda de Norte también se salía de lo común, y dejarla fue correcto, porque se leyeron todas sus filas y las etiquetas estaban bien.
> 5. Entre las 70 filas apartadas hay al menos tres que tenían bien la etiqueta.
> 6. Las etiquetas mal puestas que se encontraron estaban en la planilla de Sur, así que las cambió alguien que trabaja en esa sede.
> 7. Con 37 de 40, la sala volvió a un resultado parecido al de enero. No se puede decir por eso que la revisión la dejó peor que antes, aunque haya un acierto menos.
> 8. Sin esas 70 filas ya no queda ninguna celda que se salga de lo común sin leer, así que los datos de febrero quedaron libres de etiquetas mal puestas.
> 9. Guardar las 70 filas en un archivo aparte, con el motivo, permite leer más adelante las 50 que nadie miró y devolver a los datos las que estén bien, sin tener que pedirle otra vez la planilla a la sede.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con el dato del caso, y **la prueba mínima** que lo mostraría: qué mirarías o qué probarías, y qué esperás ver. Para las correctas, escribí qué las sostiene.

Nélida va a decidir con este resumen: lo que no corrijas, lo va a dar por cierto.
