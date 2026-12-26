# Una entrega ajena de esta misma etapa

**Ayuda permitida:** sin ayuda.

Caso ficticio. Alguien defendió una copia de la web de una ludoteca, que presta juegos de mesa. Esto es **todo lo que se sabe**, y es cierto:

1. La etapa pedía seis defensas comprobadas, de cuatro grupos o más. Comprobada quiere decir que su prueba se vio fallar por el motivo esperado antes del cambio, y pasar después.
2. Se entregó esta tabla. En la fila B, 409 quiere decir «ese pedido ya está aprobado»: la prueba usó el pedido 7, que el equipo había aprobado el día anterior.

   | Fila | Grupo | Antes del cambio | Después |
   | --- | --- | --- | --- |
   | A. Un socio no ve la ficha de otro | Cuentas y permisos | `200 != 403` | Pasa |
   | B. Aprobar un pedido es del equipo | Cuentas y permisos | `409 != 403` | Pasa |
   | C. Se puede buscar un apellido con apóstrofo | Aplicación web | `500 != 200` | Pasa |
   | D. Un comentario se muestra como texto | Aplicación web | El `<b>` del comentario llegó como etiqueta | Pasa |
   | E. La copia trae lo último | Base y copias | `0 != 1`: faltaba el pedido nuevo | Pasa |
   | F. La clave vieja de la web no sirve | Secretos y cifrado | `200 != 303`: la vieja abría la web | Pasa |

3. Las nueve tareas de uso normal se corrieron después del último cambio, y pasaron. Ninguna usa la cuenta de tesorería.
4. Uno de los cambios fue negar toda acción que no figure en la lista de permisos. Nadie entró con la cuenta de tesorería después, ni miró si «ver el balance» está en la lista.
5. La clave vieja está en el primer commit. La nueva está en un archivo que Git nunca siguió, y no aparece en ningún commit.
6. El 12 de junio, con la web abierta, se hizo una copia. Se restauró en una carpeta vacía y se comparó fila por fila con la base de ese momento: coincidió. Es la única copia que se restauró.

La entrega dice esto. **Tres de las nueve frases están equivocadas:** contradicen lo que se sabe, o dan por comprobado algo que nadie comprobó.

> **Resumen de la etapa**
>
> 1. La fila A muestra que, antes del cambio, la cuenta de un socio abría la ficha de otro.
> 2. Tesorería sigue viendo el balance, porque el uso normal pasó entero después de los cambios.
> 3. La clave vieja de la web se puede leer en el historial de Git, y ya no abre nada.
> 4. Hay seis defensas comprobadas, de cuatro grupos distintos.
> 5. La clave nueva de la web no está guardada en Git, ni en el último commit ni en los anteriores.
> 6. La copia del 12 de junio traía las mismas filas que la base en ese momento, aunque la web estuviera abierta.
> 7. Después del último cambio, las nueve tareas de uso normal siguieron saliendo bien.
> 8. En la fila D, la prueba falló antes del cambio por el motivo que se buscaba.
> 9. Con la copia del 12 de junio quedó comprobado que las de julio van a salir completas.

Para cada una, decidí si está bien. Si está equivocada, escribí **el dato que la refuta o que falta**, **la prueba mínima** que lo resolvería, y corregila con el menor cambio posible. Si está bien, anotá qué datos la sostienen.
