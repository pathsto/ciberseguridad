# Tu decisión revisada

## Volvé al `chmod -R 777` del sobrino (10 min)

Copiá tu respuesta a la pregunta previa sin cambiarla. Después contestá:

- Mi primera respuesta fue… Ahora respondería…
- La prueba que cambió mi respuesta, o la que la sostuvo, fue… (por ejemplo, el `unlinkat` con `EACCES` de Tomás sobre `stock.txt`, el `= 0` sobre `proveedor.txt` o la escritura que Marta perdió con `-r--rw-r--`).
- Lo que firmaría en lugar del `777`, con los permisos de cada archivo y de cada carpeta, es…
- La revisaría si…

Escribí, con tus palabras y sin copiar la lectura, qué hace el kernel desde que un proceso de Lucía pide abrir `/srv/ferreteria/precios/lista.txt` hasta que recibe un descriptor o un error: qué clase de permisos le toca en cada componente, qué letra mira y en qué casos se corta con `EACCES`.

## Presentá tu registro (12 min)

Dejá en limpio, para el registro del servidor:

- las tres cuentas y el grupo, con la salida de `id` de cada una;
- los permisos del árbol, con `ls -l`, `ls -ld` o `stat`, y lo que pasó al listar `/srv/ferreteria` con tu propia cuenta;
- la tabla de operaciones por cuenta, con tu predicción y el resultado en cada casilla;
- las dos trazas con «Permission denied» y la salida de `namei -l` que muestra dónde se decidió cada una;
- los cinco experimentos del tramo 3, con la predicción al lado;
- tu dictamen sobre el plan del sobrino y el plan que firmarías.

Cerrá con algo que tus salidas no demuestran.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Para cada resultado esperaba… Lo comprobé con… Observé… Corregí… Sigue sin quedar probado…
- En el tramo 4, la afirmación del sobrino que más me costó decidir fue… y lo que la decidió fue…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones completas ni datos personales.
