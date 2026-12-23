# Referencia del turno ficticio

**Primer sobre.** Yo demoraría la copia M y pediría identidad y delegación de lectura. El número por sí solo también podría conocerse por el retiro. En N pediría el tratamiento de la dedicatoria al componer el párrafo, no una muestra impresa. En P pediría cómo recibe la base el nombre de la colección, no qué nombres admite el catálogo. Ninguno de los tres papeles iniciales me alcanzaría para aprobar el uso correspondiente. Es defendible otro orden de prioridades si explicás el daño y tu supuesto.

**Segundo sobre.**

- M. No enviar a Teo. A identifica a la persona, pero solo autoriza «retirar el pedido 81». No demuestra que haya recibido una copia anterior ni cómo supo el número. El retiro de Teo sigue autorizado a las 17:00 en punto; después, no.
- N. Esperar. C habla del viaje y del guardado; D, de una impresora. Ninguna describe la composición de la página.
- P. Aceptar ese punto del diseño desde B. El trabajo está fijado y el nombre va «por separado, como parámetro». Es la separación buscada ante SQL injection. No prueba qué se ejecutó ni qué permisos tienen otros informes.

**Ronda impresa.** La autorización es para leer, no una prueba de que alguien haya leído.

| Fila | Decisión y motivo | Cambio que invierte el resultado |
| --- | --- | --- |
| 1 | Sí. Las 13 todavía están incluidas. | Solicitar a las 14. |
| 2 | Sí. Luz hizo la compra; no necesita la delegación para leer. | Cambiar a otra persona como compradora sin cambiar la delegación. |
| 3 | No. Las 16 quedan fuera. | Extender hasta las 16. |
| 4 | No. El 82 no es el 28. | Delegar sobre el 28. |
| 5 | No. Retirar no es leer. | Delegar lectura. |
| 6 | Sí. Coinciden acción, recibo y vigencia. | Cambiar el recibo delegado. |

**Ronda local.** Hay una fila por motivo: compra propia, lectura vigente antes del límite, lectura justo al límite, vencimiento, recibo distinto y acción distinta. El orden y los datos cambian con el número de ronda. Rehacé primero la comparación de identidad con quien compró. Si no coincide, exigí juntas las otras tres condiciones. No traslades las letras de la tabla impresa.

**Los dos encargos.**

- Colección. En el dibujo hay tres apóstrofos. Si contás el primero como apertura y el siguiente como cierre, terminás en la D, antes de Ávila. Así lo leyó SQLite en la consulta concatenada: después del texto `'D'` encontró `Ávila` fuera de lugar y la rechazó sin contar nada. Es el problema de mezclar marcas y datos. Con otro valor, el texto pegado podría ser una consulta válida que pida otra cosa: un error no es la única consecuencia posible, ni la peor. En la consulta parametrizada hay un único lugar marcado con `?`. El nombre completo ocupa ese lugar y coincide con dos filas. El catálogo sigue con tres filas. Esto no prueba cómo consulta la tienda ni quién puede ver el resultado.
- Nota. En el texto preparado para HTML, `&` pasa a `&amp;` y `<` a `&lt;`. La frase sigue diciendo que quedan menos de veinte. Cambia la representación para que los signos pertenezcan al texto del párrafo. No observamos un navegador ni acreditamos que la tienda aplique esa medida. Tampoco demostramos que haya ocurrido XSS.

**Criterio de revisión.** Para cada comparación buscá una predicción previa, una diferencia que puedas señalar en la salida y una conclusión con su límite. Si solo anotaste el total o copiaste los caracteres, falta explicar qué decide la base o qué recibirá el navegador. Si tu predicción no coincidió, conservá las dos versiones y marcá el dato que te hizo cambiar.

**Tercer sobre.**

- N. E sí documenta codificación para texto HTML en el párrafo: ahora aceptaría ese punto del diseño para prevenir XSS. No sé qué ocurrió en una visita concreta ni cómo se trataría la nota en otro contexto.

**Mi prioridad después de E.** Si la llamada sigue pendiente y la copia contiene datos privados, resolvería M primero para evitar una divulgación inmediata. Informaría que el retiro sigue habilitado según A, sin agregar datos del recibo. Después pediría constancias de que los diseños N y P se aplicaron. La urgencia del envío es mi supuesto, no una medida de frecuencia.
