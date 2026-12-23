# Tu decisión revisada

## Volvé a la copia que no ocupaba lugar (10 min)

Copiá tu respuesta a la pregunta previa sin cambiarla. Después contestá:

- Mi primera respuesta fue… Ahora respondería…
- La prueba que cambió mi respuesta, o la que la sostuvo, fue… (por ejemplo, el mismo número de inode en `stock.txt` y `respaldo.txt`, el número de enlaces que bajó de 2 a 1 o el `unlinkat` de la traza de `rm`).
- La revisaría si…

Escribí, con tus palabras y sin copiar la lectura, qué pasa desde que un programa pide abrir `pedidos/../stock.txt` hasta que recibe un descriptor: dónde arranca la búsqueda, qué se busca en cada directorio y en qué casos falla con `ENOENT` o con `ENOTDIR`.

## Presentá tu registro (12 min)

Dejá en limpio, para el registro del servidor:

- el sistema de archivos de tu máquina virtual, según `df -T /`;
- las salidas de `ls -ai` y `stat` de tu árbol, con tu predicción al lado de cada número y las flechas entre los números que se repiten;
- tu ruta resuelta a mano, paso por paso, y las trazas de los tres errores;
- las salidas de `ln`, `rm` y `mv` sobre `stock.txt`, y las del enlace colgado;
- la cuenta de enlaces de `pedidos` y de `ferreteria` con la fórmula y lo que dio `stat`;
- las tres mediciones de `df` del archivo borrado y abierto, con la línea de `/proc/<PID>/fd` y la de `stat -L`.

Cerrá con algo que tus salidas no demuestran.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Para cada resultado esperaba… Lo comprobé con… Observé… Corregí… Sigue sin quedar probado…
- En el tramo 4, la afirmación de Tomás que más me costó decidir fue… y lo que la decidió fue…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones completas ni datos personales.
