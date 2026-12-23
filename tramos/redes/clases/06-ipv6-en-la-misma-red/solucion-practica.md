# Una resolución de referencia

Lo que se atribuye a `red6.py` se calculó con ese programa. **El laboratorio de la parte 4 no se corrió en una máquina virtual:** lo que dice de Linux sale de la documentación. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Los pasos en la fuente

1. Se arma la link-local. 2. Se comprueba que esté libre, con un Neighbor Solicitation. 3. Se asigna: ya hay conexión con los vecinos. 4. Se pide un anuncio con un Router Solicitation, o se espera el próximo. 5. Con cada prefijo que se pueda usar, se arma una global, y también se comprueba.

- **Si la link-local está repetida**, la configuración automática se detiene y alguien tiene que intervenir. Conviene que el sistema permita dar otra parte final.
- **No hay que esperar al router.** Se puede armar la link-local y comprobarla mientras se espera el anuncio: así se tarda menos.
- **El anuncio no alcanza siempre.** Puede no traer ningún prefijo, o traerlo con la marca de uso autónomo (*autonomous address-configuration flag*) apagada.
- **El RFC 8064** recomienda generar por defecto las direcciones estables con el método del RFC 7217, y no usar por defecto métodos que pongan en la dirección una MAC estable. Es una recomendación para quien hace sistemas. No alcanza para afirmar qué hace una computadora: eso se mira.

## 2. Escribir y leer

| Dada | Forma fija | Qué decidió |
| --- | --- | --- |
| `2001:0DB8:0020:0000:0000:0000:0000:0030` | `2001:db8:20::30` | una sola serie |
| `2001:0db8:0000:0000:0A00:0000:0000:0010` | `2001:db8::a00:0:0:10` | empate: la primera |
| `2001:0db8:0010:0000:9b07:0000:0000:0000` | `2001:db8:10:0:9b07::` | la más larga, que está al final; el cero solo queda |
| `2001:0db8:0000:0042:0420:0011:0abc:0001` | `2001:db8:0:42:420:11:abc:1` | un cero solo: sin `::` |
| `2001:db8::a:0:0:b` | `2001:db8::a:0:0:b` | ya estaba: empate, y se reemplazó la primera |
| `fe80:0:0:0:0:0:0:1` | `fe80::1` | una sola serie |

La MAC `00:00:5e:00:53:30` da `fe80::200:5eff:fe00:5330`.

La ronda es distinta cada vez. Si `check.sh` dice «es la misma dirección, pero no es la forma fija», no la escribiste mal: otro paso de la regla la cambia. En las tres últimas, dos llevan `ff:fe` y una sola sale de la MAC que se da: la otra sale de una MAC distinta. Mirar solo el `ff:fe` da una respuesta de más.

## 3. De dónde sale cada dirección

- **A, iguales:** `200:5eff:fe00:5310` en las dos redes. **B, iguales:** mismo prefijo y misma clave. **C, distintas:** `9b07:ed38:c357:f48f` y `fb42:c348:a156:6bce`, porque el prefijo entra en el hash. **D, distintas:** es al azar.
- **La portátil.** Con la MAC, sí: la parte final es la misma en el bar y en la biblioteca (par A). Con la estable y opaca, no: en otra red es otra (par C). Con la temporal, tampoco (par D). Esto vale solo para la parte final. El sitio puede reconocerla por otros datos, como la cuenta con la que entra.

| Interfaz | Direcciones de IPv6 | De dónde sale |
| --- | --- | --- |
| caja `eth0` | `fe80::` + hash | la arma sola |
| | `2001:db8:10::/64` + otro hash | prefijo anunciado por `r1` |
| | `2001:db8:10:0:6c1e:93d7:a5b:e248` | mismo prefijo, parte final temporal |
| r1 `eth0` y `eth1` | `fe80::200:5eff:fe00:5301` y `…:5302` | con su MAC |
| | `2001:db8:10::1` y `2001:db8:20::1` | a mano |
| plotter `eth0` | `fe80::200:5eff:fe00:5330` | con su MAC |
| | `2001:db8:20::30` | a mano |
| | `2001:db8:20:0:200:5eff:fe00:5330` | prefijo anunciado, con su MAC |

- **`r1` no arma una global con los anuncios** porque es un router: según el §4 del RFC 4862, después de la link-local, los demás pasos son solo para los equipos que no son routers. En Linux, un equipo que reenvía IPv6 ignora los anuncios, salvo que se le pida lo contrario.
- **En la caja conviene anotar `2001:db8:20::30`**, o mejor un nombre que lleve ahí. La otra sale de la MAC: si se cambia la placa de red, cambia, y quien la tenía anotada deja de llegar.

## 4. La imprenta sin IPv4

**Primera mitad, los cuatro destinos:**

| Destino | Con IPv4 | Sin IPv4 | Por qué |
| --- | --- | --- | --- |
| link-local de `r1`, con `%eth0` | sí | sí | mismo cable, sin router |
| link-local del plotter, con `%eth0` | no | no | nadie en el mostrador la tiene; un router no la pasa |
| `192.168.20.30` | sí | no | la caja se queda sin ruta de IPv4 |
| `2001:db8:20::30` | sí | sí | usa solo IPv6, también a la vuelta |

- **Con cuál salió la caja:** con la temporal, `2001:db8:10:0:6c1e:93d7:a5b:e248`. Mañana, cuando se renueve, el registro del plotter va a mostrar otra, y va a seguir siendo la caja.
- **Sin `%eth0`** el programa no sabe por dónde salir. En la caja hay una sola interfaz con cable y uno podría suponerla; `r1` tiene dos y las dos sirven para una `fe80:`.
- **Sin el anuncio en el mostrador**, la caja se queda solo con la link-local. `2001:db8:20::30` deja de andar, porque también se fue la ruta por defecto. La link-local de `r1` sigue.
- **Lo que el programa no muestra:** los mensajes entre vecinos, cuánto tarda cada paso y si un error aparece enseguida o hay que esperar. Tampoco qué hace tu sistema con la parte final.

**Con máquina virtual**, lo que tendría que verse según la documentación:

- Al armar sin `opaca`, la caja muestra `fe80::200:5eff:fe00:5310` y `2001:db8:10:0:200:5eff:fe00:5310`: con las dos partes finales iguales, hechas con la MAC. Un namespace nuevo arranca con los ajustes de IPv6 de fábrica del kernel, y ahí `addr_gen_mode` es 0. Por eso puede no coincidir con lo que muestra la máquina afuera del laboratorio.
- La ruta por defecto apunta a `fe80::200:5eff:fe00:5301`, la link-local de `r1`.
- No aparece ninguna temporal: el kernel solo no las arma (`use_tempaddr` es 0). En `redes/imprenta.txt` la caja sí tiene una.
- Con la tabla de vecinos vacía, antes del primer `ping` sale un `neighbor solicitation` hacia `ff02::1:ff00:5301`, el grupo que sale de los últimos 24 bits, y vuelve un `neighbor advertisement`. Si la pregunta falta, la caja ya sabía la dirección física porque algún mensaje de `r1` se la trajo: no es un error, y muestra que se puede aprender sin preguntar. Los anuncios de este laboratorio no la llevan, para que eso sea menos probable; en una red real suelen llevarla. En los dos casos, la tabla termina mostrando a `r1` con su MAC.
- Sin IPv4, `ping` a `192.168.20.30` tendría que fallar enseguida, porque no hay ruta. A la link-local del plotter no contesta nadie, con IPv4 o sin él.
- Con `opaca`, las dos partes finales de la caja ya no salen de la MAC y son distintas entre sí.
- Al borrar, `diff` puede mostrar tiempos de vencimiento distintos, pero ninguna interfaz ni ruta de más.

**Segunda mitad, los pedidos:**

| Pedido | Con IPv4 | Sin IPv4 | Primer motivo sin IPv4 |
| --- | --- | --- | --- |
| `192.168.20.30`, 8080 | anda | no | la dirección es de IPv4: no hay ruta |
| `2001:db8:20::30`, 9100 | **no** | no | llega y se rechaza: el programa escucha solo en `0.0.0.0` |
| `plotter.imprenta.test`, 8080 | anda | no | la caja pregunta los nombres a una dirección de IPv4 |
| `trabajos.imprenta.test`, 9100 | anda | no | lo mismo: el nombre no se llega a consultar |

La segunda fila ya fallaba antes: quitar IPv4 no la rompió. Por eso conviene probar **antes** del cambio.

**El arreglo de `plotter.imprenta.test`** es que la caja conozca al servidor de nombres por IPv6. Sirve `dns 2001:db8:10::53` en la caja, o `anuncia-dns 2001:db8:10::53` en la interfaz `eth0` de `r1`, que les llega a todos los equipos del mostrador.

**Con `trabajos.imprenta.test`** hacen falta tres en total, contando ese:

| Cambio | Síntoma sin IPv4 |
| --- | --- |
| Ninguno | el servidor de nombres no contesta |
| 1. El servidor de nombres por IPv6 | contesta, pero da solo `192.168.20.30`: no hay ruta |
| 2. `nombre trabajos.imprenta.test 2001:db8:20::30` | el pedido llega y el puerto 9100 lo rechaza |
| 3. `escucha :: 9100` en el plotter | anda |

## 5. La inmobiliaria

**Punto por punto.**

1. **No se sigue.** La link-local la arma `contratos` solo, sin ningún anuncio. En el archivo se ve que `r1` anuncia en el frente y **no** en el fondo.
2. **La primera parte es un dato; la segunda no se sigue.** El `ping` prueba que `contratos` contesta por IPv6 a un vecino de su cable. No dice nada del puerto 8080, y tampoco de si `contratos` puede contestarle a otra red. El programa escucha solo en `0.0.0.0`.
3. **El dato es cierto y la conclusión no.** `r1` anuncia en el frente otro servidor de nombres, `2001:db8:90::53`. El primero no contesta y el segundo sí. En un sistema de verdad puede notarse una demora, mientras espera al primero.
4. **Mezcla dos preguntas.** Con una global, a `contratos` se lo puede nombrar desde afuera. Que entren depende de un filtro, y el archivo no dice si hay. Volver a IPv4 no contesta esa pregunta. La preocupación es buena, porque son contratos con datos de personas: lo que hay que hacer es pedir la regla y probarla.

**El pedido, sin IPv4.** El nombre se averigua por `2001:db8:90::53` y trae `2001:db8:100::30`. La ida llega: `recepcion` usa la ruta por defecto que aprendió del anuncio y `r1` tiene conectado el fondo. El programa no acepta ese pedido, y la vuelta tampoco sale: `contratos` tiene una dirección puesta a mano y ninguna ruta hacia el frente. **Son dos fallas.** Como el rechazo tampoco vuelve, en `recepcion` se ve una espera.

**Los cambios, en orden:**

| Cambio | En `recepcion` | En `contratos` |
| --- | --- | --- |
| Ninguno | Espera, sin respuesta | El pedido entra |
| 1. En `r1`, `anuncia 2001:db8:100::/64` en `eth1` | **Rechazo enseguida** | Entra el pedido y sale el rechazo |
| 2. En `contratos`, `escucha :: 8080`, sin sacar la de `0.0.0.0` | Abre | Entra el pedido y sale la respuesta |

El paso 1 parece un fracaso, porque sigue sin abrir. Es un avance: pasar de esperar a ser rechazado muestra que la vuelta ya anda. El orden puede ser el inverso, y entonces después del primer cambio **sigue la espera**: que el programa escucha se comprueba en `contratos`.

**También valen:** en lugar del anuncio, una ruta a mano en `contratos`, `ruta ::/0 via fe80::200:5eff:fe00:53a2%eth0` o una solo hacia el frente, `ruta 2001:db8:90::/64 via 2001:db8:100::1`. El anuncio les sirve a todos los equipos del fondo; la ruta a mano, solo a ese. Y `escucha 2001:db8:100::30 8080` en lugar de `::`. **No vale** cambiar `0.0.0.0` por `::`: en este programa, `::` acepta solo IPv6, y dejaría afuera a las computadoras que usan IPv4.

**La regla del punto 4.** Una para el fondo, sobre IPv6: dejar entrar al puerto 8080 de `contratos` solo lo que viene del prefijo del frente, `2001:db8:90::/64`; dejar pasar las respuestas a lo que empezó en el fondo; frenar lo demás que venga de otras redes, sin cortar los mensajes ICMPv6 que IPv6 necesita. Se comprueba en la red propia con dos intentos: uno desde el frente, que tiene que abrir, y otro desde una red que no sea el frente, que no. Con el segundo hay que asegurarse de que el equipo de prueba tenga IPv6 andando: si no, falla por otra razón. Y hay que repetir los dos por IPv4, que lleva sus propias reglas.

**Qué me haría cambiar de idea.** Que `contratos` mostrara una ruta por defecto de IPv6: entonces recibe anuncios de alguien, y el archivo no es lo que está en uso. O que en `contratos` no se viera entrar ningún pedido.

**Lo que no se puede saber con el archivo.** Si hay filtros, qué conexión a internet tiene la oficina y si alguien de afuera ya puede llegar, si `contratos` pide usuario y contraseña, y cuánto espera de verdad cada computadora.

> **Fuente:** los pasos y la marca de uso autónomo, del §4 del [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html). La recomendación, del §3 del [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html). Que un equipo que reenvía ignora los anuncios, `addr_gen_mode` y `use_tempaddr`, de la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html); con qué ajustes arranca un namespace, de `devconf_inherit_init_net` en [/proc/sys/net](https://docs.kernel.org/admin-guide/sysctl/net.html). Que un anuncio puede traer servidores de nombres, del [RFC 8106](https://www.rfc-editor.org/rfc/rfc8106.html). Todo eso solo se enlaza. El resto es propio.
