# Deshacer sin pisar a nadie (8 min)

Ya sabés qué hizo el agente. La tentación es restaurar la copia de ayer y listo. Pero después del agente trabajó gente. **Restaurar todo también borra lo que hizo la gente.** Se deshace efecto por efecto.

Un **efecto** es algo que quedó distinto por un paso: una fila, un correo que salió. Un paso rechazado no tiene efecto. Tampoco uno que puso el valor que ya estaba.

## Cuatro decisiones

| Decisión | Cuándo | Ejemplo |
| --- | --- | --- |
| **Dejar** | Lo pidió alguien y quedó bien, o una persona ya lo corrigió | El horario que la encargada pidió cambiar |
| **Revertir** | Se puede volver a poner como estaba | Un precio, una fila borrada |
| **Compensar** | Lo hecho no se borra, y otra acción lo corrige | Un cobro de más, con una devolución |
| **Sin vuelta** | Ya no se saca de donde llegó. Se avisa y se anota | Un correo con datos de otras personas |

Un correo enviado **nunca se revierte**: nadie lo saca de la casilla de quien lo recibió. A veces un segundo correo corrige lo que decía, y entonces se compensa. A veces ni eso alcanza.

## Tres valores antes de tocar una fila

Para cada fila se comparan tres cosas:

1. qué había **antes**;
2. qué puso **el agente**;
3. qué hay **ahora**.

**Se revierte solo si lo de ahora es lo que puso el agente.** Si es otra cosa, alguien pasó después.

**Caso ficticio.** Un agente cambió los precios de un camping:

| Parcela | Antes | El agente puso | Ahora | Decisión |
| --- | --- | --- | --- | --- |
| A1 | 500 | 50 | 50 | Revertir: vuelve a 500 |
| A2 | 500 | 50 | 650 | Dejar: Hernán ya puso el precio nuevo |
| A3 | 500 | 550 | 550 | Dejar: era el cambio pedido |

En la A2, volver a 500 parece prudente, porque es el valor «de antes». Borraría lo que decidió Hernán.

## Que la orden compruebe sola

Entre que mirás la base y la arreglás, alguien puede corregir otra fila. Por eso la comprobación va **adentro de la orden**. En SQL, el lenguaje de las bases como SQLite:

```sql
UPDATE parcelas SET precio = 500 WHERE nombre = 'A1' AND precio = 50;
```

`UPDATE` cambia, `SET` dice qué valor poner y `WHERE` elige las filas. La última condición es la que cuida: si alguien ya puso otro precio, no hay ninguna fila que cumpla las dos cosas, y la orden no toca nada. SQLite informa cuántas filas tocó. **Cero no es un error:** quiere decir que ahí no está el valor del agente, y hay que mirar qué hay.

Una fila de más se borra, y una que falta se copia de la base de antes:

```sql
DELETE FROM parcelas WHERE nombre = 'A9' AND cambiado_por = 'agente';
INSERT INTO parcelas SELECT * FROM antes.parcelas WHERE nombre = 'A4';
```

`antes.parcelas` es la misma tabla en la copia vieja. Copiar la fila entera conserva todos sus datos, también su número.

Se prueba primero **sobre una copia**, y se mira el resultado. Recién después, sobre la base de verdad.

## Revertir no es completar

Si el agente dejó algo sin hacer, no se lo arregla de paso. Es un pedido pendiente: se anota, y lo decide quien lo pidió.

## Para completar

**Caso ficticio.** El mismo agente del camping hizo tres cosas más:

| Efecto | Ahora | Decisión | Por qué |
| --- | --- | --- | --- |
| Borró la parcela B7 | No está, y nadie la volvió a cargar | Revertir | La fila completa está en la copia |
| Mandó a 30 personas «el sábado abrimos a las 7». Abren a las 9 | Los correos llegaron | Compensar | Otro correo corrige la hora |
| Puso B2 a 50. Antes valía 400 | 400, puesto por Hernán a las 11 | … | … |

Completá la última fila en tu hoja. La respuesta está al final de la solución de la práctica.

> **Fuente:** las cuatro decisiones, la regla de los tres valores y el camping son propios de esta clase. Las órdenes se probaron en SQLite 3.46.1, con una tabla de prueba.
