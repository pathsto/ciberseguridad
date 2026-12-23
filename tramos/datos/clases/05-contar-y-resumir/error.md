# Las notas de Delfina

Caso ficticio. Delfina empezó a sacar resúmenes de las tablas `visitas` y `repuestos` de las lecturas, y dejó estas notas para el resto del taller. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una consulta corta, con lo que esperás que dé. Para las correctas, escribí qué la sostiene. Las dos tablas están en `trabajo/taller.db`.

> **Notas para sacar resúmenes**
>
> 1. En un resumen de visitas por torre, sin `WHERE` ni `HAVING`, las cuentas tienen que sumar 8.
> 2. En ese mismo resumen, una torre del taller que no tuvo visitas sale con un 0.
> 3. `GROUP BY relojero` junta en un grupo las dos visitas sin nombre, aunque pueda haber ido una persona distinta a cada una.
> 4. Para ver las torres que sumaron más de 100 minutos, en la consulta que agrupa por torre la condición va en `HAVING` y no en `WHERE`, porque habla del grupo.
> 5. `COUNT(relojero)` dice cuántas personas distintas hicieron visitas.
> 6. Para que las visitas de menos de 40 minutos no entren en la suma, la condición va en `WHERE`.
> 7. Al unir `visitas` con `repuestos` usando `JOIN`, los minutos de la visita 1 se suman tres veces y los de la 2, ninguna.
> 8. Si en un resumen por torre se muestra también `relojero`, SQLite pone un valor de alguna de las visitas, sin avisar.
> 9. Si la unión se hace con `LEFT JOIN`, `SUM(DISTINCT minutos)`, sin `GROUP BY`, devuelve el total de minutos trabajados en las ocho visitas.

Quien reciba estas notas va a armar el informe del mes con ellas.
