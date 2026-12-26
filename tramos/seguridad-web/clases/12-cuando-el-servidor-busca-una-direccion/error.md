# Las notas para la próxima función

Caso ficticio. Alguien arregló las dos funciones del taller, como en la práctica: lista de proveedores para las fichas, y para el agente, direcciones revisadas, conexión a la que se revisó, sin redirecciones y con topes. Después dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué mandarías o correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. La lista compara el nombre entero. `fichas.repuestos.example.otro.example` empieza igual que el del proveedor y queda afuera, porque es otro nombre.
> 2. En el Python que usamos, `is_global` da verdadero para `224.0.0.1`. Por eso `es_publica` pregunta también por multicast.
> 3. `traer_ficha` podría volver a usar `red.abrir`: con el nombre ya en la lista, el pedido no puede terminar en otro lado.
> 4. El enlace a `cambia.example` no se rechaza: trae la página. No es un olvido, porque el servidor se conectó a la dirección que había revisado.
> 5. Con `mixto.example` el agente no se conecta a nada. Alcanza con que una de sus direcciones sea interna para rechazar el nombre, aunque la primera sea pública.
> 6. La cuenta con `red.reloj()` se puede borrar: `conectar` ya recibe 10 segundos, y con eso `lenta.example` se corta igual.
> 7. El agente no puede usar la lista de proveedores, porque tiene que abrir páginas que nadie anotó. Comparte con las fichas las demás reglas.
> 8. Si el router del taller no deja que el servidor llegue a la red interna, el enlace B queda frenado aunque nuestra revisión falle.
> 9. Con el enlace J, el servidor todavía se conecta una vez, al proveedor. Lo que ya no hace es ir adonde lo manda la respuesta.

Con estas notas, otra persona va a escribir una función que avisa a un sitio que elige cada cliente cuando su reparación está lista.
