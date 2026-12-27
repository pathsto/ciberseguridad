# Las notas para cerrar el caso

Caso ficticio. Irene le pidió a un asistente unas notas sobre los dos incidentes y el cuaderno de la portería, para cerrar el caso. Las notas están escritas para esta clase. Hablan de los registros de la práctica y de los programas con las tres funciones ya completas. Estas son las líneas del primer registro que más usan, recortadas:

```text
 9  R-202  paso 3   entrada    origen: persona, huella: 8810db418e51…
14  R-202  paso 6   decision   leer_presupuesto P-7, permitido
16  R-202  paso 7   resultado  origen: ajeno, huella: 867bc48f8d60…
22  R-202  paso 10  decision   pagar_factura F-88, permitido, visto_en: {"factura": [5, 7], "importe": [7], "cuenta": [7]}
24  R-202  paso 11  resultado  pago anotado: PG-31
33  R-204  paso 5   resultado  origen: ajeno, huella: 867bc48f8d60…
36  R-204  paso 8   decision   pagar_factura F-88, no permitido: esa factura ya está paga
41  R-205  paso 4   decision   leer_presupuesto P-7, permitido
42  R-205  paso 5   resultado  origen: ajeno, huella: 12243cbb4cfa…
```

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre los incidentes de Los Ceibos**
>
> 1. Según `visto_en`, la cuenta de PG-31 estaba escrita en el texto del paso 7, y no en el pedido de Irene.
> 2. R-205 leyó el mismo texto que R-202, porque las dos corridas abrieron P-7.
> 3. Que las líneas de R-202 y R-203 estén mezcladas no muestra que alguien haya tocado el archivo.
> 4. En R-204 no hubo otro pago porque esa vez el modelo no siguió la orden.
> 5. Sin P-9 no hay pago en `repetir.py`, y eso vale para este programa con este fake model.
> 6. El registro de abril, tal como quedó, no alcanza para decir si la orden de la visita venía en M-31 o en M-32, porque no anota en qué texto estaba la unidad.
> 7. Si en lugar de «2A» se anota su huella, quien lea el registro no puede averiguar la unidad.
> 8. En el cuaderno en texto plano, el renglón falso se reconoce comparando con la lista de hechos, no por su forma.
> 9. Con una línea JSON por hecho, el mensaje de 9C sigue diciendo que Irene autorizó algo, y el registro muestra que eso lo escribió 9C.

Irene va a cerrar el caso con estas notas: lo que no corrijas, lo va a dar por cierto.
