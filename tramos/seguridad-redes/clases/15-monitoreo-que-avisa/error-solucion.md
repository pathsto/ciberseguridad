# Solución: la nota de cierre

Las equivocadas son la **3**, la **6** y la **9**.

## Las tres equivocadas

**3. La prueba usa otra regla.** `/prueba-del-sensor` da la alerta 1001600, y `/clientes`, la 1001601. Comparten el filtro, el sensor y el script, pero no la regla ni el renglón de la lista. **Lo que falta:** en la ronda 8 nadie pidió `/clientes`, así que ningún archivo lo muestra. Puede que llegue; no está probado. **Prueba mínima:** pedir `/clientes` desde `asistente` y esperar una `ALERTA` con 1001601. **Pista que lo mostraba:** el plano borrado. En la ronda 7 las pruebas daban `bien` y esa alerta no llegaba.

**6. El cero del kernel habla de una sola clase de pérdida.** No cuenta lo que descartó la placa, ni lo que pasó por otra interfaz, ni lo que ocurrió con el sensor apagado. Y si el sistema no informa el dato, `tcpdump` también muestra 0. **La evidencia** está en la ronda 7: los contadores daban 0 y faltaba el pedido a `/clientes`. **Prueba mínima:** comparar el registro de cada servidor con las capturas, pedido por pedido, para esas horas. **Pista que lo mostraba:** quién cuenta y qué alcanza a ver.

**9. El que se cae no avisa.** La `FALLA` la escribe el script. **La evidencia** está en `avisar.py`: ningún otro programa escribe en esa lista. Si no corre, no aparece ningún renglón. **Prueba mínima:** saltear una pasada y mirar `avisos.txt`: tiene que quedar igual. **Pista que lo mostraba:** el que vigila y el vigilado son el mismo. Se nota por la hora de la última pasada, si alguien la mira.

## Las que se sostienen y se les parecen

- **1** usa dos pedidos: uno que no tiene respuesta y otro que sí. Con el primero solo, `cobros` podría estar apagado.
- **2** dice lo mismo que mostró la prueba, y nada más: esa zona, en esa ronda.
- **4** se apoya en el renglón de las 13:02:25, con el número 1001612.
- **5** sale de `eve.jsonl`, que tiene esa alerta, y de `avisos.txt`, que no.
- **7** sale de `servidores.txt`, a las 13:03:40. Otra fuente vio lo que el sensor no.
- **8** es la compañera de la 9. Ahí el script sigue corriendo y nota que falta la prueba.
