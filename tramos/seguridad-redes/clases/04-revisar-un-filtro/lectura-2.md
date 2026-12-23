# Achicar sin cortar

## De dónde sale lo que hace falta

Para achicar la regla 2 del criadero hay que saber qué tiene que seguir pasando. Hay dos listas, y dicen cosas distintas:

- **La tabla de permisos:** qué necesita cada tarea. Se arma preguntando.
- **El tráfico observado:** qué pasó en un rato. Se arma mirando.

Cruzarlas da cuatro casos:

| | Se vio pasar | No se vio |
| --- | --- | --- |
| **Está en la tabla** | se permite | **se permite igual**: puede ser mensual, o de emergencia |
| **No está en la tabla** | **se pregunta**: puede faltar una fila o sobrar una conexión | no se permite |

Los dos en negrita son los que engañan. Si copiás el tráfico a las reglas, cortás la tarea que ese día no corrió y dejás permitido lo que nadie autorizó.

## Una regla que se explica sola

En la tabla del criadero hay una sola fila que usa la regla 2: `sonda` a `registro`, TCP 8080, por IPv4 y por IPv6. La 2 no nombra direcciones, así que vale para las dos familias. Al nombrarlas, hacen falta **dos reglas**: `ip` ve solo IPv4, e `ip6`, solo IPv6.

```text
iifname "estanques" ip saddr 10.58.20.11 ip daddr 10.58.30.20 tcp dport 8080 counter accept comment "motivo: C1 medir oxígeno; dueño: producción; revisar: 2027-09-15"
iifname "estanques" ip6 saddr 2001:db8:58:20::11 ip6 daddr 2001:db8:58:30::20 tcp dport 8080 counter accept comment "motivo: C1 medir oxígeno; dueño: producción; revisar: 2027-09-15"
```

`iifname` es la interfaz por la que entra, `saddr` el origen, `daddr` el destino y `dport` el puerto de destino. Lo nuevo es el `comment`:

- **motivo:** para qué está y qué fila de la tabla cumple. Sin eso, quien venga después no se anima a sacarla.
- **dueño:** a quién se le pregunta si todavía hace falta. No es quien escribió la regla, es quien responde por la tarea. Conviene poner un área y no una persona, que puede irse.
- **revisar:** cuándo se vuelve a preguntar.

**La fecha no apaga nada.** Para `nft` es un texto. Si nadie mira la lista ese día, la regla sigue igual. Una regla que vence es una regla que alguien se comprometió a mirar.

En un archivo de `nft`, lo que sigue a `#` también es un comentario, pero se pierde al cargarlo: el router no lo guarda. El `comment` entre comillas sí, y `nft list ruleset` lo muestra. Entran 128 bytes. Las razones largas van en un registro aparte, con qué se cambió, cuándo y quién lo decidió.

## La lista se vuelve a mirar entera

Al achicar la regla 2 cambia lo que está abajo. La 3, que estaba tapada, **empieza a decidir**: ahora sí descarta lo de `comedero` a `registro`. Acá coincide con lo que alguien quería, y de todos modos la política ya lo descarta.

No siempre sale tan bien. Una regla que llevaba años sin decidir puede cortar algo necesario el mismo día que se corrige otra. Por eso, después de cada cambio, se vuelven a mirar todas las de abajo.

## Antes y después

La prueba es una lista de conexiones escrita **antes** de tocar nada, con las que tienen que pasar y las que no, por IPv4 y por IPv6. Se corre dos veces:

| | Con el filtro de antes | Con el nuevo |
| --- | --- | --- |
| lo necesario | pasa | **pasa**: no corté nada |
| lo demás | algo pasa: por eso lo cambio | **no pasa**: achiqué |

Si solo probás la primera fila, un filtro que acepta todo sale perfecto. Si solo probás la segunda, sale perfecto uno que no deja pasar nada.

## Para completar: la regla de la oficina

En la tabla, la fila C2 dice: toda la `oficina` (`10.58.10.0/24` y `2001:db8:58:10::/64`) usa `registro`, TCP 8080, todos los días, y responde administración. Hoy la cumplen la 6 y la 7. Completá la de IPv6 y la razón:

```text
iifname "oficina" … saddr 2001:db8:58:10::/64 … daddr 2001:db8:58:30::20 tcp dport … counter accept comment "motivo: …; dueño: …; revisar: …"
```

Sacar la de IPv6 porque tiene menos paquetes que la de IPv4 sería un error, porque…

> **Fuente:** que las reglas tienen que ser lo más específicas posible, que se parte de lo que las aplicaciones aprobadas necesitan y para qué sirve el comentario de cada regla, del §5.2.2 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, de dominio público; que se lleva un registro de los cambios, del §5.5. Que `#` se ignora y `comment` es parte de la regla, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html); el largo máximo, de [`udata.h`](https://sources.debian.org/src/libnftnl/1.2.9-1/include/libnftnl/udata.h/), de la biblioteca que usa `nft` en Debian 13. Las dos últimas solo se enlazan. El dueño y la fecha en el comentario son una costumbre de esta clase: la guía pide comentar y revisar, no dice con qué campos.
