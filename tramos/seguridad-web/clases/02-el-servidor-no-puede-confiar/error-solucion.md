# Solución: las notas sobre el arreglo

Las equivocadas son la **2**, la **7** y la **9**.

## Las tres equivocadas

**2. Sacar el campo de la página no impide que llegue.** El pedido es una lista de nombres y textos, y quien lo arma puede agregar `costo=1` aunque ninguna página lo tenga. **Evidencia:** en `explorar.py` se manda lo que uno quiera sin abrir el formulario. **Prueba mínima:** sin el campo en `nueva.html`, mandar `{**VALIDO, "costo": "1"}` a la aplicación sin reglas: se guarda `1`. A la arreglada: se guarda `30000`. La diferencia está en el servidor. **Qué hacía falta para darse cuenta:** preguntarse quién aplica ese límite. Sacar el campo está bien, porque ya no sirve para nada; lo equivocado es atribuirle la defensa.

**7. Un dato válido también se puede leer como una orden.** `D'Ávila` cumple las reglas y corta la consulta en el apóstrofo. **Evidencia:** el punto 1 de `validar_no_alcanza.py`, `near "Ávila": syntax error`. **Prueba mínima:** buscar `D'Ávila` con el texto pegado y con un parámetro. La primera da un error; la segunda encuentra la fila. **Qué hacía falta:** separar «sirve como apellido» de «no puede cambiar la consulta». La validación contesta lo primero.

**9. Si pasa sin la regla, no mira la regla.** La aplicación sin reglas guarda un apellido vacío. Una prueba que espera que no se guarde tendría que fallar ahí. Si pasa, algo está mal en la prueba: puede ser que el pedido no llegue, que cambie otro campo o que no mire la base. **Evidencia:** la propia nota, junto con lo que hace esa aplicación. **Prueba mínima:** mandar a la aplicación sin reglas el mismo envío de la prueba y mirar la base; después, corregir la prueba hasta verla fallar por la fila de más. **Qué hacía falta:** tomar «pasa en las dos» como una señal de alarma y no como una confirmación.

## Las correctas que se les parecen

- **1** y **3** ponen la decisión en el servidor. La 3 describe lo que la 2 le atribuye a la página.
- **4** también habla de una prueba que pasa en las dos versiones. La diferencia es qué espera: el envío válido tiene que entrar siempre, y la nota dice que no cuida ninguna regla.
- **5** es correcta: `date.fromisoformat` lanza `ValueError` con un día que no existe.
- **6** es correcta, y no promete de más. El borde de arriba se prueba con 90 y con 91 días.
- **8** es correcta: los dos motivos dan el mismo código. El mensaje podría distinguirlos, y la nota habla del código solo. Es mejor mandar un cambio por vez.
