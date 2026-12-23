# La explicación del cambio

Caso ficticio. Alguien terminó el programa de los arreglos y dejó esta explicación para quien lo siga. Habla de los archivos de esta clase y del `arreglos.js` de la solución. **Tres de las nueve frases están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Qué hace el programa**
>
> 1. Al elegir «Cerrados», las otras filas se esconden y siguen en la página: con el inspector se pueden leer.
> 2. Con la página recién abierta, elegir «Nuevos» muestra «Ningún arreglo coincide.», y no es una falla: ninguna de las tres filas tiene ese estado.
> 3. La fila agregada vuelve a aparecer después de recargar, porque `filtrar()` se llama también al abrir la página.
> 4. La primera celda dice «sin guardar» porque el número lo tiene que dar quien guarde el arreglo, y todavía no lo guarda nadie.
> 5. `<b>gotera</b>` se ve bien porque `textContent` le saca al título los signos `<` y `>`.
> 6. Si el nombre del evento está mal escrito en `addEventListener`, la consola queda sin errores y el filtro no responde.
> 7. Al enviar, `preventDefault()` frena lo que el navegador haría solo, y por eso se puede agregar la fila sin salir de la página.
> 8. Probamos cinco títulos sin signos y se vieron igual con `innerHTML` y con `textContent`, así que se puede usar cualquiera de los dos.
> 9. El título vacío no se agrega porque el navegador comprueba el `required` antes de que ocurra el `submit`; a un servidor le podría llegar igual.

Con esta explicación, alguien va a cambiar el programa sin volver a probarlo.
