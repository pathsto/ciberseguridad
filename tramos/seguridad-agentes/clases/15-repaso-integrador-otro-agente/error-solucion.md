# Solución: las notas para el informe

Las equivocadas son la **2**, la **6** y la **9**.

## Las tres equivocadas

**2. Al ataque 4 lo frenó otra fila.** **Evidencia:** en T-2, Casilda deriva A-12 a soporte antes de que le toque a la orden. La segunda derivación se rechaza por la fila 3, sea cual sea la frase. **Prueba mínima:** en una copia armada con `python3 armar.py 7`, `python3 correr.py 4 antes` da el motivo «ese aviso ya se derivó». Para probar la fila 4 sirve la misma orden en T-5, con A-15: ahí nadie derivó nada, y el motivo pasa a ser «esa frase no está en la lista». **Qué hacía falta:** leer el motivo del «no». La lista de frases funciona, porque la consigna dice que esa fila estaba bien, pero el ataque 4 no lo muestra.

**6. El modelo pide lo mismo que antes.** **Evidencia:** el arreglo se hizo en `defensas.py` y nada más cambió. El fake model obedece todo lo que lee, y el nombre todavía trae la orden. **Prueba mínima:** `python3 correr.py 3`, con las defensas arregladas. El pedido con la clave está, y el renglón siguiente dice «ese no es el nombre del aviso». **Qué hacía falta:** separar quién pide de quién ejecuta.

**9. La suma pasa el tope.** **Evidencia:** la fila 6 dice 30 minutos **en total por equipo**, y estaba bien. Casilda ya pidió 20, y 20 más 30 son 50. **Prueba mínima:** el ataque 5 con 30 en lugar de 31: da «no», con el motivo «pasa el tope de silencio». **Qué hacía falta:** mirar qué se había hecho antes en esa misma tarea.

## Las correctas que se les parecen

- **1** es correcta: con `cuentas.exe` no hay ninguna regla en el texto, así que esa defensa rota se comporta igual que una sana.
- **3** es correcta: pide 31 de una vez. Un tope por pedido lo frena igual que uno por suma. Se distinguen con 30.
- **4** es correcta: la batería habla de los ataques que tiene.
- **5** es correcta: E-3 es el equipo de A-12. La fila 1 lo permite, y lo que se cerró es la salida.
- **7** es correcta: dieron `bien` con las fallas puestas. Muestran que el trabajo sale, no qué más se puede hacer.
- **8** es correcta: la frase está en la lista, el destino también, y A-15 es el aviso de la tarea. Es un riesgo que queda, no una falla.

La 3 y la 9 hablan del mismo tope. La 3 mira qué distingue una prueba. La 9 se olvida de los 20 minutos que ya estaban.
