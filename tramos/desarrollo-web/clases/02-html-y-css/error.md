# Las notas para la próxima página

Caso ficticio. Alguien dejó estas notas para quien escriba la próxima página de la cooperativa. Hablan de los archivos de esta clase: `revisar.py` completo, como en la parte 3, y las pruebas de la parte 4. **Tres de las nueve notas están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para la próxima página**
>
> 1. Si comento el `<link>` y la tabla y los encabezados se siguen reconociendo, esa información está en el HTML y no en la hoja de estilos.
> 2. Cuando `revisar.py` dice «0 sin etiqueta», al tocar cada etiqueta se activa el campo que ella nombra.
> 3. `revisar.py` puede marcar como faltante una etiqueta que está bien: le pasa con un campo escrito adentro de su `<label>`, sin `for`.
> 4. Un `<div>` pintado como botón, sin nada más, no recibe el foco al recorrer la página con `Tab`; un `<button>` sí.
> 5. Agregarle una `class` a una celda cambia el archivo HTML y no cambia qué es esa celda para un programa que lee la tabla.
> 6. Si la página entra y se lee bien al angostar la ventana de la computadora a 320, en un teléfono de ese ancho se va a leer igual de bien, esté o no el `<meta name="viewport">`.
> 7. `:focus { outline: none; }` saca solo un adorno: con `Tab` se llega a los mismos elementos, así que la prueba del teclado sigue pasando.
> 8. Los arreglos cerrados se pueden pintar de gris, porque la columna Estado ya lo dice con una palabra y el color no es la única señal.
> 9. Que el navegador no deje enviar el título vacío es una ayuda para quien completa el formulario; el servidor igual tiene que revisar lo que le llega, porque no todo pasa por esa página.

Con estas notas, alguien va a dar por buena una página sin volver a probarla.
