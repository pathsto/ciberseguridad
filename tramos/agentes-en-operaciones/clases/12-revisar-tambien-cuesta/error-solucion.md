# Solución: el informe para la gerencia

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Convierte un ahorro por alerta en tiempo libre.** **Evidencia:** ese día no sobró un minuto: se atendieron 150 y quedaron 150. **Prueba mínima:** 300 × 3,2 = 960 minutos, y el turno tiene 480. **Qué hacía falta:** preguntar «¿libres de qué turno?». El 2,8 es correcto. Los 840 salen de comparar con hacer las 300 a mano, 1800 minutos que nunca hubo.

**5. Toma «la cuenta cierra» como «se revisó todo».** **Evidencia:** en la tabla de «Cerrar lo que sobra», el día 2 tiene 150 cerradas, y nadie las miró. **Prueba mínima:** ese renglón: 150 atendidas y 150 cerradas. **Qué hacía falta:** leer cada columna. La cuenta dice que no falta ninguna alerta; no dice que alguien las haya visto.

**8. Convierte «no vino con mejores decisiones» en una causa.** **Evidencia:** los autores escriben «We therefore do not infer that additional computation causes lower quality». **Prueba mínima:** leer esa frase del §5.2. En cuatro de seis comparaciones, además, Self-Consistency gastó más que Direct-Prompt y tuvo mejor F1. **Qué hacía falta:** distinguir lo que se vio junto de lo que se probó.

## Las correctas que se les parecen

- **1** es correcta: 480 − 120 × 3,2 = 96. Compara con los minutos del turno, que es lo que le falta a la 2.
- **3** es correcta: 4,8 + 1,2 = 6. Es el quinto renglón de la última tabla de `correr.py`.
- **4** es correcta: lo muestra la tabla de «Dejarlo en espera», y dice con qué condición, 120 por día. Con 30 falsas más por día no valdría.
- **6** es correcta: 120 con el agente y 16 a mano, contra 150.
- **7** es correcta: 150 en los dos casos. Lo que limita ese día son las horas de Elsa y no los créditos.
