# El informe sobre el taller

Caso ficticio. Alguien le pidió a un asistente un informe sobre el taller de reparaciones. El texto está escrito para esta clase. Es ordenado y suena seguro. Habla de la aplicación **como vino**, sin tu arreglo de la parte 6, y de una tabla de requisitos completa: `rutas.py requisitos.txt` no avisa nada y uno de los requisitos dice que solo coordinación puede bajar el listado. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Informe del taller**
>
> 1. `/salud` contesta aunque nadie haya entrado, y su respuesta no nombra personas ni reparaciones.
> 2. Quien repara puede leer una reparación que todavía no tomó nadie.
> 3. A Nico no le aparece el formulario para asignar, y eso es lo que impide que asigne una reparación.
> 4. El agente no abre la base: recibe la reparación que la aplicación buscó con el permiso de quien pidió el resumen.
> 5. Ana no puede llegar al correo de Beto: cuando pide la reparación 2, la aplicación le contesta 404.
> 6. Ese 404 no le dice a Ana si la reparación 2 existe, porque con la 99 recibe lo mismo.
> 7. Los pedidos rechazados también quedan en el registro, con la ruta y la respuesta.
> 8. Como `rutas.py` dice «Completo», la aplicación cumple los requisitos de la tabla.
> 9. La espera después de cinco contraseñas equivocadas cuida la cuenta de Ana, y a la vez le permite a otra persona demorarle el ingreso.

Quien siga con el taller va a decidir qué arreglar con este informe: lo que no corrijas, lo va a dar por cierto.
