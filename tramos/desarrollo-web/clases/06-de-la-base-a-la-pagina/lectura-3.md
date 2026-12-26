# Crear sin borrar

## Un comando para preparar la base

Las tablas no se crean solas. Lo habitual es dejar los `CREATE TABLE` en un archivo, `esquema.sql`, y sumarle a la aplicación un comando que los corra. Se usa una vez al instalar, desde la terminal:

```sh
python -m flask --app coro crear-base
```

¿Y si alguien lo corre de nuevo? Pasa seguido: quien instala no se acuerda de si ya lo hizo, o un instructivo dice «por las dudas, corré todo otra vez». Lo que ocurra depende de lo que diga el archivo:

| El esquema dice | La segunda vez |
| --- | --- |
| `DROP TABLE IF EXISTS partituras;` y después `CREATE TABLE partituras (…)` | Borra la tabla con todo lo que tenía y crea otra, vacía. No avisa |
| `CREATE TABLE partituras (…)` | Falla: `table partituras already exists`. Lo guardado sigue |
| `CREATE TABLE IF NOT EXISTS partituras (…)` | No hace nada, y no avisa. Lo guardado sigue |

La primera forma aparece en muchos ejemplos, porque mientras se prueba es cómodo volver a cero. Con datos que importan, es el mismo comando que un día los borra.

`IF NOT EXISTS` tampoco es magia. Se fija **solo en el nombre**. Si agregaste una columna en `esquema.sql` y la tabla ya existe, el comando termina bien y la columna no está. Para cambiar una tabla con datos hace falta otra herramienta, una migración, que no es de esta clase.

## Cuándo se ve un cambio

Como la página pregunta en cada pedido, no importa quién guardó el dato. Puede ser otra función, otro programa o alguien desde una consola: al recargar, aparece. Y no hay que reiniciar el servidor.

Hay una condición: que el otro haya **confirmado** (*commit*). Mientras tanto, el cambio existe solo para la conexión que lo hizo. Las demás siguen leyendo lo anterior. Por eso, si «cambié el dato y la página no se entera», hay al menos tres preguntas, en este orden:

1. ¿El cambio se confirmó?
2. ¿Se hizo en el mismo archivo que abre la aplicación?
3. ¿La función lee la base en cada pedido, o guardó las filas en una lista al arrancar?

## Qué prueba un reinicio

Cerrar el servidor y volver a levantarlo tira todo lo que estaba en la memoria. Si después la página muestra lo mismo, los datos no dependían de eso. Es una prueba barata, y conviene decir qué deja afuera: no muestra que haya una copia, ni que el archivo resista si se rompe el disco. Reiniciar no es lo mismo que restaurar.

## Para decidir sin ayuda

Caso ficticio: una radio comunitaria tiene su programación en una base. Decidí qué pasa en cada situación y qué mirarías para comprobarlo. La lectura no lo resuelve.

- El instructivo de la radio dice: «Cada lunes, correr `crear-base` y levantar el servidor». Los lunes, la programación aparece vacía.
- Alguien agrega un programa desde una consola, la deja abierta y va a mirar la página. No está.
- Se agrega la columna `conductora` en `esquema.sql`, que usa `IF NOT EXISTS`, y también en la consulta. `crear-base` contesta «Listo.» y la página da un 500: `no such column: conductora`.

## Para llevarte

- Lo que está en una lista termina con el programa; lo que está en la base sigue. La página pregunta en cada pedido.
- Una conexión por pedido: se abre cuando hace falta, se prepara siempre igual y se cierra al terminar, también si hubo un error.
- El orden se pide, con un desempate. La lista vacía lleva un aviso, y la fila que falta, un 404.
- El comando que crea la base se va a correr dos veces. Decidí antes qué tiene que pasar la segunda.

> **Fuente:** el comando que crea la base, adaptado de «Create the Tables», en [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); cambios: traducción, resumen y ejemplos propios. Qué hace `IF NOT EXISTS`, de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), y que otra conexión no ve los cambios sin confirmar, de [Isolation In SQLite](https://www.sqlite.org/isolation.html), los dos de SQLite, de dominio público. Los tres esquemas de la tabla se probaron en la prueba del laboratorio.
