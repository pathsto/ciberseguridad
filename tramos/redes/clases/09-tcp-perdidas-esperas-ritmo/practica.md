# Qué demoró esta transferencia

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, las páginas de manual y las fuentes de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

Son 205 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». Si vas a hacerla en dos días, cortá después de la parte 3: la 4 empieza un tema nuevo.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/09-tcp-perdidas
python3 ritmo.py
```

La última orden muestra la ayuda. `ritmo.py` simula una transferencia con las reglas clásicas de la clase, no con las de Linux, y un reloj inventado. **Calcula, no observa:** no abre conexiones ni mira la red de tu computadora.

**Elegí una vía** para la parte 5 y anotala. Las otras partes son iguales para las dos:

- **Con máquina virtual:** la tuya, con Linux 6.6 o más nuevo, `sudo`, `iproute2`, `ethtool`, `tcpdump` y Python. Armás la red con network namespaces.
- **Sin máquina virtual:** seguís con el simulador. Junto a cada resultado anotá «calculado por un programa», no «observado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org. Si no podés usar Python, hacé a mano las partes 1, 2, 3 (pasos 1 y 2) y 6 y compará con la solución después de escribir tus predicciones. Las partes 4 y 5 y la ronda quedan pendientes: anotalo.
- Si `ritmo.py` dice que no entiende una opción, van sin espacios: `rtt=40`, no `rtt = 40`.
- Si una página de la parte 1 no abre, hacé lo que puedas con la lectura 2 y anotá qué quedó sin cotejar.
- Si `laboratorio.sh` se corta mientras arma, borra lo que había armado y termina. Leé el mensaje y, si no lo podés resolver, seguí por la vía sin máquina virtual.

## 1. El timeout en las fuentes (25 min)

1. En [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html), en inglés, leé los §§2 y 5. Hacé una tabla con las reglas 2.2, 2.3, 2.4, 5.3, 5.4 y 5.5: qué dice cada una, con tus palabras, y si usa *MUST*, *SHOULD* o ninguno de los dos.
2. ¿Por qué la 2.3 insiste en el orden de las dos cuentas? ¿Qué cambiaría si se hiciera al revés?
3. En la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html), en inglés, buscá `tcp_rto_min_us` y `tcp_early_retrans`. Anotá el valor por defecto de cada uno y para qué sirve. ¿Cuál de los dos contradice la regla 2.4, y qué palabra del RFC lo permite?
4. Si tenés Linux, corré `sysctl net.ipv4.tcp_rto_min_us net.ipv4.tcp_early_retrans net.ipv4.tcp_congestion_control`. Los nombres dependen de la versión: si alguno no existe, anotá la versión que da `uname -r`.

**Para retomar:** guardá la tabla y los dos valores.

## 2. Los timeouts, a mano (20 min)

1. Una conexión mide 200, 120 y 360 ms, en ese orden. Calculá **a mano** SRTT, RTTVAR y SRTT + 4 × RTTVAR después de cada una. Al lado, poné el RTO con el piso del RFC (un segundo en total) y con el de Linux (200 ms de margen).
2. Otra mide 700 y 700. Predecí si el RTO sube, baja o queda igual con la segunda, y calculalo. ¿Importa el piso?
3. Comprobá las dos, y también la que quedó para completar en la lectura 2:

   ```sh
   python3 ritmo.py rto 200 120 360
   python3 ritmo.py rto 700 700
   python3 ritmo.py rto 100 180 110
   ```

   Si no coincide, fijate primero si usaste el SRTT anterior para RTTVAR.

**Para retomar:** guardá las cuentas, con lo que corregiste.

## 3. Ocho segmentos, una pérdida (50 min)

1. La ida y vuelta es de 40 ms, el receptor anuncia 44 y valen las reglas clásicas, con el piso del RFC. Se mandan 8 segmentos. **A mano**, dibujá los envíos y las confirmaciones de cada caso y completá:

   | | Se pierde el envío | Cómo se entera | Milisegundos hasta la última confirmación |
   | --- | --- | --- | --- |
   | a | ninguno | | |
   | b | 3 | | |
   | c | 5 | | |
   | d | 6 | | |
   | e | 8 | | |

   Una pista para empezar: los primeros 40 ms son la apertura, y los ocho salen juntos.
2. Entre `c` y `d` cambia un solo número. Explicá la diferencia sin nombrar el tiempo.
3. Comprobá de a uno, por ejemplo:

   ```sh
   python3 ritmo.py seguir 8 rtt=40 pierde=3
   ```

4. Predecí y comprobá un cambio: el caso `e` con `minimo=linux`. Mirá también el `d` en la tabla de la lectura 2: ¿un Linux de verdad esperaría el RTO?
5. **Una ronda nueva.** `bash preparar.sh` arma en `trabajo/` dos cuentas y cinco transferencias al azar, sin notas. Leé `trabajo/ronda.txt` y completá `trabajo/respuestas.txt`: arriba dice cómo. Anotá cuántas esperás tener bien y corré `bash check.sh`. Si no tenés Bash, usá `python3 ritmo.py preparar` y `python3 ritmo.py comprobar`.

**Para retomar:** guardá tus dibujos y la ronda, con lo que corregiste. Para otra ronda, cambiale el nombre a `trabajo`.

## 4. ¿Demora o pérdida? (40 min)

El cineclub de las lecturas manda la ficha (4 segmentos) y la grabación (2000). El enlace de siempre tiene 20 ms de ida y vuelta y no pierde nada. Le ofrecen dos reemplazos:

- **Demora:** 220 ms de ida y vuelta, sin pérdidas.
- **Pérdida:** 20 ms, y se pierden 2 de cada 100 segmentos.

1. **Predecí antes de correr nada.** Para la ficha y para la grabación: ¿cuál de los dos tarda más? Escribí la razón y cuántas idas y vueltas calculás para la ficha.
2. Medí. Con `semillas=100` el programa repite la transferencia cien veces, con sorteos distintos:

   ```sh
   python3 ritmo.py medir 4
   python3 ritmo.py medir 4 rtt=220
   python3 ritmo.py medir 4 perdida=2 semillas=100
   python3 ritmo.py medir 2000
   python3 ritmo.py medir 2000 rtt=220
   python3 ritmo.py medir 2000 perdida=2 semillas=100
   ```

   Pasalo a una tabla. Donde hay sorteo, anotá el menor, el del medio y el mayor.
3. En la ficha con pérdida, ¿por qué el del medio no dice nada malo y el mayor sí? ¿Qué le contarías a quien solo mira el promedio?
4. Corré `python3 ritmo.py medir 2000 perdida=2 semilla=1` y lo mismo con `semilla=15`. Repetí la primera. ¿Para qué sirve fijar la semilla y qué **no** prueba una sola?
5. **Cambiá una sola cosa.** La `videoteca` anuncia ahora una ventana de 1000 segmentos. Predecí cuál de los dos reemplazos pesa más en la grabación y repetí las dos últimas mediciones del punto 2 con `ventana=1000`. ¿A cuál ayudó, y por qué casi nada al otro?
6. Las dos cosas a la vez: `rtt=220 perdida=2`, con la ventana de siempre. ¿Esperás la suma de los dos retrasos? Comprobalo con la grabación y explicá el número.
7. Escribí una regla que sirva para el cineclub, con su condición: «para … pesa más …, mientras …».

**Para retomar:** guardá la tabla, tus predicciones y la regla.

## 5. La misma pregunta, más cerca de una red (40 min)

Los minutos no incluyen instalar paquetes. Son una estimación: con la máquina virtual nadie los midió todavía.

### Con máquina virtual

**Este laboratorio todavía no se corrió.** El script y las órdenes se escribieron con la documentación. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Cada equipo es un network namespace, y todo queda adentro de `rd9-cabina`, `rd9-r1` y `rd9-videoteca`. La demora y la pérdida las pone `r1` con `netem`, una herramienta del kernel para imitar redes malas.

1. En la máquina, afuera del laboratorio, guardá `ip route > antes.txt` e `ip -br link >> antes.txt`.
2. Armá la red con `sudo bash laboratorio.sh armar`. En otra terminal, en la misma carpeta, dejá andando el que recibe:

   ```sh
   sudo ip netns exec rd9-videoteca python3 transferir.py recibir 192.168.91.20 20009
   ```

3. En la primera, mandá la ficha y la grabación:

   ```sh
   sudo ip netns exec rd9-cabina python3 transferir.py enviar 192.168.91.20 20009 4
   sudo ip netns exec rd9-cabina python3 transferir.py enviar 192.168.91.20 20009 2000
   ```

   Compará el RTO que muestra con el SRTT. ¿Se parece a lo que dice la lectura 2?
4. Predecí el orden y repetí los dos envíos después de `sudo bash laboratorio.sh demora` y después de `sudo bash laboratorio.sh perdida`. Con pérdida, mandá la ficha veinte veces y anotá el tiempo mayor:

   ```sh
   for i in $(seq 20); do
     sudo ip netns exec rd9-cabina python3 transferir.py enviar 192.168.91.20 20009 4
   done
   ```

   ¿Coincide el **orden** con el de la parte 4? Los números no tienen por qué coincidir.
5. Ahora buscá qué la demoró. Con la pérdida puesta, abrí una captura en cada punta, en dos terminales más:

   ```sh
   sudo ip netns exec rd9-cabina tcpdump -n -ttttt -i eth0 tcp > cabina.txt
   sudo ip netns exec rd9-videoteca tcpdump -n -ttttt -i eth0 tcp > videoteca.txt
   ```

   Mandá una transferencia de 200 segmentos y cortá las capturas con Ctrl+C. Elegí en `cabina.txt` un `seq` que salga dos veces. Señalá la primera salida, la segunda y qué llegó justo antes de la segunda: ¿cuántas repetidas, o silencio? Buscá el mismo `seq` en `videoteca.txt`: ¿cuántas veces está? Si ninguno se repite, mandá otra vez con más segmentos. Si después de tres intentos seguís sin ver uno, anotalo y pasá a la vía sin máquina virtual.
6. Cortá el que recibe con Ctrl+C y corré `sudo bash laboratorio.sh borrar`. Guardá otra vez `ip route` e `ip -br link` en `despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás?

### Sin máquina virtual

1. Corré `python3 ritmo.py seguir 40 perdida=5 semilla=9 > larga.txt`. Buscá cada segmento que salió dos veces. Para cada uno anotá cuándo salió por primera vez, cuándo por segunda y qué había llegado justo antes. «Falta otro de la misma tanda» quiere decir que, al tapar un hueco, la confirmación mostró otro: se repite enseguida, sin contar tres de nuevo.
2. Marcá el silencio más largo. ¿Qué parte del total se fue ahí? Predecí el total con `minimo=linux` y comprobalo.
3. Seguí la columna `congestión`: ¿a cuánto baja después de la primera reparación rápida, y a cuánto después del timeout?
4. **Cambiá una regla.** Copiá el programa con `cp ritmo.py copia.py`. En la copia, cambiá `INICIAL = 10` por `INICIAL = 3`. Predecí cuánto tardan ahora la ficha y la grabación con `rtt=220`, y comprobalo. ¿Cuál lo nota más, en proporción?
5. Si tenés Linux o macOS, hacé una transferencia de verdad dentro de tu máquina, en dos terminales y sin `sudo`: `python3 transferir.py recibir 127.0.0.1 20009` y `python3 transferir.py enviar 127.0.0.1 20009 2000`. Cerrá con Ctrl+C. ¿Por qué esto no sirve para saber si pesa más la demora o la pérdida? En Linux, compará el RTO con el SRTT.
6. Leé los pasos 4 y 5 de «Con máquina virtual», sin correrlos. Escribí qué mostraría la captura de la `cabina` y no la de la `videoteca` cuando se pierde un segmento en `r1`.

**Para retomar:** guardá cada predicción con su resultado, y si fue observado o calculado. Borrá `antes.txt`, `despues.txt`, `cabina.txt`, `videoteca.txt`, `larga.txt` y `copia.py` si ya no los necesitás. Si cortaste `armar` con Ctrl+C, corré `sudo bash laboratorio.sh borrar`.

## 6. El informe de la biblioteca (30 min)

**Sin ayuda.** No corras `ritmo.py` hasta terminar. Caso ficticio.

Una biblioteca tiene un depósito en otra ciudad. La ida y vuelta es de 90 ms. De día hace consultas cortas, de 3 segmentos. A la noche manda una copia de 3000. La gente se queja de las dos cosas. Los datos los calculó `ritmo.py`, con el piso del RFC. Leelos como si fueran mediciones de una red: no uses como prueba lo que el simulador deja afuera, por ejemplo que ahí nunca se pierde una confirmación.

| Qué se midió | Resultado |
| --- | --- |
| 500 consultas de día | 486 tardaron 180 ms; 14 tardaron 1270 ms |
| La copia, de noche | 9180 ms; ningún segmento repetido |

Una de las consultas lentas, vista desde la biblioteca:

```text
      0.0  > SYN
     90.0  < SYN-ACK  ventana 44
     90.0  > seg 1
     90.0  > seg 2
     90.0  > seg 3
    180.0  < ack 2    ventana 44
    180.0  < ack 3    ventana 44
   1180.0  > seg 3
   1270.0  < ack 4    ventana 44
```

Un pedazo de la copia, cuando ya iba por la mitad:

```text
   4590.0  < ack 1442 ventana 30
   4590.0  > seg 1471
   4590.0  < ack 1443 ventana 30
   4590.0  > seg 1472
```

Quien lo revisó escribió este informe:

> 1. Las consultas lentas esperaron un segundo entero sin que pasara nada. Ese tiempo es el timeout de retransmisión, no el viaje.
> 2. La copia es larga, así que perdió muchos más segmentos que las consultas. Por eso tarda nueve segundos.
> 3. El segmento 3 se perdió camino al depósito: la biblioteca lo tuvo que mandar dos veces.
> 4. Conviene pagar un enlace con menos pérdidas: arregla las dos quejas.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- para la copia: cuántos segmentos hay en viaje en ese pedazo, qué los limita y cuántas idas y vueltas usó, de forma aproximada;
- para la consulta lenta: de dónde salen los 1270 ms, con la cuenta;
- un cambio para cada queja, y qué debería pasar con cada número si tenés razón. Decilo **antes** de comprobar;
- qué haría que tires tu explicación a la basura;
- qué no podés saber con estos datos.

Recién entonces comprobá tu cambio para la copia con `python3 ritmo.py medir 3000 rtt=90 ventana=30` y la ventana que hayas propuesto.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las reglas de la parte 1, de [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html) y la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Las órdenes del laboratorio, de [tc-netem(8)](https://man7.org/linux/man-pages/man8/tc-netem.8.html), [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html), [ethtool(8)](https://man7.org/linux/man-pages/man8/ethtool.8.html), [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) y [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html). Todo eso solo se enlaza. Los casos, las tablas y los programas son propios.
