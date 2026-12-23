# Contar lo que se alcanza

## Dos subredes que no separan nada

Caso ficticio. Un taller que afina y repara pianos tiene cuatro equipos y un router. Una **subred** es un grupo de equipos con direcciones del mismo prefijo, que se hablan sin pasar por el router. El taller tiene dos:

| Subred | Equipos |
| --- | --- |
| `mesa` | `mostrador`, la computadora que atiende, y `agente`, donde trabaja un agente de IA que lee los mensajes de los clientes |
| `servidores` | `agenda`, con los turnos, y `facturas` |

El router descarta todo lo que va de una subred a la otra, menos esto:

```text
permite agente -> agenda 443
permite mostrador -> facturas 443
```

La flecha dice **quién abre la conexión**, y el número es el puerto de destino. Las respuestas vuelven solas: el router recuerda la conexión.

Alguien dice: «el agente puede entrar en la agenda y en nada más. Es lo único que le permitimos». ¿Es así?

## Qué se cuenta

Un equipo está **comprometido** cuando otra persona consigue que haga lo que ella quiere. Puede ser por un programa dañino. En el equipo de un agente puede alcanzar con un mensaje: el agente lee textos ajenos y a veces los obedece.

No sabemos qué equipo va a caer ni cómo. Sí podemos contar qué quedaría a su alcance:

- **Directo:** los equipos con los que puede abrir una conexión. Son los de su misma subred y los que permite alguna regla.
- **Pasando por otro:** los que se alcanzan desde esos, y desde los siguientes, hasta que no aparezca ninguno nuevo.

Pasar de un equipo a otro se llama **movimiento lateral** (*lateral movement*). La cuenta supone lo peor: que cada equipo alcanzado también puede caer. Poder abrir una conexión no es lo mismo que tomar el control. Tal vez `agenda` esté al día y resista. La cuenta dice qué queda en juego si no resiste.

## El caso resuelto

Desde `agente`:

| Equipo | ¿Se alcanza? | Por qué |
| --- | --- | --- |
| `mostrador` | Directo | Están en la misma subred. Ninguna regla lo permite, y no hace falta |
| `agenda` | Directo | Lo permite la primera regla |
| `facturas` | Pasando por otro | `agenda` está en su misma subred: `agente -> agenda -> facturas`. También por `mostrador`, con la segunda regla |

Alcanza a los tres. Hay dos subredes y un filtro que descarta por defecto, y el resultado es el mismo que con todos los equipos juntos.

La primera fila es la que más se pasa por alto. Entre dos equipos de una misma subred, el tráfico va por el switch, el aparato que une los cables. El router no lo ve, así que **sus reglas no lo pueden frenar**. Si mañana alguien escribe en el router «prohibir de `agente` a `mostrador`», no cambia nada.

## La dirección importa

Ahora la misma cuenta, desde `facturas`. Llega a `agenda`, que está en su subred. A `mesa` no llega: las dos reglas van de `mesa` a `servidores`, y ninguna deja empezar una conexión en el otro sentido.

Por eso una red no tiene «un» alcance. Hay uno por cada equipo del que se parte, y conviene empezar por el que más preocupa.

Separar una red en partes, con un control entre ellas, se llama **segmentación** (*segmentation*). Se mide así: **qué alcanza un equipo comprometido, antes y después**. La cantidad de subredes no lo dice.

Antes del chequeo, tapá la tabla y repetí la cuenta desde `mostrador`.

> **Fuente:** qué es el movimiento lateral, y que dividir la red puede dejar a quien entró sin un camino hasta lo que busca, de «What is lateral movement?» y del punto 6 de [Preventing Lateral Movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. El caso, las tablas y la manera de contar son propios.
