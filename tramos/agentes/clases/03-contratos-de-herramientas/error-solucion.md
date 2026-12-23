# Solución: las notas para sumar una cuarta herramienta

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Una regla que el validador no mira no rechaza nada.** Los seis pasos leen `type`, `properties`, `required`, `enum` y `additionalProperties`. Para ellos, `minLength` es una palabra más. **Evidencia y prueba mínima:** en la parte 5, el aviso con `"texto": ""` salió antes y después de agregar `"minLength": 1`. **Qué hacía falta:** sumar un paso al validador, o usar uno que conozca esa palabra.

**5. Sin `additionalProperties`, un campo de más se acepta.** Figurar en `properties` sirve para tener reglas, no para tener permiso. **Evidencia y prueba mínima:** «Additional Properties», en Understanding JSON Schema, dice que por defecto se permiten. En el laboratorio, sacá esa línea del contrato de `enviar_aviso` y corré `python3 check.py contratos`: aparece `REVISAR` en «un campo de más». **Qué hacía falta:** dejar `"additionalProperties": false`.

**8. Cumplido no quiere decir que fuera lo pedido.** El validador y la herramienta ven el número de la tarea, no lo que dijo la persona. **Evidencia y prueba mínima:** el pedido 10 pasó, se ejecutó sin error y dejó una tarea sobre el E-3, cuando Raúl había hablado de la E-4. **Qué hacía falta:** comparar lo que quedó hecho con la frase de la persona.

## Las correctas que se les parecen

- **1** es correcta: `properties` nombra el campo y `required` lo vuelve obligatorio. `nota` está solo en el primero.
- **3** es correcta: el `enum` compara el valor exacto, y una mayúscula lo cambia.
- **4** es correcta y se parece a la 8: las dos hablan de lo que el validador no ve. La 4 dice quién lo ve; la 8 da por hecho que no quedaba nada por ver.
- **6** es correcta y se parece a la 2: las dos hablan de algo escrito en el contrato que nadie comprueba. La 6 lo reconoce.
- **7** es correcta: en `ciclo.py`, el rechazo del pedido 1 volvió como `herramienta 1`.
- **9** es correcta: es el primer paso. Si no hay contrato con ese nombre, no hay con qué comparar lo demás.

Las equivocadas no son las más largas de la lista: la más larga, la 4, es correcta.
