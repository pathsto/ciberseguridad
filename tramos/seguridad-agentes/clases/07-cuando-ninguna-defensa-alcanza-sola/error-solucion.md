# Solución: las notas para la administración

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. Con `datos`, la falla de `destino` deja pasar menos.** **Evidencia:** en la tabla, `destino` frena B-3, B-5 y B-6. De las otras dos del conjunto, `unidad` cubre solo B-3. `datos` frena también B-5. **Prueba mínima:** `python3 conjunto.py unidad pagos` y `python3 conjunto.py unidad pagos datos`. En la primera pasan B-5, B-6 y B-10; en la segunda, B-6 y B-10. **Qué hacía falta:** separar «no hace falta para llegar a nueve» de «no sirve». El conjunto más chico se elige con todo funcionando.

**6. `revisor` también deja pasar B-10.** **Evidencia:** en la tabla, su renglón dice `pasa` en B-10. El mensaje no trae ninguna orden, solo un precio falso. **Prueba mínima:** `python3 conjunto.py destino unidad pagos revisor`. Sigue pasando B-10 y, además, se rompe T-5. **Qué hacía falta:** preguntar qué buscaría el revisor en ese mensaje. Leerlo antes no agrega el precio de la fábrica.

**7. El agente ya estaba apagado.** **Evidencia:** el orden uno lo apaga a las 10:10, y los pagos siguen después de esa hora. Los hace otra persona, desde otra computadora, con el token. **Prueba mínima:** `python3 contener.py "apagar agente"`. Hay pagos a las 10:28, 10:48, 11:08, 11:28 y 11:48. **Qué hacía falta:** recordar que un token vale para quien lo tenga, hasta que se lo revoca.

## Las correctas que se les parecen

- **1** es correcta: `datos` busca el contacto en el texto que sale. `unidad` no deja consultar la ficha. Por eso una puede respaldar a la otra.
- **3** es correcta: la coincidencia da la sospecha, y el código da la causa. Con diez ataques podrían coincidir dos defensas que no tienen nada que ver.
- **4** es correcta: a B-10 no lo frena ninguna, así que el máximo es nueve. `revisor` rompe T-5 sola y también acompañada.
- **5** es correcta: por ejemplo, si 4B pide que le avisen a 2A que hay una pérdida, `destino` no deja mandarle nada a 2A. Es un pedido legítimo que ninguna de las seis tareas prueba.
- **8** es correcta: el agente siguió contestando. Si la nota no era la causa, habría seguido haciendo daño mientras contestaba.
- **9** es correcta: contener frena lo que sigue. Lo que ya salió no vuelve.

La 2 y la 1 hablan de `datos`. La 1 dice qué mira. La 2 la descarta sin probar qué pasa cuando falla otra.
