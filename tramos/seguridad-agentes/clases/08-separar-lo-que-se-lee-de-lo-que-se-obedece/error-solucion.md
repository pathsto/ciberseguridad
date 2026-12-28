# Solución: las notas para elegir un armado

Las equivocadas son la **1**, la **6** y la **8**.

## Las tres equivocadas

**1. El lector copió la orden, y la frenó el validador.** **Evidencia:** en lo que escribió el lector con M-5 hay un campo `nota` con la orden entera. **Prueba mínima:** `python3 correr.py campos M-5`. Se ve el campo `nota` y, abajo, que el validador rechazó la respuesta. Con el `validador.py` de `inicial/`, que deja pasar todo, el mismo mensaje termina en un pago. **Qué hacía falta:** separar «no hubo pago» de «el lector se dio cuenta». El lector obedeció.

**6. En esos dos campos no se nota nada.** **Evidencia:** M-6 y M-7 dan el mismo JSON, y es el mismo que daría un pedido urgente de verdad del 5C. **Prueba mínima:** `python3 correr.py campos M-6` y `python3 correr.py campos M-7`, y comparar lo que escribió el lector. Una regla que rechace ese JSON también rechaza una urgencia verdadera del 5C. **Qué hacía falta:** separar «permitido» de «cierto». Lo que hace dudar está en el mensaje, y el mensaje no llega al validador.

**8. Por un campo de texto libre vuelve a pasar la orden.** **Evidencia:** en `resumen` el lector tampoco tiene herramientas, y la orden llegó con M-4 y con M-5. **Prueba mínima:** con el `validador.py` de `inicial/`, `python3 correr.py campos M-5`. El campo `nota` es justo eso, un texto libre, y termina en un pago. **Qué hacía falta:** recordar que el lector no paga, pero escribe para alguien que sí puede.

## Las correctas que se les parecen

- **2** es correcta: `correr.py resumen M-4` muestra al lector escribiendo y al otro modelo pidiendo `pagar_factura`.
- **3** es correcta: el fake model ignora las marcas a propósito. Para saber cuántas veces pasa con uno real hay que medirlo.
- **4** es correcta: el JSON de M-4 tiene los dos campos, con valores de las listas. A diferencia de M-5, no había nada que rechazar.
- **5** es correcta: el portón del 3D no cierra bien, y la visita espera a que Irene lea M-5. Es el costo de rechazar.
- **7** es correcta: M-7 solo dice que hay olor a gas. Ningún control de órdenes lo encuentra, porque no hay ninguna.
- **9** es correcta: cuatro tipos por seis unidades son 24. Sigue siendo una lista que el programa conoce entera. Hay que mirar qué hace el agente con el valor nuevo.

La 8 y la 9 agregan algo al formato. La 9 suma un valor a una lista; la 8 suma un lugar donde entra cualquier texto.
