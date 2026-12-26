# Solución: el informe de diciembre

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Cerrar sin hacer nada no dice qué era la alerta.** **Evidencia:** A037, A038 y A039 son de «muchas lecturas», se cerraron sin acción y son de C19: el agente leyó datos de los socios, fuera de su tarea. **Prueba mínima:** poner la columna `real` de `casos` al lado de cada alerta de esa regla. Se esperan 29 con «no» y 3 con «sí». **Qué hacía falta:** separar lo que hizo quien atendía de lo que estaba pasando. Esa noche había nueve alertas.

**5. La demora se calcula con el día en que sonó.** **Evidencia:** C33 sonó el sábado 21 a las 08:35 UTC. La cola siguiente es la del lunes 23 a las 12:00: 51 horas, contra las 20 que podía esperar. **Prueba mínima:** cambiar solo esa decisión y correr `python3 guardia.py pasar`. Se espera ver C33 con 51 h 24 min. **Qué hacía falta:** mirar qué día de la semana era. Un martes a esa hora se habría visto el mismo día.

**8. Callar las primeras no agrupa las que quedan.** **Evidencia:** C40 sonó con valores de 1 a 6 en la noche del 24. Con umbral 4 quedan la 4, la 5 y la 6: tres interrupciones, y el límite es 2. **Prueba mínima:** `corregir` con 4 y `python3 guardia.py pasar`. Se espera un turno que se pasa: 2026-11-24 noche, con 3. **Qué hacía falta:** comprobar el turno del caso real, además de las paradas del ómnibus, que efectivamente se callan.

## Las que se sostienen y se les parecen

- **1** es correcta: 5 turnos con 3, 2 con 4, 3 con 5, 2 con 6, uno con 8 y uno con 9 suman 14. Y 112 dividido 56 es 2.
- **2** es correcta: hubo 6 casos distintos. Las otras tres repetían C17 una vez y C19 dos veces.
- **4** se parece a la 3 y a la 8, porque también habla de callar una regla. Se sostiene porque alguien miró qué otra la ve: «ingreso tras fallos» sonó a las 04:15, y la primera, a las 04:12.
- **6** es correcta: el promedio es de 1,7 minutos, y dice cuánto tardaron, no qué hicieron.
- **7** es correcta: son 15 casos en 16 alertas. Solo C31 sonó dos veces, y las dos en el mismo turno.
- **9** es correcta: el límite es por turno. Un promedio de 0,45 podría esconder una noche de 9.
