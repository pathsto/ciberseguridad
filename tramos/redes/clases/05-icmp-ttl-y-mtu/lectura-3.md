# Cuando el aviso no llega

## Un aviso también se pierde

Un aviso es un paquete más. Puede faltar por varias razones:

- **El equipo no lo manda.** Un filtro se lo impide, o ya mandó demasiados. Los routers pueden limitar cuántos avisos mandan, y Linux lo hace.
- **Un filtro lo descarta en el camino.**
- **No tiene cómo volver.** El que avisa necesita una ruta hacia el origen, y puede no tenerla.

Y de un aviso perdido **nadie avisa**: está prohibido contestar un aviso de error con otro, para que no se multipliquen. Por eso el silencio no identifica nada. Equipo ausente, falta de ruta, TTL, tamaño, un filtro o una respuesta perdida se pueden ver iguales.

Un aviso que sí llega dice más, pero no es una prueba firmada: se puede falsificar. Si la decisión es importante, buscá otra observación que coincida.

## El agujero negro

En la clínica, alguien le puso a `r1` un filtro que descarta los avisos de ICMP «por seguridad» y deja pasar el `ping`. Mirá qué pasa cuando `recepcion` sube una radiografía:

1. El programa abre la conexión TCP. Son paquetes chicos: pasan.
2. Manda los datos en paquetes de 1500, con DF. No entran en 1400: `r1` los descarta.
3. `r1` tendría que avisar «MTU 1400». El filtro no deja salir el aviso.
4. `recepcion` no se entera. Vuelve a mandar paquetes del mismo tamaño, y se vuelven a perder.

La carga queda quieta, sin un error que diga por qué. A esto se le dice **agujero negro** (*black hole*). Es difícil de encontrar porque lo que se suele probar primero, un `ping` común o abrir la conexión, anda. Si el filtro descartara todo ICMP, el `ping` tampoco contestaría, pero la conexión se abriría igual y lo grande se perdería igual.

Algunos sistemas pueden detectarlo y achicar sin que nadie les avise, pero no conviene contar con eso. Lo que corresponde es **no bloquear todo ICMP**: dejar pasar al menos los avisos de que un paquete no entra. En IPv6 el RFC 4890 da la lista de los que no se deben descartar, y *Packet Too Big* está ahí.

## Leer un traceroute

El `traceroute` de Linux usa el TTL a propósito. Manda sondeos con TTL 1, después 2, después 3. Cada router que los agota avisa, y así muestra su dirección. Manda tres por salto, y pone un asterisco por cada uno que no tuvo respuesta a tiempo.

Esta salida **no es de `traceroute`**: la calculó `avisos.py`, el programa de la práctica, con `redes/clinica-placas-calla.txt`. Tiene la misma forma, sin los tiempos.

```text
 1  192.168.50.1
 2  10.5.0.2
 3  * * *
 4  * * *
```

Sigue igual hasta el salto 8, donde el programa corta. ¿Está caído `placas`? En esa red, el `ping` de `recepcion` a `placas` **contesta**. Lo que `placas` no hace es mandar avisos, y los sondeos UDP de `traceroute` esperan justo eso del destino: «no hay nadie en ese puerto».

| Lo que ves | Qué sostiene | Qué no sostiene |
| --- | --- | --- |
| Una dirección | Un sondeo llegó a ese equipo y su aviso volvió | Que el camino de vuelta sea el mismo |
| Asteriscos en un salto, y después otros contestan | Hubo sondeos que siguieron de largo; faltan los avisos de ese salto | Que ese equipo esté caído |
| Asteriscos desde un salto hasta el final | Desde ahí no volvió ningún aviso | Que la falla esté en el último que contestó, o en el siguiente |
| Una dirección con `!H`, `!N` o `!F` | Ese equipo mandó un aviso de equipo, red o tamaño | La causa de fondo |

Un asterisco solo, al lado de dos respuestas, es un sondeo sin contestar. Puede ser un límite de avisos, y no alcanza para hablar de pérdidas.

Además, `traceroute` muestra solo la ida, y dos sondeos pueden ir por caminos distintos. Con otro tipo de sondeo la salida puede cambiar, porque los filtros no tratan a todos igual.

## Para decidir sin ayuda

Caso ficticio. De `recepcion` a `placas`, un `ping` con DF y 1372 bytes de datos contesta siempre. Con 1373, nunca, y no aparece ningún aviso. Alguien dice: «1373 es mucho para `ping`. Usá uno normal, que anda».

Antes del chequeo, escribí qué sabés del camino, qué equipo tendría que haber avisado y qué cambiarías. La lectura no lo resuelve.

## Para llevarte

- De un aviso se lee quién lo manda, a quién y qué dice. Va al origen del paquete descartado.
- Sin ruta se mira una tabla; con un equipo ausente se mira del lado del destino.
- El MTU cuenta las cabeceras IP. En IPv4 el router parte si no hay DF; en IPv6, nunca.
- El silencio no dice la causa. Y sin los avisos de tamaño, lo chico pasa y lo grande desaparece.

> **Fuente:** que un router puede limitar los avisos y cuándo no se mandan, de los §§4.3.2.7 y 4.3.2.8 de [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). El límite de Linux, `icmp_ratelimit`, y que un MTU avisado se puede falsificar, de la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). El agujero negro y el bloqueo de todo ICMP, de los §§2.1 y 3 de [RFC 2923](https://www.rfc-editor.org/rfc/rfc2923.html) y del §1 de [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201.html), que también dice que hay otra manera de descubrir el MTU. Los avisos que no se deben descartar en IPv6, del §4.3.1 de [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). Cómo trabaja `traceroute`, de [traceroute(8)](https://man7.org/linux/man-pages/man8/traceroute.8.html). Todo eso solo se enlaza. El caso, la salida calculada y la tabla son propios.
