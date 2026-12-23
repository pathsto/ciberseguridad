# Una respuesta para el ensayo

No hace falta que hayas usado estas palabras. Fijate si dijiste la idea. Las salidas son de `diagnostico.py`.

**1. La captura.** `guardia` pide abrir una conexión y recibe un RST. El SYN no traía ACK, así que el RST va con `seq 0` y con `ack` 1000 + 1, porque el SYN ocupa un número. La nota está mal: el pedido fue a `10.160.10.1`, que es **`r1`**, no `camas`. El TTL de 64 es compatible con eso: nadie lo restó. Lo más probable es que en `r1` nadie escuche en el 7700. De `camas` no se sabe nada, porque nunca se le preguntó. *(Clase 8; quién es `10.160.10.1`, la 4)*

**2. La primera falla.**

```text
10.160.20.14, puerto 7700: sin respuesta
(no pasó nada por ahí)
```

Dos causas: `r1` descarta el pedido, o `camas` lo recibe y su respuesta se pierde. Capturar en `camas` las separa: con la primera no se ve nada, con la segunda se ve entrar el SYN. No se ve nada. En `r1` hay una regla que acepta justo ese pedido, y **antes** hay otra que descarta todo lo que va a `10.160.20.0/24`. Decide la primera que coincide.

Reparación: sacar la que descarta, o pasarla abajo de la que acepta. No sirve ampliar la que acepta ni cambiar la política. *(Clase 14)*

**3. La segunda falla.**

```text
10.160.20.14, puerto 7700: conexión rechazada
```

El pedido ya no se pierde: volvió un RST. Para saber si llegó a `camas` y quién lo mandó, la captura en `camas`:

```text
IP (ttl 63) 10.160.10.21.41000 > 10.160.20.14.7700: Flags [S], seq 1000, length 0
IP (ttl 64) 10.160.20.14.7700 > 10.160.10.21.41000: Flags [R.], seq 0, ack 1001, length 0
```

Lo mandó `camas`. Lo más probable es que en esa dirección y ese puerto no escuche nadie: el programa está apagado o escucha en otra dirección. También podría ser un filtro del propio `camas`. `mostrar $R camas` decide: no tiene reglas, y dice `escucha 127.0.0.1:7700`: atiende solo a los pedidos que se hacen desde el mismo equipo. En una máquina de verdad se mira con `ss -ltn`, y las reglas, con `nft list ruleset`.

Reparación: `escucha 10.160.20.14:7700 http`. También valen `0.0.0.0:7700` y `*:7700`. Después: *(Clase 8)*

```text
200 OK. Contestó 10.160.20.14
refugio: se cumplen todas las filas y no pasa nada de más.
```

**4. El cambio.** Sigue abriendo, y no cambia nada de lo que pasa. El pedido coincide antes con la regla que lo acepta, y las respuestas, con la primera. Lo que ahora descarta esa línea ya lo descartaba la política. El comprobador contesta lo mismo. Si en el punto 2 pasaste esa regla abajo, ya la tenías ahí: es la misma respuesta. *(Clase 14)*

**5. Tu proyecto.** No hay una respuesta única. Fijate que hayas nombrado una decisión, el motivo y un resultado que te haría cambiarla. *(Clase 15)*

**Repreguntas.**

- La tabla no permite el `ping`, así que no contesta ande o no la página. Da lo mismo con cualquiera de las dos causas. *(Clase 5)*
- Que lo demás siga cerrado, por ejemplo otro puerto de `camas`; que ande desde otro equipo de `puerta`, y que siga andando después de reiniciar. *(Clase 15)*
- Porque en la captura tomada en `camas` se lo ve salir. Solo con la de `guardia` sería una deducción por el TTL: podría haberlo mandado el router, con la dirección de `camas`. *(Clases 8 y 15)*

## Lista para comparar

| Qué | ¿Lo dijiste? Copiá la frase |
| --- | --- |
| De quién es la dirección que contestó, en el punto 1 | |
| De dónde salen `seq 0` y `ack 1001` | |
| Dos causas para el silencio y una prueba que las separa | |
| Qué esperabas, **antes** de cada orden | |
| Por qué la regla que acepta no llegaba a mirarse | |
| Que «rechazada» fue un avance, y por qué | |
| Una prueba de quién mandó el segundo RST | |
| La predicción del punto 4 y su razón, **antes** de probar | |
| Una decisión propia y qué la cambiaría | |
| La respuesta a una repregunta, con su razón | |

Los renglones vacíos te dicen qué ensayar de nuevo.

## Para repetirlo con otro caso

Necesitás una red que falle por algo que no sepas. **Con otra persona:** que copie tu `trabajo/refugio.txt` reparado, cambie dos valores del bloque de `camas` o de las reglas de `r1` y no te diga cuáles. Vos empezás por el pedido. **Sin otra persona:** cambiá vos uno solo, elegido con un dado, y escribí el mensaje exacto y qué se vería en `camas` antes de correr nada: 1 o 2, el prefijo de `camas`, a `/16`; 3 o 4, su ruta por defecto, a `10.160.20.2`; 5 o 6, el puerto de la regla, a 7701. Si acertás el mensaje y no la captura, seguí por ahí.

Con tu proyecto armado, lo más parecido a la práctica final es romper dos cosas en tu máquina virtual, sobre una copia, elegidas con un dado o por otra persona, si querés.

Con otro caso, usá de la lista solo los renglones que valgan para ese caso: los de `seq 0` y los del RST, por ejemplo, no valen si no volvió ninguno. Cuando no te quede vacío ninguno de los que valen, el oral está. Lo decidís vos. Todo el material es propio.
