# Cada programa, su tabla

## Cuando la página no está

Si la página de una dirección no está en la memoria principal, la MMU no puede traducirla. Entonces lanza una excepción, el **page fault** (fallo de página), y la CPU deja el programa para ejecutar código del sistema operativo. Si la página está en el disco, el sistema operativo:

1. elige un frame libre; si no hay, desocupa uno, por ejemplo el de una página que no se usó hace rato, y si esa página se modificó, primero la escribe en el disco;
2. copia la página pedida del disco a ese frame;
3. actualiza la tabla: ahora la página está en la memoria, en ese frame;
4. vuelve al programa y **repite la instrucción** que causó el page fault. Esta vez la traducción funciona.

El programa sigue como si nada. Solo tardó mucho más, porque se fue al disco. Si el sistema operativo saca una y otra vez páginas que se vuelven a necesitar enseguida, la computadora pasa más tiempo moviendo páginas que ejecutando el programa: se llama **thrashing** (hiperpaginación).

Si la página no está en el disco ni en la memoria porque el programa nunca la pidió (en la tabla del programa A, las páginas 3 a 9 están sin asignar), también hay una excepción, y el sistema operativo decide si el programa sigue o termina.

## Permisos por página

La entrada de la tabla no tiene solo el frame. También puede decir qué se permite hacer con esa página: leer, escribir o ejecutar. La MMU lo controla en cada acceso, según qué intenta la CPU:

- buscar una instrucción en la página es **ejecutar**;
- leer un dato con LDA, ADD o SUB es **leer**;
- guardar con STA es **escribir**.

Si el permiso falta, la MMU lanza una excepción en vez de hacer el acceso. Sirve, por ejemplo, para que nadie pise el código de un programa por error: su página se marca para leer y ejecutar, pero no para escribir.

En la clase anterior apareció el [bit NX](https://es.wikipedia.org/w/index.php?title=Bit_NX&oldid=173685273) (*No eXecute*), que impide ejecutar lo que está en una zona de datos. En los procesadores x86 es justamente un bit de la entrada de la tabla de páginas: si está en 1, no se puede ejecutar código desde esa página. Buscar una instrucción es ejecutar, y la MMU controla ese permiso como cualquier otro.

## La misma dirección, dos lugares

Cada programa tiene **su propia tabla de páginas**. Cuando el sistema operativo pasa de un programa a otro, le indica a la MMU la tabla del que sigue. Por eso dos programas pueden usar la misma dirección virtual sin pisarse. Caso ficticio, con los programas B y C (el programa A no sirve acá: su página 4 está sin asignar):

| | Tabla del programa B | Tabla del programa C |
| --- | --- | --- |
| Página 4 | frame 23 | frame 25 |

Los dos guardan algo en su dirección 40. El de B va a la física 230; el de C, a la 250.

Y hay algo más: un programa solo puede usar direcciones virtuales, y cada una pasa por su propia tabla. Un frame que no figura en su tabla no tiene ninguna dirección virtual que lo nombre. Que dos programas compartan un frame es una decisión del sistema operativo, que lo pone en las dos tablas, por ejemplo con permiso solo de lectura y ejecución.

## Un caso para decidir

Caso ficticio, otra vez con el programa A. Ahora su tabla también tiene permisos (L es leer, E es escribir y X es ejecutar):

| Página | Estado | Permisos |
| --- | --- | --- |
| 0 | frame 12 | L X |
| 1 | frame 07 | L E |
| 2 | en el disco | L E |
| 3 a 9 | sin asignar | |

El código de A está en la página 0. Con STA 15, guarda la entrada en su dirección 15. Entra 600 y, por un error del programa, el contador de programa llega al 15. En papel, anotá:

- a qué dirección física va el 15 y si la STA 15 puede guardar el 600;
- qué pasa cuando la CPU va a buscar la instrucción del 15;
- qué tendría que decir la tabla para que el 600 se ejecutara como BRA 00, igual que en la clase anterior.

Decidilo solo, sin ayuda: el chequeo pregunta qué pasa.

## Para llevarte

- La caché guarda copias de lo usado hace poco. Cada acceso es un hit o un miss, y el tiempo medio es $t_c + f \cdot t_m$: sirve cuando el programa vuelve a usar los mismos lugares.
- En una caché direct-mapped, dos direcciones que comparten línea se echan entre sí, aunque haya lugar libre.
- La MMU traduce cada dirección virtual con la tabla de páginas: el número de página elige el frame y el offset no cambia.
- Un page fault no es un error del programa: el sistema operativo trae la página y repite la instrucción. Un acceso sin permiso o a una página sin asignar también para en el sistema operativo, que decide.
- Cada programa traduce con su propia tabla. La misma dirección virtual en dos programas nombra lugares distintos, salvo que el sistema operativo los haga compartir un frame.

> **Fuente:** el page fault, los pasos para atenderlo y el thrashing se adaptaron de [Paginación de memoria](https://es.wikipedia.org/w/index.php?title=Paginaci%C3%B3n_de_memoria&oldid=164595704) y de [Memoria virtual](https://es.wikipedia.org/w/index.php?title=Memoria_virtual&oldid=171377864); el bit de la tabla de páginas, de [Bit NX](https://es.wikipedia.org/w/index.php?title=Bit_NX&oldid=173685273), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que cada programa tenga su tabla y que se cambie al pasar de uno a otro, y el bit de solo lectura para proteger el código, salen de las [diapositivas anotadas de la unidad 16](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) de Computation Structures, de Chris Terman, MIT OpenCourseWare, que solo se enlazan ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)). Cambios: recorte, traducción y reordenamiento; las tablas de A, B y C y el caso para decidir son propios.
