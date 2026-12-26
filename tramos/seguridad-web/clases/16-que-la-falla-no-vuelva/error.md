# Las notas de quien cerró el aviso

Caso ficticio. Alguien hizo la práctica hasta el ensayo y dejó estas notas para el equipo. Trabajó con las pruebas de la parte 3 y, en la matriz, el renglón de la factura que se suma en la parte 4: la matriz se compara con la lista de rutas, cada ruta con número se pide con quien puede y con una cuenta ajena, y se mira la base antes y después. El buscador marca las rutas que reciben un parámetro `numero` y no llaman a `buscar_permitida`. Todo corre con un solo comando, a mano. **Tres de las nueve notas están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para el equipo**
>
> 1. El buscador marcó `garantia` y la dejé aceptada, con su motivo. La consulta de esa función pide el número y la cuenta a la vez.
> 2. Para probar las pruebas, saqué `buscar_permitida` de `cancelar`. Fallaron dos: la de la cuenta ajena y la del buscador.
> 3. Después la puse al final de `cancelar`, cuando el cambio ya se guardó. El código siguió siendo 404 y falló la comparación de la base.
> 4. Después de los arreglos, el buscador marca solo `garantia`. Con eso, `exportar` quedó revisada también, sin leerla aparte.
> 5. Si alguien suma una ruta con número y no la anota en la matriz, la prueba falla aunque la ruta esté bien hecha. Lo dejé así a propósito.
> 6. En el renglón de `asignar` puse `None` como cuenta ajena, porque coordinación ve todas. Con esa matriz no se prueba qué pasa si la pide un cliente.
> 7. En la prueba de la cuenta ajena dejé de cargar la foto, para que tarde menos. `fotos.mostrar` sigue dando 404, así que cuida lo mismo que antes.
> 8. En el ensayo, estas pruebas pasaron todas con las cinco fallas puestas. No están mal: miran otra cosa.
> 9. Cada arreglo quedó con su prueba. Si alguien borra una de esas pruebas, el comando falla y nos enteramos.

Con estas notas, el equipo va a decidir qué revisar a mano.
