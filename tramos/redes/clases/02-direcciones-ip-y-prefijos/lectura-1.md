# La dirección sola no alcanza

## Dos direcciones que empiezan igual

Caso ficticio. En una escuela de música, la computadora de secretaría tiene la dirección `192.168.10.20` y la impresora, `192.168.10.200`. Están enchufadas al mismo switch, el aparato que une los cables de una red local. Tomás, que arma la red, dice: «Empiezan igual, están en la misma red».

Puede ser. Con esos datos todavía no se sabe.

Una **dirección IPv4** son 32 bits. Se escribe como cuatro números de 0 a 255 porque cada uno ocupa 8 bits. Una parte de la dirección dice en qué **red** está el equipo y el resto, qué **equipo** es dentro de esa red. Es la misma idea que separar una dirección de memoria en número de página y offset. El punto donde se corta no se ve en la dirección: lo dice otro dato, el **prefijo**.

## Repaso: pasar un número a binario

En un número de 8 bits, cada lugar vale el doble que el de su derecha:

| Lugar | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Para pasar un número a binario, recorré los lugares de izquierda a derecha. Si el valor entra en lo que te queda, poné 1 y restalo; si no entra, poné 0. Con el 200:

1. 128 entra en 200: **1**, quedan 72.
2. 64 entra en 72: **1**, quedan 8.
3. 32 no entra: **0**. 16 no entra: **0**.
4. 8 entra: **1**, queda 0. Los tres que faltan son **0**.

200 es `11001000`. Para volver, sumá los lugares que tienen 1: 128 + 64 + 8 = 200. Con el mismo método, 20 es 16 + 4, `00010100`. Los ceros de adelante se escriben: siempre son ocho lugares.

## El prefijo dice dónde cortar

`192.168.10.20/24` se lee así: los primeros **24 bits** indican la red y los 8 que quedan, el equipo. El número después de la barra es el largo del prefijo.

Dos direcciones están en la misma red, según un prefijo, si sus primeros bits, tantos como dice el prefijo, son iguales. Los demás no se miran.

Con **/24**, los primeros 24 bits son los tres primeros números. `192.168.10` es igual en las dos direcciones: misma red.

Con **/25**, hay que mirar también el primer bit del último número:

| Dirección | Tres primeros números | Último número | Bit 25 |
| --- | --- | --- | --- |
| `192.168.10.20` | `192.168.10` | `00010100` | **0** |
| `192.168.10.200` | `192.168.10` | `11001000` | **1** |

Difieren en un bit que cuenta: **redes distintas**. Las direcciones son las mismas de antes; lo que cambió es el prefijo. Por eso Tomás no puede contestar sin él.

La **máscara de red** (*netmask*) es otra forma de escribir ese dato: un número de 32 bits con unos en la parte de red y ceros en la del equipo. /24 es `255.255.255.0` y /25, `255.255.255.128`.

## Un atajo: dónde empieza cada red

Escribir los 32 bits es seguro, pero lento. Hay un camino más corto. Los bits que quedan para el equipo dicen cuántas direcciones tiene la red: con /26 quedan 32 − 26 = 6 bits, y $2^6 = 64$ direcciones. Las redes /26 empiezan entonces cada 64: en `.0`, `.64`, `.128` y `.192`. `192.168.10.100/26` está en la red que va de `.64` a `.127`.

La red se nombra por su primera dirección, con el prefijo: `192.168.10.64/26`.

Si el prefijo es menor que 24, el corte cae en otro número y el paso se cuenta ahí. Con `172.16.20.5/20`:

1. Los dos primeros números son 16 bits. De los 20 quedan 4, que salen del **tercer** número.
2. En ese número quedan 8 − 4 = 4 bits para el equipo: las redes empiezan cada $2^4 = 16$, en 0, 16, 32…
3. El 20 está entre 16 y 31. La red es `172.16.16.0/20` y va de `172.16.16.0` a `172.16.31.255`.

`172.16.20.5` y `172.16.29.8` están en la misma red según ese prefijo, aunque el tercer número sea distinto. Que dos direcciones se parezcan, o no, a simple vista no decide nada.

> **Fuente:** que una dirección tiene una parte de red y otra de equipo, la notación `/X` y la comparación con la máscara, de §3.3.5, «Subnetting and Classless Addressing», de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. Solo se enlaza: el texto, el caso y las cuentas de esta lectura son propios.
