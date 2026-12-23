# Las notas sobre los cinco lugares

Caso ficticio. Alguien hizo la práctica: arregló los seis textos como pide la parte 4 y escribió seis pruebas con el cliente de prueba de Flask. En su versión, `pagina.js` es el único programa que usa la ruta de los comentarios, y los agrega con `textContent`. Dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué cargarías o correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. Al título le saqué `| safe` y nada más. Jinja vuelve a escaparlo, porque Flask lo hace por su cuenta en las plantillas que terminan en `.html`.
> 2. Un enlace `https` a una página falsa pasa por la lista de esquemas. La lista decide cómo se abre la dirección, no si el sitio es de confianza.
> 3. Con el `pagina.js` viejo cargué el comentario `<script>document.title = 'cambiado'</script>` y la pestaña no cambió. Ese lugar ya era seguro.
> 4. El apellido necesita las dos cosas. Con comillas y sin escape, un apellido que tenga una comilla puede cerrar el atributo antes de tiempo.
> 5. `tojson` escribe `<` como `\u003c`. JavaScript lo lee como `<`, así que la etiqueta muestra el equipo tal como se escribió.
> 6. La ruta de los comentarios manda los textos sin escapar, en JSON. Hay que escaparlos ahí para que se lean bien en la página.
> 7. Al resumen lo escribe nuestro agente, y lo muestro escapado igual que un título. Puede repetir lo que leyó, y eso lo escribió otra persona.
> 8. Las seis pruebas pasan. Con eso queda comprobado que un comentario no puede cambiar el título de la pestaña.
> 9. La lista de esquemas se aplica al mostrar. Por eso también cubre las fotos que se guardaron antes del arreglo.

Con estas notas, otra persona va a sumar un texto nuevo a la página y a decidir qué falta probar.
