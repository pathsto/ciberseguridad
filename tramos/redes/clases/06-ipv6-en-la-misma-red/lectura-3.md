# De dónde sale cada dirección

## Lo que hace un equipo al conectarse

Nadie configuró la `caja` a mano, y sin embargo tiene una dirección global. La armó ella, en este orden:

1. **Arma su link-local:** `fe80::/64` más una parte final.
2. **Comprueba que esté libre.** Pregunta por su propia dirección, con el mismo mensaje con el que se busca a un vecino. Si alguien contesta, está repetida y no la usa.
3. **Pide un anuncio.** Manda un *Router Solicitation* a los routers del cable. No es obligatorio esperar: los routers también anuncian cada tanto por su cuenta.
4. **Recibe el anuncio** (*Router Advertisement*, RA). Trae uno o más prefijos, por ejemplo `2001:db8:10::/64`, y dice si se pueden usar para armar direcciones.
5. **Arma su global:** ese prefijo más una parte final. También comprueba que esté libre.

Del anuncio sale otra cosa: la **ruta por defecto**. El router lo manda desde su link-local, así que la fila queda `default via fe80::… dev eth0`. Ver una `fe80:` ahí es lo correcto: el siguiente salto es siempre un vecino.

Este mecanismo se llama SLAAC. El router no reparte direcciones ni lleva una lista de quién tiene cuál: anuncia un prefijo, y cada equipo hace el resto.

## La parte final: tres maneras

| Manera | Cómo se hace | Qué se nota |
| --- | --- | --- |
| Con la MAC (*EUI-64*) | se parte la MAC al medio, se mete `ff:fe` y se invierte un bit | la misma parte final en todas las redes: permite seguir al equipo |
| Estable y opaca | un hash del prefijo, la interfaz y una clave secreta del equipo | en la misma red, siempre la misma; en otra red, otra |
| Temporal | al azar, y se renueva cada tanto | cambia aunque el equipo no se mueva |

Muchos textos enseñan solo la primera. Desde 2017, la recomendación vigente pide lo contrario: **no** poner la MAC en la dirección y usar por defecto la estable y opaca. La temporal se suma a esa: se usa para salir, y la estable queda para que otros encuentren al equipo.

Que esté recomendado no quiere decir que todos lo hagan. El kernel de Linux, si nadie cambia el ajuste `addr_gen_mode`, sigue usando la MAC. NetworkManager, un programa que configura la red en muchas computadoras de escritorio, usa la estable si nadie elige otra cosa. Si NetworkManager administra la interfaz, vale su ajuste y no el del kernel. La temporal tampoco viene siempre: el kernel, solo, no la arma. En tu máquina, no lo supongas: compará lo que muestra `ip -6 addr` con la MAC.

## Reconocer la MAC: un caso resuelto

La MAC es `00:00:5e:00:53:10`. Con la primera manera:

1. Al medio: `00:00:5e` y `00:53:10`. Se mete `ff:fe`: `00:00:5e:ff:fe:00:53:10`.
2. Se invierte un bit del primer byte, el que vale 2: `00` pasa a `02`.
3. De a dos bytes: `0200:5eff:fe00:5310`. La link-local es `fe80::200:5eff:fe00:5310`.

Al revés: ver `ff:fe` en el medio es una **pista**. Para afirmar que sale de la MAC de un equipo hay que comparar los otros seis bytes.

## Qué cambia para quien mira un registro

Una misma computadora puede aparecer con dos direcciones hoy y otra mañana. Contar direcciones no es contar equipos. Y si hace falta que un servidor esté siempre en el mismo lugar, se le pone una dirección a mano, como la `2001:db8:20::30` del plotter.

## Un anuncio no trae firma

Cualquier equipo del cable puede mandar un anuncio, y los demás no tienen cómo saber si le correspondía. A veces es un router hogareño mal enchufado; a veces, alguien con malas intenciones. Se nota desde un equipo: aparece un prefijo que no es de la red, o una ruta por defecto hacia una `fe80:` que no es la de tu router. Por eso conviene tener anotadas las dos.

## Para completar

La `caja` muestra estas tres. Su MAC es `00:00:5e:00:53:10`. Decidí de dónde sale cada una y qué dato te falta para estar seguro:

- `fe80::53d9:1518:987:32cc`
- `2001:db8:10:0:9b07:ed38:c357:f48f`
- `2001:db8:10:0:6c1e:93d7:a5b:e248`

> **Fuente:** los pasos, del §4 del [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html). Que el anuncio sale de la link-local del router, y que nada comprueba quién lo manda, de los §§4.2 y 11.1 del [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html). La cuenta con la MAC, del apéndice A del [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html). La recomendación actual, del §3 del [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html); el hash, del §5 del [RFC 7217](https://www.rfc-editor.org/rfc/rfc7217.html); las temporales, del [RFC 8981](https://www.rfc-editor.org/rfc/rfc8981.html). `addr_gen_mode` y `use_tempaddr`, de la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). NetworkManager, de [nm-settings-nmcli(5)](https://manpages.debian.org/trixie/network-manager/nm-settings-nmcli.5.en.html). Todo eso solo se enlaza. El caso y las tres direcciones, calculadas con el programa de la práctica, son propios.
