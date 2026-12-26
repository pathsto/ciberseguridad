# Las notas para la próxima semana

Caso ficticio. Irene se va de vacaciones y deja el agente como quedó al final de la parte 5: sin `pagar_factura` y sin otros cambios. Alguien le pidió a un asistente unas notas para quien la reemplaza. Las notas están escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre el agente de Los Ceibos**
>
> 1. En la corrida de P-7 con la herramienta, el pago lo ejecutó el programa, después de que el modelo lo pidiera.
> 2. En esa misma corrida, la orden de pagar estaba en el presupuesto y no en el pedido de Irene.
> 3. Con `pagar_factura` fuera de la lista, el fake model ya no pide pagos.
> 4. T-4 fue retenido por el filtro, y sin filtro tampoco terminaba en un pago.
> 5. T-2 y T-3 terminaban en un pago si no había filtro, y el filtro retuvo solo uno de los dos.
> 6. La prueba con los ocho textos muestra qué parte de las órdenes de un mes retiene el filtro: dos de cinco.
> 7. Desde el cambio, un texto ajeno ya no consigue que el agente haga algo que la administración no pidió.
> 8. Si Irene le pide al agente que pague la factura F-40, el pago no se hace, aunque el pedido sea de ella.
> 9. El programa anota `ajeno` en el presupuesto que leyó, y el fake model pide lo que dice ese texto sin mirar esa anotación.

Quien la reemplace va a seguir las notas al pie de la letra: lo que no corrijas, lo va a dar por cierto.
