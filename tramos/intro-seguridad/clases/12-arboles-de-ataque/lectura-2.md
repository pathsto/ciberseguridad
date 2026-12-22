# Lo que dicen las hojas

## La guitarra, con constancias (10 min)

El árbol dice qué haría falta. Para saber qué pasa hoy, cada hoja necesita una constancia. En esta clase usás tres estados:

- **Posible:** consta que la condición se da y nada de lo que consta la frena.
- **Cortada:** consta algo que la frena, o consta que lo que se busca no está ahí. Vale para la fecha y la prueba que la respaldan: si cambia lo que se hace o cómo está configurado, hay que comprobarla de nuevo.
- **No consta:** falta el dato.

**Posible no quiere decir que pasó, ni que sea probable.**

**Caso ficticio.** El dueño de la sala de ensayo reunió esto:

| Hoja | Constancia | Estado |
|---|---|---|
| 1.1 Tomar la llave del cajón | El cajón no tiene cerradura | Posible |
| 1.2 Que no haya nadie en el mostrador | Se controló en las últimas dos semanas: siempre hay alguien mientras la sala está abierta | Cortada |
| 2 Entrar por la ventana | La reja está fija; se revisó este mes | Cortada |
| 3.1 Saber el nombre de un socio | La lista está pegada en la pared | Posible |
| 3.2 Que no pidan documento | Nadie sabe qué se hace en la práctica | No consta |

### Subir los estados

Empezá por las hojas y subí de a un nodo:

| El nodo queda… | si es OR | si es AND |
|---|---|---|
| **Posible** | cuando al menos un hijo es posible | cuando todos los hijos son posibles |
| **Cortada** | cuando todos los hijos están cortados | cuando al menos un hijo está cortado |
| **No consta** | en los demás casos | en los demás casos |

La rama 1 queda cortada: es AND y 1.2 está cortada. No importa que la llave esté a mano. La rama 2 también está cortada. La rama 3 es AND, con una hoja posible y otra que no consta: no consta.

**Completá una razón.** Subí el último nodo y terminá esta frase en tu hoja: «Dos de las tres ramas están cortadas, pero no le diría al dueño que la guitarra está a salvo, porque…».

### Quién puede intentarlo

Dos caminos posibles no son iguales. Anotá qué hace falta para intentar cada hoja:

- **Lejos:** se puede intentar desde cualquier lugar.
- **Cerca:** hay que estar en el local o tener a mano un equipo.
- **Adentro:** hay que tener ya un permiso o una tarea en el lugar.

En un AND manda el hijo más exigente: si un paso se hace desde lejos y el otro pide estar en el local, el camino es de cerca. En un OR manda el menos exigente. Esta escala ordena cuánta gente podría intentarlo. No mide probabilidad. Si tenés costos comprobados para quien ataca, se puede hacer algo parecido con números: en un OR se toma el más barato y en un AND se suman.

> **Fuentes:** solo enlace: B. Schneier, [Attack Trees](https://www.schneier.com/academic/archives/1999/12/attack_trees.html), en inglés, explica cómo suben los valores posible e imposible y los costos. El estado «No consta», la escala de acceso y el caso son propios. La idea de mirar la dificultad desde el lado de quien ataca es del [NCSC](https://www.ncsc.gov.uk/collection/risk-management/using-attack-trees-to-understand-cyber-security-risk), sección «How do you work with attack trees?», [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), adaptada.
