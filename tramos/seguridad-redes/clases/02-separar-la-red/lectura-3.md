# El borde y lo que la tabla no ve

## Un switch, varias redes

Separar en zonas no obliga a comprar un switch por zona. Una **VLAN** (*virtual LAN*) divide un mismo switch en varias redes. A cada puerto se le asigna un número de VLAN, y una trama solo sale por puertos de la misma VLAN en la que entró. Dos equipos enchufados uno al lado del otro pueden quedar en redes distintas.

Para pasar de una VLAN a otra hace falta algo que las una, casi siempre un router. Ahí están las reglas, y ahí se decide:

| Lo que hay | Qué frena |
| --- | --- |
| Tres VLAN y un router que deja pasar todo entre ellas | Nada: el alcance es el de una sola red |
| Tres VLAN y un router que deja pasar solo las tareas | Lo que cruza de una VLAN a otra sin ser una tarea. Dentro de cada VLAN, nada |

La VLAN dibuja el borde. **La regla decide qué lo cruza.**

## Dos equipos que tienen que quedar en la misma subred

A veces no se los puede mover. Quedan otras dos formas de frenar el tráfico entre ellos, y ninguna es una regla del router:

- **En el switch.** Muchos permiten aislar puertos. En un switch hecho con Linux la opción se llama `isolated`: un puerto aislado solo se comunica con los que no lo están. Si se aíslan los dos, no se hablan entre sí, y los dos siguen llegando al router.
- **En cada equipo.** Su propio firewall puede rechazar las conexiones que no necesita, vengan de donde vengan.

## Estar adentro no es un permiso

El NIST, el organismo de estándares de Estados Unidos, lo resume así en su guía sobre *zero trust*: «Network location alone does not imply trust». El lugar en la red, por sí solo, no da confianza. Un pedido que viene de la oficina tiene que cumplir los mismos requisitos que uno que viene de afuera, y tener acceso a una cosa no da acceso a otra.

Las zonas ayudan a que caiga menos. No reemplazan que cada servidor pregunte quién es y qué puede hacer.

## Lo que la cuenta no dice

La tabla dice qué conexiones se pueden abrir según las reglas escritas. Con eso no se sabe:

- **Si la red hace lo que dice la tabla.** El router puede tener cargada otra versión. Se comprueba probando en la red propia, desde el equipo que corresponde.
- **Si un equipo alcanzado va a caer.** Depende de sus fallas y sus contraseñas.
- **Qué pasa sin abrir una conexión nueva.** Un pendrive, o una contraseña robada en un servidor y usada desde otro lugar. También una respuesta dañina: quien tomó `agenda` puede contestarle mal a `mostrador`, que entra todos los días.

Por eso el resultado se escribe con cuidado: «con estas reglas, desde `agente` no hay un camino de conexiones hasta `copias`». No dice «las copias están a salvo».

## Para decidir sin ayuda

Caso ficticio. Un velódromo tiene un switch con tres VLAN. En la 10 están `agente` y `cronos`, que toma los tiempos. En la 20, `resultados`. En la 30, `copias`. El router permite solo dos cosas: `agente -> resultados 443` y `copias -> resultados 22`. «Son tres VLAN: el agente llega a `resultados` y a nada más», dice alguien.

Antes del chequeo, escribí la cuenta desde `agente`, qué parte de la frase falla y qué cambiarías sin sumar una regla. La lectura no lo resuelve.

## Para llevarte

- Una segmentación se mide por lo que alcanza un equipo comprometido, directo y pasando por otros.
- Entre dos equipos de la misma subred, las reglas del router no deciden.
- Importa quién abre la conexión. Si el equipo de copias las va a buscar, no hace falta dejar una puerta abierta hacia él.
- Un plan sirve si lo prohibido no se alcanza **y** las tareas siguen.

> **Fuente:** qué es una VLAN, del §3.2.5 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), de Larry Peterson y Bruce Davie. La opción `isolated`, de [bridge(8)](https://manpages.debian.org/trixie/iproute2/bridge.8.en.html). Los dos solo se enlazan. El firewall de cada equipo, del punto 4 de [Preventing Lateral Movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), del National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). La cita y lo que sigue, del §2.1, puntos 2 y 3, de la [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), del NIST, de dominio público en Estados Unidos. Cambios: paráfrasis en español. Los casos y las tablas son propios.
