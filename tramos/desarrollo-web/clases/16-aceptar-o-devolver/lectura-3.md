# El tuyo, con el mismo cuidado

Las preguntas que le hacés a una propuesta ajena sirven antes de escribir la propia. Cambia el orden: ahora las contestás vos primero.

## Antes del código, la regla

Caso ficticio. Un club de remo anota qué bote usó cada quien. Piden: «que quede anotado cuándo se devolvió cada bote». Parece una columna. Antes de agregarla hay que decidir:

- ¿Quién pone la fecha? El servidor, en el momento. Si viene en el formulario, cualquiera puede mandar otra.
- ¿Qué pasa si alguien aprieta «devuelto» dos veces? ¿Queda la primera hora o la última?
- ¿Y si se marcó por error y se deshace?
- ¿Quién puede hacerlo, y quién puede ver la fecha?
- ¿Qué se muestra en los botes devueltos **antes** de este cambio?

Cada respuesta es una regla y también una prueba. La que no se escribe la decide el código, sin avisar.

## Lo que no se sabe

La última pregunta es la que más se resuelve mal. De los préstamos viejos no se sabe la hora de devolución. Poner la de hoy, o copiar la de salida, llena el hueco con un dato falso que después nadie distingue de uno bueno. En una base, «no se sabe» se escribe `NULL`, y la página dice con palabras que ese dato falta.

## La base ya tiene filas

Editar el archivo que crea las tablas no cambia una tabla que ya existe. Hace falta una **migración**: un paso numerado que lleva la base de una versión a la siguiente. El laboratorio trae hecho el programa que las corre:

1. mira el número de versión guardado en la base (`PRAGMA user_version`);
2. saca una copia del archivo;
3. aplica los pasos que faltan en una **transacción**, es decir, todos o ninguno, y sube el número.

A vos te toca el paso. Para agregar una columna: `ALTER TABLE prestamos ADD COLUMN devuelto_en TEXT`. Las filas que ya estaban quedan con `NULL`. SQLite no deja usar ahí `DEFAULT CURRENT_TIMESTAMP`; y si dejara, inventaría la fecha.

## Una prueba que falle cuando tiene que fallar

Probar que «apretar dos veces no cambia la hora» parece fácil: se aprieta, se aprieta otra vez y se compara. Pero las dos cosas pasan en el mismo segundo, y la hora sale igual **aunque el código esté mal**. Hay que preparar un préstamo con una fecha vieja, puesta a mano en la base, y recién ahí apretar.

Para saber si una prueba avisa, rompé la regla un momento, mirala fallar y volvé a dejarla bien.

## Commits que se leen de a uno

Un commit por motivo: la migración; la regla, con sus pruebas; lo que se ve en la página. Quien revise puede leer cada uno sin tener los otros en la cabeza, y si hay que deshacer lo que se ve, no se deshace la base. El mensaje dice qué cambia y por qué. Antes de cada uno, `git diff --staged` muestra qué está por entrar.

## La carpeta limpia

En tu carpeta hay cosas que no están en ningún commit: el entorno, la base, un archivo que te olvidaste de sumar. Ahí todo anda. Para saber si anda **lo que entregás**, se clona el repositorio en otra carpeta y se siguen solo las instrucciones del README.

## Para decidir

Caso ficticio. En el club de remo, Tadeo entrega su cambio: un commit, «Devoluciones», con la columna agregada en `esquema.sql`, la hora puesta por el servidor y una prueba que devuelve un bote y mira que haya una hora. En su máquina borró la base, la creó otra vez y todo anda. El club tiene dos años de préstamos cargados. Pensá qué le contestarías antes de pasar al chequeo.

## Para llevarte

- Que las pruebas pasen dice que pasa lo que ellas miran. Qué miran, lo leés vos.
- Una propuesta entra si hace lo pedido, conserva lo prometido y no trae nada de más. No hace falta que sea como la habrías escrito vos.
- Volver con evidencia es la línea y una prueba que falla antes y pasa después.
- Lo que no se sabe se guarda como que no se sabe.

> **Fuente:** que cada cambio traiga sus pruebas y una sola cosa, de «What is Small?», en [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Qué se puede agregar con `ADD COLUMN`, de [ALTER TABLE](https://www.sqlite.org/lang_altertable.html); el número de versión, de [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version); la copia, de [VACUUM INTO](https://www.sqlite.org/lang_vacuum.html#vacuuminto), de SQLite, de dominio público. Cambios: traducción, resumen y casos propios.
