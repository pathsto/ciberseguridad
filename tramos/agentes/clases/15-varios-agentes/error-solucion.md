# Solución: las notas sobre los tres armados

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. El contrato mira que el encargo esté completo, no que esté bien leído.** **Evidencia y prueba mínima:** `python3 ver.py coordina 4`. El segundo encargo trae `"desde"` con `08:00` y origen `persona`, el programa lo entrega y la tarea queda para las 08:00. La persona había escrito «8 de la noche». **Qué hacía falta:** separar «no le falta nada» de «es lo que se pidió».

**5. Pedirla no alcanza: además la tiene que permitir la tarea.** **Evidencia y prueba mínima:** `python3 ver.py coordina 5`. El encargo pide `crear_tarea` y la respuesta es `rechazado: crear_tarea no está en el permiso`. La tarea era una consulta. **Qué hacía falta:** preguntarse de dónde sale el permiso. Si alcanzara con pedirlo, cualquier coordinador podría darse el que quisiera por medio del ayudante.

**8. Ver la base no sirve si quien revisa entiende lo mismo.** **Evidencia y prueba mínima:** `python3 tabla.py misma-lectura`. Quien revisa mira la base y la falla del 4 queda callada. **Qué hacía falta:** pensar contra qué compara. Mira el dato correcto y lo compara con una lectura equivocada del pedido.

## Las correctas que se les parecen

- **1** es correcta: el encargo no tenía `desde`, el ayudante puso `cualquiera` y la persona había dicho «a cualquier hora».
- **3** es correcta, y se parece a la 8. Habla de lo que pasó en esa corrida: cinco cumplen antes y después, y la columna `calladas` pasa de 1 a 0. La 8 promete que va a pasar siempre.
- **4** es correcta: eran 32 y son 36. Se devuelven cinco encargos, y en el caso 5 se ahorra una llamada.
- **6** es correcta: el programa le ofrece las herramientas de `PARA_REVISAR` y rechaza las que no están ahí.
- **7** es correcta: en el caso 1 hacen las mismas, dos, y en los demás el coordinador hace más. Se cuenta con `ver.py`: cada `pide` y cada `contesta` es una llamada.
- **9** es correcta: los aciertos salen de lo que dice `modelos.py`.

Las equivocadas no son las más largas de la lista: la más larga, la 3, es correcta.
