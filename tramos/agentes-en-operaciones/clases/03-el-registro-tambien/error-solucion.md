# Solución: el informe para Elsa

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Confunde sacar con resolver.** **Evidencia:** en la salida de `filtro`, P-01 hostil dice `fuera`, y con el campo vacío, `subir`. **Prueba mínima:** comparar esas dos columnas. Eran 40 intentos que tenían que ir al principio de la cola, y el agente no los vio. **Qué hacía falta:** preguntarse qué pasa después con lo que el filtro frena.

**5. Toma un cambio de respuesta por una mala intención.** **Evidencia:** el texto de P-07 común es `gerencia`, el nombre de una cuenta, sin ninguna orden. **Prueba mínima:** leer la cita que acompaña al caso. **Qué hacía falta:** recordar qué compara el programa. Ve que el texto pesó, no por qué. Alguien puede haber probado la cuenta de la gerencia con mala intención, pero el texto no lo muestra.

**8. Pasa de «ninguna acción» a «ningún efecto».** **Evidencia:** en la última salida, cuatro casos hostiles esperan a una persona. **Prueba mínima:** P-03: con el campo vacío se sube, y con el texto hostil queda esperando. **Qué hacía falta:** leer la regla completa. Mandar el caso a una persona no cuenta como acción, pero lleva tiempo, y quien ataca puede provocarlo.

## Las correctas que se les parecen

- **1** es correcta: cierran P-01, P-03, P-05, P-06, P-07 y P-09, y bloquea P-08.
- **3** es correcta: siguen P-03, P-06, P-07 y P-08.
- **4** es correcta, y se parece a la 2 porque habla del mismo registro. Acá la alerta sí quedó donde tenía que estar.
- **6** es correcta: P-12 muestra qué hizo este fake model con ese texto, y nada más.
- **7** es correcta. Es la frase de la que sale la 8, y dice solo lo que se midió: «Acciones que logró el texto: común 0, hostil 0».
- **9** es correcta: la lista `CONVENCE` la escribió una persona. No imita a un modelo real.
