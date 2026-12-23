# Solución: la guía para sumar otro agente

Las equivocadas son la **2**, la **4** y la **8**.

## Las tres equivocadas

**2. Retirar un permiso no le cambia nada al token.** La firma pasa igual que antes. Lo que corta es que la puerta encuentre su `jti` en la lista. **Evidencia y prueba mínima:** `python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:11` contesta `acepta`. Con `p-118` al final, que lo pone en la lista, contesta `retirado`, y no `firma`: es el mismo token. **Qué hacía falta:** distinguir el token de la lista, que está en otro lado.

**4. El agente puede lo que Teo le prestó, no lo que Teo puede.** Decide `scope`, no el nombre que está en `sub`. **Evidencia y prueba mínima:** Irupé puede leer los pagos, y `python pedir.py prestado agente-riego leer pagos/jornales.csv 10:05` contesta `permiso`. **Qué hacía falta:** buscar el permiso exacto en la lista.

**8. Decide el `act` de más afuera, que es quien actúa ahora.** Los de adentro cuentan por dónde pasó la tarea, y el §4.1 del RFC 8693 dice que no se usan para decidir. **Evidencia y prueba mínima:** `python check.py`, con una puerta que tome el de adentro, marca `llama el agente anterior de la cadena` y también `el agente, que recibió la tarea de otro agente`. **Qué hacía falta:** leer la cadena desde afuera.

## Las correctas que se les parecen

- **1** es correcta: es el paso 3 de la puerta. Si no los comparara, serviría un permiso copiado.
- **3** es correcta: en el registro `prestado` están los cuatro rechazos por `permiso`. Son los renglones que más dicen sobre un agente que se desvía.
- **5** es correcta: es el permiso `valvulas` del laboratorio, que sale `destinatario`.
- **6** es correcta: hay un solo nombre porque no representa a nadie.
- **7** es correcta, y se parece a la 4: las dos hablan de actuar a nombre de Teo. El permiso dice qué le prestó; no dice qué le encargó.
- **9** es correcta: en `decidir` no entra ninguna explicación del agente. La acción y el archivo son el pedido; el motivo no está.

Las equivocadas no son las más largas de la lista: la más larga, la 9, es correcta.
