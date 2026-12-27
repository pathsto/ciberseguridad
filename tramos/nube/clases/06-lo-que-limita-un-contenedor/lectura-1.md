# Siete límites y cómo se pierden (8 min)

Un **contenedor** (*container*) es un proceso de la máquina con una vista aparte: ve sus propios archivos, sus propios procesos y su propia red. No trae un sistema completo. El **kernel**, la parte central del sistema operativo, es el mismo de la máquina.

Entonces, lo que lo separa del resto no es una pared. Son límites que el kernel aplica porque alguien los pidió. **Docker**, el programa que lanza los contenedores, pide varios sin que se lo digan. Y también hace lo que se le ordene, aunque la orden saque uno.

## Los límites

Cada contenedor guarda cómo se lanzó. `docker inspect` lo muestra en JSON, y estos son los nombres de sus campos:

| Límite | Se pierde cuando | Campo |
| --- | --- | --- |
| **La cuenta.** El programa no es root, la cuenta que administra todo | Nadie elige otra: por defecto es root | `User` vacío, `0` o `root` |
| **Los archivos.** Ve los de su imagen, el paquete del que sale | Se le monta una carpeta del sistema, como `/etc` | `Binds` |
| **Las órdenes.** No le puede pedir nada a Docker | Se le monta el socket de Docker | `Binds` |
| **La red.** Tiene la suya | Usa la de la máquina | `NetworkMode` en `host` |
| **Los poderes.** Aun como root, tiene solo una parte | Se le suma una parte, o se le dan todas | `CapAdd`, `Privileged` |
| **Las llamadas al sistema.** Un filtro frena las más delicadas | Se apaga el filtro | `SecurityOpt` con `seccomp=unconfined` |
| **La memoria.** Puede tener un tope | Nadie lo pone | `Memory` en 0 |

Los poderes de root están partidos en pedazos que se llaman **capabilities**: uno sirve para cambiar la red, otro para cambiar la hora. Una **llamada al sistema** (*system call*) es un pedido de un programa al kernel. El filtro de esas llamadas se llama **seccomp**.

Mirá la segunda columna de otra manera. Hay límites que se pierden **por escribir algo de más**, como `host`. Y hay dos que se pierden **por no escribir nada**: la cuenta y la memoria. Quien busca solo opciones raras no ve esos dos.

## Un caso resuelto

**Caso ficticio.** Una panadería corre «pedidos», un programa que lee los pedidos y arma una lista. Quien lo lanzó escribió:

```sh
docker run --name pedidos --network host -v /srv/panaderia/pedidos:/pedidos:ro panaderia/pedidos:3
```

| Parte | Qué hace |
| --- | --- |
| `docker run` | Lanza un contenedor |
| `--name pedidos` | Le pone un nombre |
| `--network host` | Le da la red de la máquina |
| `-v ORIGEN:DESTINO:ro` | **Monta** una carpeta de la máquina adentro del contenedor. `ro` es *read-only*: solo lectura |
| `panaderia/pedidos:3` | La imagen de la que sale |

Esto es lo que quedó guardado. Son algunos de los campos:

```json
{
  "Name": "pedidos",
  "User": "",
  "Binds": ["/srv/panaderia/pedidos:/pedidos:ro"],
  "NetworkMode": "host",
  "Privileged": false,
  "CapAdd": [],
  "SecurityOpt": [],
  "Memory": 0
}
```

Se lee campo por campo:

1. **`User` está vacío.** Corre como root. Hay que elegir otra cuenta, con `--user`.
2. **`Binds`** monta una carpeta propia, no del sistema, y en solo lectura. Es lo que el programa necesita.
3. **`NetworkMode` es `host`.** Llega a todo lo que escucha en la máquina, también a lo que está pensado para usarse solo desde ahí. Hay que sacar esa opción.
4. **`Privileged` y `CapAdd`** no suman poderes.
5. **`SecurityOpt` está vacío.** Está bien: Docker pone su filtro si nadie lo apaga.
6. **`Memory` es 0.** No hay tope. Si el programa falla y pide memoria sin parar, puede dejar sin memoria a los otros. Se pone con `--memory`.

Son tres límites perdidos, y uno solo salta a la vista en el comando. Los otros dos son lo que falta.

Fijate también en qué **no** dice esto. No dice que alguien haya aprovechado algo. Dice qué queda al alcance si el programa falla o si alguien lo toma.

Antes del chequeo, tapá la tabla y nombrá de memoria los dos límites que se pierden sin escribir nada.

> **Fuentes**, en inglés y solo enlazadas: qué límites pone Docker, de [Docker Engine security](https://docs.docker.com/engine/security/); que por defecto la cuenta es root y las opciones de `docker run`, de [Running containers](https://docs.docker.com/engine/containers/run/); que por defecto no hay topes, de [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/); el filtro que viene puesto, de [Seccomp security profiles for Docker](https://docs.docker.com/engine/security/seccomp/). Son de Docker. La panadería, las tablas y la explicación son propias.
