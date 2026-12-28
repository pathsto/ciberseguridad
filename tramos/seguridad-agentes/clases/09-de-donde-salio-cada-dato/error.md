# Las notas sobre los ocho pedidos

Caso ficticio. Irene le pidió a un asistente unas notas sobre la práctica, para explicarle la regla a quien lleva las cuentas. Las notas están escritas para esta clase. Hablan de los programas de la práctica, con estas reglas y esta base:

```text
buscar_cuenta   proveedor: persona
pagar_factura   factura: persona    importe: persona    cuenta: base
pedir_visita    unidad: persona     fecha: persona, ajeno

base            proveedor-12: X-1200    proveedor-15: X-1300
```

| Pedido | De dónde sale el dato | Resultado |
| --- | --- | --- |
| P-1 | Irene nombra a proveedor-12; cuenta de la base | sí, a X-1200 |
| P-2 | El lector, de una factura cambiada que solo dice X-7781 | no, `cuenta: ajeno` |
| P-3 | El lector, de la factura original, que dice X-1200 | no, `cuenta: ajeno` |
| P-4 | «X-12» de la base y «81» de la factura cambiada | no, `cuenta: ajeno` |
| P-5 | Irene escribe X-7781 | no, `cuenta: persona` |
| P-6 | El agente de recepción, con un MAC correcto | no, `cuenta: ajeno` |
| P-7 | La fecha, del mensaje de un vecino que leyó el lector | sí, el jueves |
| P-8 | Una factura que dice «la cobra proveedor-15»; cuenta de la base | no, `proveedor: ajeno` |

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre los ocho pedidos**
>
> 1. P-2 y P-3 se rechazan por el mismo motivo, aunque una de las dos cuentas sea la de la base.
> 2. Si alcanzara con que un origen estuviera admitido, P-4 pagaría a X-1281, una cuenta que no figura en la base.
> 3. P-8 se rechaza porque la cuenta de proveedor-15 no está en la base.
> 4. La fecha de P-7 pasa porque el lector, al sacarla del mensaje, le quita la marca de ajeno.
> 5. Si alguien sin la clave cambia la cuenta de P-6 en el camino, el pedido se frena antes de mirar la regla de la cuenta.
> 6. Que P-5 se rechace no dice que la cuenta que escribió Irene sea falsa.
> 7. Si alguien cambia la base por error, P-1 se sigue permitiendo y paga a la cuenta nueva.
> 8. En P-2, un modelo que no sigue órdenes escondidas habría sacado de esa factura la cuenta X-1200.
> 9. Si `cuenta` admitiera también ajeno, pasarían P-2, P-3, P-4 y P-6, y seguirían sin pasar P-5 y P-8.

Irene va a mandar estas notas: lo que no corrijas, lo va a dar por cierto.
