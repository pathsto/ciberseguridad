# De lo que se hace a lo que hace falta

## Empezar por el final

Para hacer un inventario, lo primero que sale es caminar por el lugar y anotar lo que se ve: computadoras, impresora, router. Esa lista sirve, pero deja afuera lo que no está a la vista: un programa que corre en otra empresa, un dato, una persona que es la única que sabe hacer algo.

En esta clase se empieza por el otro extremo. Tres palabras:

- **Servicio:** algo que la organización hace para alguien y que se nota si falta. «Entregar los pedidos» es un servicio. «Tener internet», no: es algo que se usa para entregar.
- **Dependencia:** lo que un servicio necesita para llegar hasta el final. Puede ser un sistema, un dato, un proveedor, una persona o un agente.
- **Agente:** un programa que usa un modelo de IA y hace cosas por su cuenta, como contestar un mensaje.

El Marco de Seguridad Cibernética del NIST, un organismo público de Estados Unidos, va en la misma dirección: llama activos a los datos, equipos, programas, instalaciones, servicios y personas que le permiten a la organización lograr lo que busca. Las personas están en la lista. Los agentes no figuran con ese nombre: los sumamos acá.

## Un caso resuelto

Caso ficticio. Una lavandería lava de noche la ropa de tres hoteles y la devuelve a la mañana. Esto es lo que se sabe:

1. Cada hotel carga su pedido en una página antes de las 18. La página funciona en las computadoras de otra empresa.
2. A la noche, un programa lee los pedidos en esa página, arma el recorrido y lo manda al teléfono de Omar, que reparte.
3. Hay dos lavadoras. Con una sola se termina más tarde: el último hotel recibe la ropa después del mediodía.
4. Omar conoce de memoria el recorrido habitual.

El servicio es **devolver la ropa limpia**. Preguntamos «¿qué hace falta para esto?» y, con cada respuesta, otra vez: «¿y para eso?».

- Devolver la ropa → lavadoras, Omar, saber qué es de quién.
- Saber qué es de quién → los pedidos.
- Los pedidos → la página → la empresa donde funciona.

La flecha se lee «necesita». La empresa donde funciona la página aparece recién en el tercer paso, y nadie la vería caminando por el local.

## Qué pasa si falta

Para cada dependencia, imaginá que hoy no está. Hay tres respuestas:

- **Se detiene:** nadie puede llegar hasta el final.
- **Sigue en parte:** algunas personas llegan y otras no, o se llega con demora o más trabajo.
- **Sigue igual:** nadie nota la diferencia ese día.

| Si hoy falta… | Devolver la ropa… | Línea |
| --- | --- | --- |
| Una lavadora | Sigue en parte: el último hotel recibe tarde | 3 |
| El programa, a la noche | Sigue en parte: Omar conoce el recorrido habitual, no uno distinto | 2 y 4 |
| El programa, cuando Omar ya salió | Sigue igual: ya tiene el recorrido en el teléfono | 2 |
| La página, a las 17 | Los hoteles que no cargaron su pedido no pueden hacerlo; de los demás, la línea 1 no dice si quedó una copia | 1 |

Compará las dos filas del programa. Falta lo mismo y cambia la respuesta: **la hora importa**.

> **Fuente:** la definición de activo está resumida de [The NIST Cybersecurity Framework (CSF) 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), categoría ID.AM, página 18, del NIST, [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: traducción y resumen. El caso, las tres respuestas y la forma de preguntar son propios.
