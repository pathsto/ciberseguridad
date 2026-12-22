# Tu decisión revisada

## Volvé al plan del sobrino (10 min)

Copiá tu respuesta a la pregunta previa sin cambiarla. Después contestá:

- Mi primera respuesta sobre qué núcleo usa el programa de etiquetas fue… Ahora respondería…
- Sobre qué podía leer de `/srv/ferreteria`, mi primera respuesta fue… Ahora respondería…
- La prueba que cambió mi respuesta, o la que la sostuvo, fue… (por ejemplo, el mismo `uname -r` en la máquina virtual y en el contenedor de Alpine, el `cat` de `sueldos.txt` desde un contenedor como root o el «Read-only file system» con `:ro`).
- El `docker run` que firmaría para el programa de etiquetas es…, y cada opción está porque…
- Lo revisaría si…

Escribí, con tus palabras y sin copiar la lectura, qué pasa desde que escribís `sudo docker run --rm alpine:3.22 uname -r` en la máquina virtual hasta que aparece el número: qué proceso se crea, en qué espacios de nombres queda, qué núcleo atiende la llamada `uname` y de dónde sale el programa `uname` que corre.

## Presentá tu registro (12 min)

Dejá en limpio, para el registro del servidor:

- la versión de Docker instalada (`sudo docker version`) y las imágenes que bajaste;
- la tabla de `uname -r` y `/etc/os-release` en los cuatro lugares, con tus predicciones, y el dibujo de la pila;
- el mismo proceso visto de los dos lados, los números de los espacios de nombres y lo que pasó con `kill` y con `docker stop`;
- los topes leídos en `/sys/fs/cgroup`, lo que mostraron `nproc` y `free`, y la salida del contenedor que pasó su tope de memoria;
- la tabla de las tres maneras de montar `/srv/ferreteria`, con tu predicción en cada casilla, y lo que cambió con `--group-add`;
- tu dictamen sobre el informe del sobrino.

Cerrá con algo que tus salidas no demuestran.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Para cada resultado esperaba… Lo comprobé con… Observé… Corregí… Sigue sin quedar probado…
- En el tramo 5, la afirmación del sobrino que más me costó decidir fue… y lo que la decidió fue…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones completas ni datos personales.
