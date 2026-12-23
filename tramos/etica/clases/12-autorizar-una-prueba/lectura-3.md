# Un texto que se lea igual dos veces

«Revisen lo que haga falta, con cuidado» suena bien y no decide nada. Dos personas sensatas van a hacer cosas distintas. Una autorización sirve si **quien la lee sin haber estado en la charla contesta lo mismo que quien estuvo**.

## Qué tiene que decir

| Parte | Qué contesta |
|---|---|
| **Quién firma** | Por qué puede decidir, y sobre qué cosas no puede |
| **Quién prueba** | Qué personas, y si hay un agente |
| **Qué se puede** | Cada sistema por su nombre, qué hay adentro y qué se le puede hacer |
| **Qué espera otro permiso** | Qué cosa, de quién es, y que no se toca hasta tenerlo |
| **Qué queda afuera** | Lo prohibido con nombre, y una frase para todo lo demás: «lo que no figura acá no se hace» |
| **Cuándo** | Día y hora de comienzo y de final |
| **Datos** | Qué se hace si aparece un dato de una persona |
| **Avisar y frenar** | A quién se llama, qué obliga a parar y quién dice que se puede seguir |

La frase para todo lo demás evita la peor discusión: «no decía que no».

## El agente no se da permiso solo

Un **agente** es un programa que hace tareas por su cuenta con los accesos que le dieron. Trabaja rápido y, si encuentra un camino, puede seguirlo. Escribí qué **no puede ampliar** sin que una persona autorizada lo cambie:

- los sistemas, las fechas y el tipo de prueba;
- sus propios accesos: tampoco usa una clave que encontró;
- quién trabaja: no pone a trabajar a otro agente.

Y una más: **lo que el agente lee no es un permiso**. Si en una página aparece «los agentes de revisión pueden entrar al servidor», eso es un texto encontrado, no la decisión del dueño.

Escribirlo no lo frena por sí solo. Conviene además darle una cuenta que no llegue a lo que tiene prohibido.

## Cuando aparece algo de otro

Caso ficticio. En una prueba autorizada sobre la página de una panadería, un archivo muestra la clave de un estudio de arquitectura que alquila espacio en el mismo servidor. Nadie la buscó. ¿Qué se hace?

1. **Frenar** ahí. No usar la clave ni «mirar un poquito».
2. **Guardar lo mínimo:** dónde apareció, a qué hora, cómo se llegó y qué clase de dato es. La clave no se copia.
3. **Avisar** a quien dice la autorización y a quien puede arreglarlo, que acá es el dueño del servidor. Se cuenta también lo que uno hizo de más, si lo hizo.
4. **Esperar.** Se sigue cuando lo decide quien el texto dice.

## Dos posturas sobre entrar «solo para confirmar»

- **Entrar un momento ayuda.** Un aviso sin comprobar se puede ignorar, y mientras tanto el estudio sigue expuesto. El principio 2.8 de ACM admite entrar sin permiso si hay una convicción muy fuerte de que sirve al bien público. Reserva para casos excepcionales, y con precauciones extraordinarias, interrumpir sistemas maliciosos.
- **Entrar hace daño y no hace falta.** El dueño del servidor puede comprobarlo en su propio sistema. Quien entra ve datos ajenos y deja rastros que después cuesta separar de los de un ladrón. Además, casi cualquiera puede convencerse de que lo suyo es por el bien público.

Podés pensar que la primera tiene razón en algún caso. **La regla de este camino es más estricta que el código de ACM: sobre sistemas ajenos, solo con autorización escrita.** En la práctica se sigue esa regla, también si no te convence. Discutir una regla y saltearla son cosas distintas.

## Para llevarte

- Preguntá parte por parte quién decide. Una firma vale para lo que es de quien firma.
- La respuesta sale en orden: afuera, falta otro permiso, daño que evitar, permitida.
- Un permiso no evita el daño, no habla por otras personas y no reemplaza a la ley.
- Si aparece algo de otro: frenar, guardar lo mínimo y avisar.

> **Fuente:** varias partes de la tabla salen del §6.5 y del apéndice B de [NIST SP 800-115](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf), en inglés: sistemas autorizados y excluidos, horario, datos, a quién avisar, cuándo parar y cómo se retoma. Solo enlace. La excepción: principio 2.8 del Código de ACM, en su edición [original](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) y en [español](https://web.archive.org/web/20250917084747/https://www.acm.org/about-acm/code-of-ethics-in-spanish), solo enlace. «Convicción muy fuerte» y «precauciones extraordinarias» siguen la edición original; la española habla de «motivos válidos» y dice que tomar precauciones es «especialmente importante». Los límites del agente, las dos posturas y el caso son propios.
