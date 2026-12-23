# Tres ceros que no dicen lo mismo

## El filtro que ya estaba

Caso ficticio. Un criadero de truchas tiene un router que une tres redes: `oficina`, `estanques` y `servicios`. En `estanques` hay una `sonda`, que mide el oxígeno del agua cada cinco minutos, y un `comedero` automático. En `servicios` están `registro`, que guarda las mediciones, y `alarmas`.

Nadie recuerda quién escribió el filtro. Es de **nftables**, el de Linux, y esta es la parte que mira lo que cruza el router, la cadena `forward`. Cada regla tiene un `counter`, que cuenta los paquetes que llegaron a ella y cumplieron sus condiciones. Los números son de nueve días:

| N.º | Qué dice la regla | Paquetes |
| --- | --- | --- |
| 1 | aceptar lo que sigue de una conexión ya permitida (`established`) y los avisos sobre ella (`related`) | 20.644 |
| 2 | de `estanques` a `servicios`, TCP 8080: aceptar | 2.592 |
| 3 | de `estanques`, `comedero` a `registro`, TCP 8080: **descartar** | 0 |
| 4 | de `estanques`, `sonda` a `registro`, TCP 8080: aceptar | 0 |
| 5 | de `estanques`, `comedero` a `alarmas`, TCP 9000: aceptar | 0 |
| 6 y 7 | de `oficina` a `registro`, TCP 8080, por IPv4 y por IPv6: aceptar | 310 y 122 |

Si ninguna decide, decide la política, que acá es descartar.

Dos cosas para recordar. Las reglas se leen de arriba abajo y **la primera que coincide decide**: las de abajo no se miran. Y como la regla 1 se lleva todo lo que sigue de una conexión, las demás ven casi siempre el primer paquete. Por eso 2.592 se parece a la cantidad de conexiones que empezaron, no a la de datos que pasaron.

La 3, la 4 y la 5 están en cero. ¿Se pueden borrar las tres?

## Resuelto: la 3, la 4 y la 5

Un contador en cero dice que **nada llegó hasta ahí y coincidió desde que se cuenta**. No dice por qué. Para averiguarlo, inventá una conexión que cumpla todas las condiciones de la regla y seguila desde arriba.

**La regla 3.** Una conexión de `comedero` a `registro`, TCP 8080. La 1 no: es nueva. La 2 pide venir de `estanques`, ir a `servicios` y usar el 8080: coincide, y **acepta**. La 3 no se llega a mirar. Alguien quiso prohibir algo, lo escribió, y eso pasa igual. Está **tapada**: una regla anterior decide siempre antes y ordena lo contrario.

**La regla 4.** De `sonda` a `registro`, TCP 8080. También decide la 2, y también acepta. Está **repetida**: una anterior decide siempre antes y ordena lo mismo. Hoy, sacarla no cambia nada.

**La regla 5.** De `comedero` a `alarmas`, TCP 9000. La 2 no: es otro puerto. La 3 y la 4 tampoco. Decide la 5. No la tapa nadie: en esos nueve días el comedero no se trabó, y esa conexión es el aviso de que se trabó. Si la borrás, te enterás el día que haga falta.

El mismo cero en las tres, y tres respuestas distintas: arreglar, sacar y dejar.

## De un ejemplo a «siempre»

Una conexión de ejemplo muestra quién decide **esa**. Para decir que la regla no decide **nunca**, compará las condiciones una por una. La de arriba tiene que pedir lo mismo o menos en todas:

| Condición | Regla 2 | Regla 3 | ¿La 2 abarca a la 3? |
| --- | --- | --- | --- |
| entra por | `estanques` | `estanques` | sí, es la misma |
| origen | no pide nada | `comedero` | sí |
| destino | cualquiera de `servicios` | `registro` | sí |
| puerto | TCP 8080 | TCP 8080 | sí |

Si la regla 3 no nombrara el puerto, la última fila sería «no»: la 2 decidiría el 8080 y la 3 los demás. Estaría cubierta solo en parte y no se podría sacar sin mirar qué hace con el resto.

También puede pasar que ninguna regla sola la cubra, y dos juntas sí. Por eso conviene hacer esta cuenta con un programa cuando la lista es larga.

## Un número grande tampoco alcanza

La regla 2 tiene 2.592 paquetes. Son los de `sonda`: una medición cada cinco minutos, durante nueve días, da justo eso. Se usa y hace falta. Pero deja pasar también a `comedero`, y a cualquier equipo que se conecte en `estanques`, hacia el puerto 8080 de todo `servicios`. Es **demasiado amplia**: el contador muestra lo que pasó, no todo lo que podría pasar.

> **Fuente:** que las reglas se comparan en orden hasta la primera que coincide, y que una revisión sirve para encontrar las que ya no hacen falta y las repetidas, de los §§5.2.2 y 5.5 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, de dominio público. Qué cuenta `counter`, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), que solo se enlaza. El caso, las reglas y los números son propios; quién decide cada conexión lo calculó `revisar.py`, el programa de la práctica.
