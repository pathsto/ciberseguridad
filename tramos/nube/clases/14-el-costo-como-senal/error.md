# Las notas de la pista de hielo

Caso ficticio. Una pista de patinaje sobre hielo tiene en la nube su venta de entradas y sus archivos. Le pidieron a un asistente unas notas sobre los gastos de los últimos veinte días. Las notas están escritas para esta clase. **Tres de las nueve afirmaciones están equivocadas.**

**La ficha.** Hoy es el día 20.

> - **F1.** La regla: por cada servicio se compara el gasto del día con la mediana de los siete días anteriores, y avisa si la pasa por más de 6 créditos. Un día sin renglón cuenta 0. El gasto de cada día llega al día siguiente a las 14:00.
> - **F2.** `almacenamiento`, días 1 a 7: 8, 9, 8, 30, 8, 9, 8.
> - **F3.** `maquinas`: 20 créditos cada día, del 1 al 9. Desde el día 10, 28 cada día, hasta hoy. Todo está en una sola región, y nadie usa etiquetas.
> - **F4.** El registro de cambios se escribe a mano. Tiene un solo renglón: «Día 10. Prendo una máquina más para vender entradas. Cuesta 8 créditos por día».
> - **F5.** `base-datos`: ningún renglón hasta el día 15. Desde el día 16, 7 créditos cada día.
> - **F6.** Hay un presupuesto de 1.500 créditos por mes, de solo avisos.
> - **F7.** Bajar 1 GB cuesta 0,1 crédito. La lista de socios pesa 0,2 GB.

> **Notas sobre la pista**
>
> 1. La mediana de `almacenamiento` en los días 1 a 7 es 8, aunque un día costó 30.
> 2. El día 14 `maquinas` ya no avisa: su gasto volvió a lo de antes.
> 3. La suba de `maquinas` se puede cerrar con F4: dice qué se hizo, coincide el día, y 8 es lo que subió.
> 4. El primer aviso de `maquinas` no pudo llegar antes del día 11 a las 14:00.
> 5. El día 16 `base-datos` no avisa, porque no hay gastos anteriores con qué comparar.
> 6. Que el registro no nombre `base-datos` no prueba que la haya creado alguien de afuera.
> 7. Si el gasto del mes llega a 1.500 créditos, las máquinas se apagan hasta el mes siguiente.
> 8. Alguien podría haber bajado la lista de socios sin que sonara ningún aviso.
> 9. Un tope de llamadas adentro de un programa lo corta sin esperar a que llegue el gasto.

Para cada una que marques como equivocada, escribí **el dato que la refuta** (una línea de la ficha o una idea de la clase) y **la prueba mínima** que lo mostraría, con una cuenta o con los programas de la clase. Para las otras, escribí qué las sostiene. No hace falta correr nada.
