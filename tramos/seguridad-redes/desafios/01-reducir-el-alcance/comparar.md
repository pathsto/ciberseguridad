Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** salteá la parte 2, la del anuncio.
-->

## 1. Qué hay

- **El equipo que nadie anotó** es el de 10.91.10.77, con la MAC terminada en `53:7c`. Tiene un préstamo sin nombre (B5) y aparece en la captura (C2, C3 y C4). Hoy: buscar en qué puerto del switch está, ir a verlo y desconectarlo o aislarlo mientras se averigua de quién es.
- **Los dos servicios que sobran:** 8088 en `pedidos`, un panel de 2023 (A4), y 873 en `copias`, `rsync` (A16 y A17). Se le pregunta a Iris si alguien los usa y se apagan. Una regla en `r1` no reemplaza eso: los otros servidores de la misma subred llegarían igual.
- **El que no se alcanza desde otro equipo:** 5432 en `pedidos` (A3) o 631 en `dibujos` (A11). Escuchan en 127.0.0.1, que es el propio equipo.

## 2. El anuncio

**Probado:** la MAC `53:7c` mandó un anuncio de router con un prefijo que no es el de la fábrica (C2). `ventas` usó una dirección con ese prefijo y le mandó a esa MAC el comienzo de una conexión (C3), y volvió una respuesta (C4).

**No probado:** qué equipo es, de quién, si fue a propósito ni si alguien leyó algo.

**Dos explicaciones:** alguien enchufó un router o una notebook que comparte su conexión, sin saber lo que hacía; o alguien lo puso para que el tráfico pase por ahí. **El dato que ayuda a separarlas** es el puerto del switch donde está esa MAC, que lleva al equipo. También, quién estuvo en la oficina el martes 11 a las 16:42.

**Una medida:** que el switch acepte anuncios de router solo desde el puerto de `r1`. No cubre ARP, ni un anuncio que el switch no reconozca. Aislar puertos, vigilar los cambios o dejar a `agente` solo en su subred también valen, con lo que cada una deja afuera.

**Por qué importa para el proxy:** lo que `agente` mande por ese otro router no pasa por `r1`. Ni la lista del proxy ni el filtro lo ven.

**El objetivo 1 queda en «logrado»** con estas cosas:

- el equipo, con sus dos renglones y qué harías hoy con él; los dos servicios, con su renglón y qué harías: apagarlos, o averiguar si alguien los usa y después apagarlos; y uno que escucha solo en su equipo;
- del anuncio, lo probado separado de lo que no; dos explicaciones y el dato que las separaría; una medida con algo que no cubre; y que ni el proxy ni el filtro ven ese tráfico.<!-- con-niveles  En la versión esencial, esto no cuenta.-->

Si diste por probado un ataque, quién fue o que robaron algo, todavía no.

## 3. Hasta dónde se llega hoy

| Equipo | Desde `agente` | Por qué |
| --- | --- | --- |
| `ventas`, `diseno`, `admin` | directo | Misma subred: `r1` no ve ese tráfico |
| `pedidos`, `dibujos` | directo | D4 |
| `copias` | directo, por IPv6 | D3 dice `ip saddr` e `ip daddr`: solo mira IPv4. Por IPv6 sigue de largo y D4 acepta TCP 22 |
| `telar` | no se alcanza | Ninguna regla deja entrar a `taller` |

Son seis de siete. A `copias` se llega además pasando por `pedidos`, `dibujos` o `admin`. El equipo sin nombre también se alcanza: está en la misma subred.

**La conexión que pasa:** de `agente` a `2001:db8:91:30::33`, TCP 22. La acepta D4. El cero de D3 no prueba que el agente no haya llegado a `copias`: prueba que nada coincidió con esa regla desde el 3 de mayo.

**El objetivo 2 queda en «logrado»** si los siete están bien, si en `copias` dijiste que llega directo y por IPv6, y si tu conexión va a su dirección IPv6 y nombraste D4. Con el puerto 443, 445 u 8088 también vale: el filtro la deja pasar, aunque en `copias` nadie escucha ahí.

## 4. El plan

Uno que cumple:

```text
zona escritorio: ventas, diseno
zona agente: agente
zona admin: admin
zona taller: telar
zona servidores: pedidos, dibujos
zona copias: copias
```

| Regla | Puerto | Motivo | Dueño | Revisar |
| --- | --- | --- | --- | --- |
| `ventas` -> `pedidos` | TCP 443 | T1 | Lidia | 2027-11-15 |
| `agente` -> `pedidos` | TCP 443 | T2 | Lidia | 2027-08-16 |
| `diseno` -> `dibujos` | TCP 445 | T3 | Omar | 2027-11-15 |
| `telar` -> `dibujos` | TCP 445 | T4 | Rosa | 2027-11-15 |
| `admin` -> `pedidos`, `dibujos` y `copias` | TCP 22 | T6 | Iris | 2027-11-15 |
| `copias` -> `pedidos` y `dibujos` | TCP 22 | T7, la va a buscar | Iris | 2027-11-15 |

T5 no necesita regla: `pedidos` y `dibujos` están en la misma zona.

**La cuenta desde `agente`:** `pedidos`, directo, por TCP 443. `dibujos`, por `agente -> pedidos -> dibujos`. Nadie más: de `servidores` no sale ninguna regla. Con estas tareas no se puede bajar de dos.

**Cuatro pruebas:** tienen que pasar `agente` a `pedidos`, TCP 443, y `copias` a `dibujos`, TCP 22. Tienen que fallar `agente` a `2001:db8:91:30::33`, TCP 22, y `agente` a `pedidos`, TCP 22.

**Para revisar el tuyo,** hacé estas cuatro cosas:

1. Para cada tarea, marcá la zona en común o la regla. T6 son tres conexiones y T7, dos.
2. Desde `agente`, sumá los de su zona y los destinos de cada regla. Repetí con cada equipo nuevo. Tiene que dar `pedidos`, solo por TCP 443, y `dibujos`, pasando por él. Nadie más.
3. Al lado de cada regla, abrí todas las parejas que deja pasar. Cada una tiene que ser una tarea.
4. Mirá que cada una tenga motivo, dueño y una fecha que no pase del 13 de mayo de 2028.

Si escribiste direcciones en lugar de nombres, cada regla necesita su par por IPv6: sin él, la tarea se corta por ahí.

**Otros que también cumplen:** una zona por equipo, con una regla más para T5; `admin` y `copias` en la misma zona; `diseno` y `telar` juntos.

**Estos no:**

| Plan | Qué pasa |
| --- | --- |
| `pedidos` y `dibujos` abren la copia hacia `copias` | Queda `agente -> pedidos -> copias` |
| `copias` en la zona de `servidores` | El mismo camino, sin ninguna regla |
| `agente` con `ventas` | Se llega a `ventas`, que ninguna tarea pide |
| `telar` en la zona de `dibujos` | Queda `agente -> pedidos -> dibujos -> telar` |
| `escritorio -> servidores`, TCP 443 y 445 | `ventas` llega a `dibujos` y `diseno`, a `pedidos`: nadie lo pide |
| Sacar toda regla de `copias` | No se alcanza, y tampoco hay copia nueva |

**El objetivo 3 queda en «logrado»** si pasaste los cuatro controles, si la cuenta que escribiste es la que dan tus reglas y si tus pruebas también: las dos que tienen que pasar son tareas, y las dos que tienen que fallar no las permite tu plan. Una de estas va por IPv6.

## 5. La salida de `agente`

```text
servidor de nombres: r1
correo.bufandas.example     443     I1
api.mirlo.example           443     I2
cotizar.lanas.example       8443    I3
actualiza.equipos.example   443     I4
tarifas.fletes.example      443     I5
```

El que más se escapa es el último: toca el día 1 y la semana de la sección E va del 3 al 9.

**Lo que queda afuera:**

- **E5.** Muestra que `agente` le pidió al proxy ese nombre y que subieron unos 212 MB, una vez. No muestra qué era, quién lo quiso ni si fue un ataque. Hay que averiguarlo hoy.
- **E6.** Le preguntó nombres a un servidor de afuera, sin pasar por el de `r1`. No muestra qué programa fue.
- **E7.** Una conexión directa a una dirección. No se sabe a qué nombre. E6 y E7 muestran además que tener un proxy no obliga a usarlo.

**Los pedidos nuevos:**

| Pedido | Qué pasa |
| --- | --- |
| a) `cotizar.lanas.example:443` | Lo frena el proxy: el nombre está, con otro puerto |
| b) `tarifas.fletes.example:443` | Pasa |
| c) `correo.bufandas.example.subidas.example:443` | Lo frena el proxy: es otro nombre, de `subidas.example` |
| d) UDP 203.0.113.53:53, directo | Lo frena el filtro de `r1`. El proxy ni se entera |

**Lo que sigue abierto,** por ejemplo: un mensaje convence al agente de contestarle a un desconocido con datos de otros pedidos. Sale por `correo.bufandas.example`, que está permitido. El proxy ve ese nombre, el puerto y cuántos bytes subieron, y no el texto ni a quién va. **Un límite:** que la cuenta de correo del agente solo pueda guardar borradores. Otro camino es poner un dato corto en un nombre y preguntárselo al servidor de `r1`, que lo busca afuera. Lo limita que ese servidor le conteste solo los nombres de su lista.

**El objetivo 4 queda en «logrado»** con estas cosas:

- la lista tiene esos cinco, con su puerto, y ninguno más, y el único servidor de nombres es el de `r1`;
- de E5, E6 y E7 dijiste algo que muestran y algo que no, sin dar por hecho un robo;
- los cuatro pedidos están bien, con quién frena cada uno;
- tenés un camino que sigue abierto, qué ve el proxy en ese caso y un límite que cambia lo que el equipo o la cuenta pueden hacer.

## 6. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido.<!-- con-niveles  En la versión esencial también son los cuatro, y el 1, sin lo del anuncio.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** buscá el renglón en `salidas.txt` o seguí el camino en tu plan. Vale lo que está ahí.

**Lo que esto no demuestra:** que un router tenga cargadas esas reglas. La cuenta del plan se comprobó con un programa que sigue zonas y reglas escritas, no en una red.

> **Fuente:** el caso, el plan y las salidas son propios. Que `ip saddr` compara la dirección de origen de IPv4, y `ip6 saddr`, la de IPv6, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Aceptar anuncios solo desde el puerto previsto, del §3 del [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html). Los dos están en inglés y solo se enlazan.
