# Solución: el informe para la gerencia

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Usa la cuenta con fallas independientes como si fuera lo que pasó.** 0,1 × 0,1 × 0,1 es uno en mil. **Evidencia:** en los datos son 14 de 200, el 7 %. **Prueba mínima:** el último renglón de `correr.py`: dejan pasar 14, por separado 0,2. **Qué hacía falta:** preguntar de dónde sale el número. Uno en mil sale de un supuesto, y contar lo desmiente.

**6. Mira lo que cobra la regla y no lo que escala.** **Evidencia:** con ella, las escaladas de más pasan de 12 a 41. **Prueba mínima:** 29 más, a 20 minutos cada una, son 9 horas y 40 minutos de quien investiga. **Qué hacía falta:** contar los dos errores. Que no use un modelo dice algo de lo que cobra, no de cuánto trabajo da.

**8. Cambia sobre qué se calcula el 60 %.** **Evidencia:** el resumen del estudio dice «models agree 60% of the time **when both models err**», y habla de uno de los conjuntos de preguntas. **Prueba mínima:** leer la frase completa. **Qué hacía falta:** preguntar «¿60 % de qué?». Es la parte de las veces que eligen la misma respuesta equivocada, entre las preguntas que los dos erraron.

## Las correctas que se les parecen

- **1** es correcta: las dos partes se cuentan en los datos. La 2 habla de lo mismo y usa la cuenta en lugar del conteo.
- **3** es correcta: `r1 + r4` deja pasar 15. Dice «ayudó poco» en estos casos, no que otra empresa nunca ayude.
- **4** es correcta: las dos dejan pasar 20 solas; con `r1`, 3 contra 15. Lo que vale una mirada sola no dice cuánto agrega.
- **5** es correcta: sale de `correr.py campos`. Por eso un reenvío pide investigar y no prueba un problema.
- **7** es correcta: 3 de 200 siguen pasando. Reconoce lo que queda sin cubrir, al revés que la 2.
