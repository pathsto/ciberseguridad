# Cambiar de versión con un motivo

## Lo fijado envejece

Una lista fijada no cambia sola. Esa es la ventaja, y también el costo: los arreglos que publica cada proyecto tampoco llegan solos. Actualizar pasa a ser una decisión tuya, con una fecha y un motivo.

Las **notas de cambios** (*changelog*, *changes* o *release notes*) dicen qué trae cada versión. Son largas y hablan de cosas que tu programa no usa. Para cada línea, tres preguntas:

1. **¿Usamos eso?** Buscalo en el código: una función, una opción, un tipo de dato.
2. **¿Qué pedido o qué dato lo muestra?** Si no podés nombrar uno, todavía no entendiste la línea.
3. **¿Alguna prueba lo mira?** Si no, el cambio puede pasar sin que nada avise.

El número no contesta esas preguntas. Muchos proyectos cambian solo la última cifra cuando corrigen errores, y una corrección también cambia lo que el programa contesta. Además, puede sacar algo que usabas sin saberlo.

## Un ejemplo

Caso ficticio. Un vivero tiene una aplicación en Flask con una ruta, `/plantas/<int:numero>`. Piensa pasar Werkzeug, el paquete que recibe los pedidos HTTP para Flask, de 3.1.8 a 3.1.9. En las notas hay una línea sobre el conversor `int`: devuelve 404 en vez de 500 cuando el valor es más largo que un máximo de Python, que de fábrica son 4300 cifras.

- ¿Lo usa? Sí: `<int:numero>` es ese conversor.
- ¿Qué pedido lo muestra? `/plantas/` seguido de 5000 cifras. Antes, 500: el servidor falló. Después, 404: esa planta no existe.
- ¿Lo mira una prueba? Ninguna. Si le importa, puede escribirla.

Es una mejora, y no obliga a tocar nada. Otra línea de las mismas notas habla de cómo se lee *basic auth*, una manera de mandar usuario y contraseña en cada pedido. El vivero no la usa: esa línea no lo alcanza.

## El orden

1. **Una rama.** `git switch -c actualizar` crea una línea aparte. Si sale mal, `main` sigue como estaba.
2. **Un entorno nuevo.** El viejo queda intacto, para comparar.
3. **Las pruebas, antes de tocar el código.** Lo que falle es el efecto de la actualización y de nada más.
4. **La decisión**, si algo falló: adaptar el código, quedarse por ahora en la versión vieja y anotar por qué, o cambiar lo prometido. Cambiar la prueba para que pase es lo último, y solo si la promesa cambió de verdad.
5. **Un commit** con las versiones, los hashes y el código que esa actualización obligó a tocar. Un commit guarda un estado de los archivos con su motivo: si mañana hay que volver atrás, vuelve todo junto. Lo demás va en otro.

## Git no cambia el entorno

Los paquetes no están en Git: están en la carpeta del entorno. Al cambiar de rama o deshacer un commit, vuelve el **archivo** `requirements.txt`. Lo instalado sigue igual hasta que se instala de nuevo. Puede quedar una mezcla que nadie probó: el código viejo con los paquetes nuevos. Por eso el entorno se vuelve a armar desde la lista, y `pip freeze`, que muestra lo instalado con sus versiones, sirve para comparar.

## Para decidir sin ayuda

Caso ficticio: una radio comunitaria tiene su lista fijada, con hashes. Decidí qué hacer y qué mirarías. La lectura no lo resuelve.

- Pasan todas las pruebas con la versión nueva de una biblioteca de fechas. Las notas dicen que cambió el formato en que escribe el mes. Ninguna prueba mira una fecha.
- El commit de la actualización trae también un color nuevo para la página.
- Una línea de las notas dice «mejora el rendimiento». Quien actualiza la anota como motivo.

## Para llevarte

- Pedís un paquete y llegan varios. Fijar uno no fija los demás.
- `==` elige la versión; el hash reconoce el archivo; la carpeta evita depender de la conexión. Ninguno dice que el paquete sea bueno.
- Una lista vale cuando se instaló en un entorno vacío.
- Se actualiza con un motivo: notas leídas, pedido que lo muestra, pruebas y un solo commit.

> **Fuente:** las líneas de Werkzeug 3.1.9, traducidas y resumidas de [Changes](https://werkzeug.palletsprojects.com/en/stable/changes/), de Pallets, [BSD-3-Clause](https://github.com/pallets/werkzeug/blob/main/LICENSE.txt). El máximo de 4300 cifras, de [Integer string conversion length limitation](https://docs.python.org/3/builtins/stdtypes.html#integer-string-conversion-length-limitation), de Python Software Foundation, que solo se enlaza. `git switch` y los commits de un solo motivo, de la clase 3. El caso, las tres preguntas y el orden son propios. El 500 y el 404 se comprobaron en la prueba del laboratorio.
