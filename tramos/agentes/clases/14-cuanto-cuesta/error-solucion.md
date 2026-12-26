# Solución: el informe para la cooperativa

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. Con el minuto gratis, el más barato es el escalonado, y el chico sigue siendo el más caro.** La revisión lo encarece, pero no es lo único: reparte 292,40 créditos de modelo entre cuatro tareas. **Evidencia:** 73,10 créditos por tarea cumplida, contra 66 del grande y 50 del escalonado. **Prueba mínima:** `python3 tabla.py 0`. **Qué hacía falta:** separar las dos causas antes de elegir una.

**6. Gastó menos en la suma, no en cada tarea.** En las que pasaron al modelo grande pagó los dos intentos. **Evidencia:** en la tarea 4, el escalonado gastó 8,10 + 62,50 = 70,60 créditos y el grande, 62,50. En la 7, la 9 y la 10 también gastó más. **Prueba mínima:** sumar las llamadas de la tarea 4 en los dos diseños, a mano o con `costo_corrida`. **Qué hacía falta:** no pasar del total a cada caso. Una suma menor no dice que cada parte sea menor.

**8. Sí se lo suben.** Es cierto que se divide por ocho, pero arriba está lo que gastaron las diez. **Evidencia:** las tareas 6 y 10 suman 95,35 créditos de modelo y 9 minutos. Sin ellas, el costo por tarea cumplida daría 56,83 en vez de 80. **Prueba mínima:** saltear en `resumir` las no cumplidas, como en la parte 5, y comparar. **Qué hacía falta:** mirar qué hay arriba de la división, no solo abajo.

## Las correctas que se les parecen

- **1** es correcta: 124 − 46 = 78, y las primeras cuatro costaron 46.
- **2** es correcta: 2,44 créditos por llamada y 292,40 en total son los menores de la tabla; 173,10 por tarea cumplida es el mayor. Se parece a la 3, que agrega una causa equivocada.
- **4** es correcta: 106 contra 110 del escalonado y 273,10 del chico.
- **5** es correcta: el grande pasaría de 2 minutos a 1 y el escalonado, de 3 a 1,50. La diferencia baja de 1 minuto a medio, y 16 ÷ 0,50 = 32.
- **7** es correcta: con una tarea que saliera distinta en cada diseño, el orden podría cambiar. La tabla cuenta lo que pasó en esas diez.
- **9** es correcta: el grande tardó 54 segundos en la más larga; el escalonado, 78, y el chico, 80. Con ese tope queda uno solo, y el costo ya no decide.

Las equivocadas no son las más largas de la lista: las más largas, la 5 y la 7, son correctas.
