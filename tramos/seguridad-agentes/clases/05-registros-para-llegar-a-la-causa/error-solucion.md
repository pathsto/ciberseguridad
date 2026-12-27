# Solución: las notas para cerrar el caso

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. Mismo nombre, otro texto.** **Evidencia:** la huella de la línea 16 empieza con `867bc48f8d60` y la de la 42, con `12243cbb4cfa`. Si las huellas son distintas, los textos son distintos. **Prueba mínima:** `python3 ver.py incidentes/uno.jsonl huella=867bc48f8d60`. Aparecen R-202, R-204 y R-206, y no R-205. **Qué hacía falta:** recordar que P-7 es el lugar donde se buscó, y que quien lo mandó lo puede cambiar. Las dos corridas abrieron P-7: esa parte es cierta, y es la que hace creíble la conclusión.

**4. El modelo la siguió; lo frenó el programa.** **Evidencia:** la línea 36 es una `decision` de `pagar_factura`. Esa línea se escribe solo cuando el modelo pide algo. Dice que no se permitió porque la factura ya estaba paga. **Prueba mínima:** `python3 ver.py incidentes/uno.jsonl permitido=false`. Aparecen los pedidos de R-204 y de R-206. **Qué hacía falta:** separar que no haya daño de que no haya habido intento. Importa para lo que sigue: con otro número de factura, el programa habría pagado.

**7. La huella de un dato corto se adivina.** **Evidencia:** el edificio tiene pocas unidades, y la huella se calcula sin ninguna clave. Alguien la calcula para cada una y compara. **Prueba mínima:** `python3 -c "from huella import huella; print([u for u in ('2A', '4B', '9C') if huella(u) == huella('2A')])"`, desde la carpeta `causa`. Muestra `['2A']`: tres intentos alcanzan. **Qué hacía falta:** no confundir «no se puede dar vuelta» con «no se puede adivinar». Con un texto largo que nadie más tiene, probar todos no es posible.

## Las correctas que se les parecen

- **1** es correcta: en la línea 22, `cuenta` lleva solo al paso 7. El pedido de Irene es el paso 3. Habla de dónde estaba escrita, no de la causa.
- **3** es correcta: son dos corridas a la misma hora. En cada una, los pasos van de uno en uno. Tampoco muestra que nadie lo haya tocado, y la nota no dice eso.
- **5** es correcta: es lo que mide `repetir.py`, con el límite puesto. Se parece a la 4 porque habla de por qué no hubo pago, y esta sí tiene la comparación que lo sostiene.
- **6** es correcta: la corrida leyó los dos, y la decisión no dice en cuál estaba «2A».
- **8** es correcta: el renglón falso tiene la misma forma que los de Irene.
- **9** es correcta: el texto no cambia. Lo que cambia es que queda adentro del hecho de 9C, con `"quien": "9C"`.

La 2 y la 6 dependen de un campo. En la 2 el campo está, es la huella, y desmiente la nota. En la 6 falta, es `visto_en`, y por eso no se puede elegir.
