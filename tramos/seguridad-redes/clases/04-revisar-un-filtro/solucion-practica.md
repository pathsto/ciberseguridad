# Solución: el filtro de la velería

Comparala con lo tuyo después de escribirlo. Lo que dice «calculado» salió de `revisar.py`. Las órdenes de la parte optativa **no se corrieron**, y ninguna regla se cargó en un equipo.

## 1. Qué dice la guía, y qué no

| Idea | Dónde | Palabras que la sostienen |
| --- | --- | --- |
| a | §5.2.2 | *should be as specific as possible* |
| b | **no está** | el §5.5 dice que una revisión puede encontrar reglas que ya no hacen falta; no dice que un contador alcance para saberlo |
| c | §5.2.2 | *determine why a rule was made* |
| d | §5.5 | *a log should be kept of all policy decisions* |
| e | **no está** | pide revisar cada tanto; ninguna regla se apaga sola |
| f | §5.5 | *review the firewall policy at regular intervals* |

**Punto 2.** No cambia nada si ninguna conexión puede cumplir las dos reglas, o si las dos ordenan lo mismo. Cambia si hay conexiones que cumplen las dos y una acepta y la otra descarta: gana la que quede arriba. Por eso, antes de mover una por velocidad, se mira con cuáles se pisa.

**Punto 3.** Los cambios desde la última revisión: quién los hizo y en qué circunstancias.

## 2. Qué hace cada regla

| Regla | Cómo está | Por qué |
| --- | --- | --- |
| 3 | **amplia** | permite todo de `oficina` a `servidores`. Cumple P1 y P2, y además abre `copias`, los demás puertos y `moldes` para `cuentas` |
| 4 y 5 | sirven | P3, por IPv4 y por IPv6 |
| 6 y 7 | sirven | P4, por IPv4 y por IPv6. No nombran la interfaz: eso se ve en la parte 4 |
| 8 | **tapada** por la 3 | quiere descartar SSH de `oficina` a `copias`, y la 3 lo acepta antes |
| 9 | **repetida** de la 4 | todo lo que cumple la 9 cumple la 4, y las dos aceptan |
| 10 | sirve | P5. Está en cero y nadie la tapa |

**Los tres ceros,** calculados:

| Conexión | Decide |
| --- | --- |
| de `cuentas` a `copias`, 22 | `forward, regla 3`: pasa |
| de `tableta` a `pedidos`, 8080 | `forward, regla 4`: pasa |
| de `medidor` a `copias`, 9000 | `forward, regla 10`: pasa |

**La que hace falta** es la 10. `tareas.txt` dice que `medidor` guarda su medición el día 1 de cada mes. Los contadores van del 9 al 18 de marzo: **en ese rato no hubo ningún día 1**. El cero era lo esperable. Si la sacabas, te enterabas en abril.

**Entre la 4 y la 9,** la que sobra es la 9, porque está abajo. Pero la 9 está mejor escrita: nombra la red de origen. Sacar la 4 y dejar la 9 también vale.

**El tráfico sin fila:**

- `cuentas` a `moldes`, 12 conexiones. Alguien lo usa y nadie lo anotó. Le preguntaría a diseño, que responde por los moldes, y a administración, que usa `cuentas`. Si hace falta, primero va la fila, con su dueño, y después la regla. Mientras tanto, no pasa. Conviene avisarles antes de cortarlo.
- `cuentas` a `copias` por SSH, 3 conexiones. Es justo lo que la regla 8 quería impedir: muestra que la prohibición **no funcionó**. No dice quién fue ni para qué. Hay que preguntar y mirar los registros de `copias`.

**Permisos que no se vieron:** P2 por IPv4. `diseno` usó siempre IPv6 para llegar a `moldes`. La tabla pide las dos.

**Las copias de las 02:00** no tienen fila y no les hace falta: `pedidos`, `moldes` y `copias` están en la misma red, así que ese tráfico no cruza el router.

## 3 y 4. El filtro nuevo

Una solución. Con el programa da 25 de 25 y las cuatro respuestas de `check.sh` bien; `nft` no la cargó. La cadena `input` queda igual. En las seis primeras, el comentario es `"motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"`; acá va abreviado:

```text
chain forward {
    type filter hook forward priority filter; policy drop;
    iifname "oficina" ip saddr != 10.47.10.0/24 counter drop comment "…"
    iifname "oficina" ip6 saddr != 2001:db8:47:10::/64 counter drop comment "…"
    iifname "taller" ip saddr != 10.47.20.0/24 counter drop comment "…"
    iifname "taller" ip6 saddr != 2001:db8:47:20::/64 counter drop comment "…"
    iifname "servidores" ip saddr != 10.47.30.0/24 counter drop comment "…"
    iifname "servidores" ip6 saddr != 2001:db8:47:30::/64 counter drop comment "…"
    ct state established,related counter accept
    ct state invalid counter drop
    iifname "oficina" ip daddr 10.47.30.30 tcp dport 8080 counter accept comment "motivo: P1 pedidos; dueño: administración; revisar: 2027-09-15"
    iifname "oficina" ip6 daddr 2001:db8:47:30::30 tcp dport 8080 counter accept comment "motivo: P1 pedidos; dueño: administración; revisar: 2027-09-15"
    iifname "oficina" ip saddr 10.47.10.21 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: 2027-09-15"
    iifname "oficina" ip6 saddr 2001:db8:47:10::21 ip6 daddr 2001:db8:47:30::20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: 2027-09-15"
    iifname "taller" ip daddr 10.47.30.30 tcp dport 8080 counter accept comment "motivo: P3 ver qué se cose; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip6 daddr 2001:db8:47:30::30 tcp dport 8080 counter accept comment "motivo: P3 ver qué se cose; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip saddr 10.47.20.31 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P4 bajar moldes; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip6 saddr 2001:db8:47:20::31 ip6 daddr 2001:db8:47:30::20 tcp dport 8443 counter accept comment "motivo: P4 bajar moldes; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip saddr 10.47.20.33 ip daddr 10.47.30.40 tcp dport 9000 counter accept comment "motivo: P5 medición, día 1 de cada mes; dueño: depósito; revisar: 2027-05-03"
}
```

Hay otras que también valen: la red de origen en cada permiso en lugar de las seis primeras; `fib saddr . iif oif missing drop` en una cadena `prerouting`, que le pregunta a la tabla de rutas; política `accept` con un `drop` al final; o la regla 8 conservada **arriba** de los permisos.

- **La regla 8** ya no hace falta: con la 3 achicada, la política descarta SSH a `copias`, también por IPv6, que la 8 no miraba.
- **La fecha de P5,** 3 de mayo, deja pasar dos días 1. Si el contador sigue en cero entonces, sí hay algo para averiguar.
- **La prueba.** Antes, 17 de 25: pasan las 11 necesarias y también 8 de las 14 que no. Fallan las cuatro de `oficina` a servicios que no le tocan y las cuatro con un origen imposible. Después, 25 de 25.
- **Sin una regla de IPv6** falla el permiso de esa regla, y solo por IPv6. Quien pruebe por IPv4 no lo nota.

**Los orígenes imposibles.** Con las reglas de hoy pasan las cuatro conexiones del punto 1. Con las tuyas depende de cómo las escribiste: `iifname "taller" ip daddr 10.47.30.30 …` acepta la que dice venir de `diseno`, porque no mira el origen; y si dejaste la 6 como estaba, sin interfaz, acepta por `oficina` la que dice venir de `corte`. Las reglas de origen van **primero** para que ningún permiso decida antes, tampoco el de `established`. El comprobador prueba solo conexiones nuevas: si las pusiste debajo de esa, no te lo va a decir.

**Un equipo de `taller` con la dirección de `corte`** llega a `moldes`. Las dos direcciones son de la misma red y el router no las distingue. Ninguna regla de este filtro lo evita: haría falta controlar qué equipo se conecta en cada puerto del switch, o que `moldes` pida una credencial.

**La vuelta.** Una versión:

```sh
sudo sh -c '(echo flush ruleset; nft -s list ruleset) > /root/antes.nft'   # lo de hoy, listo para reemplazar
sudo less /root/antes.nft                                                  # están mis reglas, no solo la primera línea
sudo nft -c -f /root/antes.nft                                             # la copia se puede volver a cargar
sudo sh -c '(echo flush ruleset; cat trabajo/reglas.nft) > /root/nuevo.nft'
sudo nft -c -f /root/nuevo.nft                                             # revisa sin cambiar nada
sudo systemd-run --on-active=5min /usr/sbin/nft -f /root/antes.nft         # vuelve solo en unos cinco minutos
sudo nft -f /root/nuevo.nft                                                # carga lo nuevo
```

Primero probaría una conexión **nueva** de SSH de `diseno` al router, porque sin esa no puedo arreglar nada. Después, P1, P2, P3 y P4 por la familia que más se usa, y enseguida por la otra. Si falla una necesaria, dejo que vuelva. Si andan, cancelo el temporizador. Lo que no se ve ese día es la tarea del día 1: pruebo una conexión desde `medidor` a `copias`, 9000, y anoto el 2 de abril para mirar el contador y si la medición llegó.

**Lo que esto no demuestra:** que `nft` acepte el archivo, que los servidores contesten ni que la tabla esté completa.

## 5. El informe de la fábrica de hielo

**Punto por punto.**

1. **Era cierto con el filtro de antes y dejó de serlo.** Estaban en cero porque la 3 decidía antes: la 4, tapada; la 5, repetida. Al achicar la 3, la 4 pasa a decidir. Descarta todo lo de `planta` a `etiquetas` por el 9100, y está arriba de la 5, que lo permitía para `balanza`.
2. **La prueba es buena y la conclusión es más grande que la prueba.** Muestra H1 por IPv4. No muestra H1 por IPv6, que ahora no tiene ninguna regla, ni H2.
3. **No se sigue.** El contador dice que se usan, no quién las usa. Las dos permiten a todo `despacho`, y H3 pide solo `mostrador`: `reparto` también entra.
4. **Falso por dos lados.** `ip saddr` no ve IPv6: un paquete de IPv6 con la dirección de `camara` entra por `despacho` y lo acepta la regla de H3. Y dentro de `despacho`, `reparto` puede usar la dirección de `mostrador`: ninguna regla de origen lo ve.
5. **Guardó bien y le falta una línea.** Sin `flush ruleset`, las reglas viejas se agregan detrás de las nuevas. La que corta a `balanza` queda arriba y sigue cortando: justo la falla que lo haría volver.

**Mañana.** `balanza` no imprime etiquetas: la descarta la regla que era la 4, ahora la 5 de la lista nueva. `camara` deja de anotar por IPv6: la descarta la política. Si `camara` prueba por la otra familia cuando una falla, puede que nadie lo note enseguida.

**Los cambios, en orden.** Primero lo que corta el trabajo:

| Cambio | Prueba | Qué espero |
| --- | --- | --- |
| 1. Sacar la vieja 4 | `balanza` a `etiquetas`, 9100, y `camara` al mismo lugar | la primera pasa y la segunda no: la política alcanza |
| 2. Agregar H1 por IPv6 | `camara` a `temperaturas`, 8443, por IPv6 | pasa |
| 3. Nombrar a `mostrador` en las dos de H3 | `mostrador` y `reparto` a `temperaturas`, por las dos familias | pasa el primero y no el segundo |
| 4. Los orígenes imposibles por IPv6, y las otras dos interfaces | por `despacho`, con la dirección de `camara`, por IPv6 | no pasa. Desde el cambio 3 ya no pasaba: esta regla lo cuenta y cubre lo que se agregue |
| 5. `flush ruleset` en `antes.nft` | `nft -c -f antes.nft` | ningún error. Que sea lo de antes se comprueba cargándolo en una red de prueba |

Pasar la vieja 5 arriba de la 4 también arregla el primero.

**Me haría cambiar de idea** que las reglas cargadas fueran otras, o que hubiera otra cadena mirando lo mismo. **No se puede saber** si `camara` usa IPv6 todos los días, quién hizo las 283 conexiones de `despacho` ni para qué se escribió la regla 4.

**Calculado:** el filtro de antes da 5 de 11, y el del informe, 6 de 11. El número sube y la fábrica queda peor: antes pasaba todo lo necesario y ahora fallan dos. Con los cambios 1, 2 y 3 ya da 11 de 11.
