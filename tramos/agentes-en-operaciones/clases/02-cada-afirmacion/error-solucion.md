# Solución: el resumen para Elsa

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Toma la frase del agente por comprobada.** **Evidencia:** E-108 dice `resultado` = fallido. **Prueba mínima:** leer el renglón del programa, «E-108 (…): resultado = fallido», al lado del que escribió el agente. **Qué hacía falta:** recordar que «comprobada» habla de la cita. **Por qué importa:** Elsa saldría a revisar `carpetas` como si hubieran entrado.

**5. Convierte un «no se sabe» en un «no».** **Evidencia:** R-1 dice `resultado` = sin dato. **Prueba mínima:** buscar en R-1 la palabra que diga que es segura. No está. **Qué hacía falta:** mirar el motivo del rechazo, además del estado. Que la herramienta no tenga datos no dice nada bueno ni malo de la dirección.

**8. La primera mitad del motivo suena bien y la regla es otra.** **Evidencia:** en `revisar`, toda deducción termina en `PARA_REVISAR`, sin mirar los apoyos. **Prueba mínima:** A-14 tiene sus dos apoyos comprobados y quedó igual para revisar. **Qué hacía falta:** separar «los hechos son ciertos» de «los hechos alcanzan para concluir esto».

## Las correctas que se les parecen

- **1** es correcta, y es lo que la 2 se olvida.
- **3** es correcta. Se parece a la 5: las dos salen de un rechazo, y esta se queda en «no se sabe». También acierta las horas: de 02:00 a 02:20 `bar-1` estaba completo y no hay eventos de esa cuenta; el hueco empieza a las 02:20.
- **4** es correcta por lo mismo: falta la cita, y eso no prueba lo contrario.
- **6** es correcta. Acá el rechazo sí trae un dato que contradice a la afirmación: E-101, un ingreso correcto.
- **7** es correcta: de 02:19:45 a 02:31:40 pasan casi doce minutos, con la misma cuenta y la misma dirección.
- **9** es correcta: `hotel-1` no figura entre los equipos que mandan registros a la fuente `archivos`, y la consulta no lo incluía.
