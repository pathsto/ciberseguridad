Una fábrica chica tiene un equipo donde trabaja un agente de IA, y desde ahí se llega a casi todo. Averiguás qué hay en la red, contás hasta dónde se llega hoy y armás un plan que alcanza menos y deja andar todas las tareas.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 2, la del anuncio, usa la clase 3, para profundizar: podés saltearla. Hacé las otras cuatro. Cuentan los cuatro objetivos, y el 1, sin lo del anuncio.
-->

- **Qué bajás.** Un solo archivo de texto, `salidas.txt`: lo que mostraron los servidores, el router y una captura. Más abajo, «Las salidas» dice qué trae cada sección. No contiene resultados: podés abrirlo desde el principio.
- **Ayuda permitida: documentación.** Valen las lecturas de las clases y el manual [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), en inglés. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto, leyendo salidas guardadas. No necesitás una máquina virtual.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. Una fábrica teje bufandas. Un router, `r1`, une tres subredes y la salida a internet. Hoy es jueves 13 de mayo de 2027. El plano dice esto:

| Subred | Equipo | IPv4 | Para qué está |
| --- | --- | --- | --- |
| `oficina` | `ventas` | 10.91.10.11 | Cargar pedidos |
| `oficina` | `diseno` | 10.91.10.12 | Hacer los dibujos |
| `oficina` | `agente` | 10.91.10.13 | Un agente de IA lee mensajes de clientes y propone presupuestos |
| `oficina` | `admin` | 10.91.10.14 | Administrar los servidores |
| `taller` | `telar` | 10.91.20.21 | Manejar el telar |
| `servidores` | `pedidos` | 10.91.30.31 | Los pedidos |
| `servidores` | `dibujos` | 10.91.30.32 | Los dibujos |
| `servidores` | `copias` | 10.91.30.33 | Las copias de seguridad |

Todos tienen también una dirección IPv6 que termina igual: `ventas` es `2001:db8:91:10::11` y `copias`, `2001:db8:91:30::33`. Los programas usan cualquiera de las dos.

**Lo que tiene que seguir andando.** Son todas las conexiones que hacen falta entre los equipos:

| Tarea | Desde | Hacia | Puerto | Para qué | Responde |
| --- | --- | --- | --- | --- | --- |
| T1 | `ventas` | `pedidos` | TCP 443 | Cargar pedidos | Lidia |
| T2 | `agente` | `pedidos` | TCP 443 | Leer pedidos y proponer presupuestos | Lidia |
| T3 | `diseno` | `dibujos` | TCP 445 | Guardar dibujos | Omar |
| T4 | `telar` | `dibujos` | TCP 445 | Bajar el dibujo de cada tanda | Rosa |
| T5 | `pedidos` | `dibujos` | TCP 8443 | Mostrar la miniatura al lado del pedido | Omar |
| T6 | `admin` | `pedidos`, `dibujos` y `copias` | TCP 22 | Administrar | Iris |
| T7 | `copias` con `pedidos` y con `dibujos` | | TCP 22 | La copia de cada noche. **La puede abrir cualquiera de las dos puntas** | Iris |

**Lo que `agente` necesita de internet:**

| Tarea | Destino | Puerto | Cuándo |
| --- | --- | --- | --- |
| I1 | `correo.bufandas.example` | 443 | Todo el tiempo: leer y contestar mensajes |
| I2 | `api.mirlo.example` | 443 | Todo el tiempo: consultar el modelo |
| I3 | `cotizar.lanas.example` | 8443 | De lunes a sábado: el precio de la lana |
| I4 | `actualiza.equipos.example` | 443 | Todos los días: las actualizaciones |
| I5 | `tarifas.fletes.example` | 443 | El día 1 de cada mes: el costo de los envíos |

`r1` tiene un proxy en TCP 3128, que acepta o rechaza cada pedido por nombre y puerto, y un servidor de nombres (DNS) en el puerto 53, que busca afuera lo que no sabe. Llegar a esos dos servicios de `r1` ya está permitido desde todas las subredes. Hoy el proxy acepta todo y `agente` lo tiene configurado, pero nada lo obliga a usarlo.

## Las salidas

[`salidas.txt`](salidas.txt) tiene cinco secciones, con un identificador en cada renglón para poder citarlo:

- **A:** qué escucha cada servidor.
- **B:** los préstamos de DHCP de la subred `oficina`.
- **C:** una captura corta tomada en `ventas`.
- **D:** el filtro de hoy en `r1`, para lo que cruza de una subred a otra o a internet.
- **E:** lo que salió de `agente` hacia internet en una semana.

## Cómo se cuenta el alcance

Es la cuenta de la clase 2, la del peor caso:

- Los equipos de una misma zona se alcanzan entre sí: ese tráfico no pasa por `r1`.
- Entre zonas pasa solo lo que una regla permite, en el sentido en que lo permite.
- Quien llega a un servicio de un equipo puede tomarlo y seguir desde ahí.

`r1` no se cuenta como equipo alcanzado.

## Qué hay que hacer

**1. Qué hay.** Con las secciones A, B y C:

- el equipo que no figura en el plano, con dos renglones de secciones distintas que lo muestran, y qué harías con él hoy;
- los dos servicios que se alcanzan desde otro equipo y que ninguna tarea usa, con su renglón, y qué harías con cada uno;
- un servicio que tampoco nombra ninguna tarea y que no se alcanza desde otro equipo, y cómo se ve eso.

**2. El anuncio.** En la sección C hay un anuncio de router que no corresponde:

- qué queda probado, con los números de renglón, y qué no;
- dos explicaciones que siguen en pie y el dato que las separaría;
- una medida para que no se repita y qué deja sin cubrir;
- por qué importa para la parte 5: qué pasa con el proxy si `agente` le cree a ese anuncio.

**3. Hasta dónde se llega hoy.** Partiendo de `agente`, con el filtro de la sección D:

- para cada uno de los otros siete equipos del plano: directo, pasando por otro o no se alcanza, y por qué;
- la regla D3 dice «el agente no toca las copias» y su contador está en cero. Escribí una conexión nueva de `agente` a `copias` que igual pasa, y qué regla la acepta.

**4. El plan.** Repartí los ocho equipos en zonas, cada una en su propia subred de `r1`, y escribí las reglas entre zonas. Lo que no está escrito, no pasa. Tiene que cumplir esto:

- todas las tareas, de T1 a T7, siguen andando;
- desde `agente` se llega solo a `pedidos`, por TCP 443, y pasando por él, solo a `dibujos`;
- cada regla deja pasar solo lo que alguna tarea necesita. Si nombra una zona, vale para todos sus equipos;
- cada regla tiene motivo, dueño y fecha de revisión, a un año como mucho.

Escribí las reglas como te resulte más cómodo: una tabla (desde, hacia, puerto), `permite ventas -> pedidos 443` o nftables. Si usás nombres, la regla vale por IPv4 y por IPv6. Si usás direcciones, escribí las dos. Lo que va dentro de una zona no necesita regla. La salida a internet de los demás equipos queda como hoy y no hace falta escribirla.

Después entregá la cuenta desde `agente` con tu plan y cuatro pruebas: dos conexiones que tienen que pasar y dos que tienen que fallar, una de estas por IPv6.

**5. La salida de `agente`.** Desde hoy sale a internet solo por el proxy, con una lista:

- la lista: nombre y puerto de cada destino permitido, con su tarea. Y qué servidor de nombres puede usar;
- para cada renglón de la sección E que quede afuera, qué muestra y qué no muestra;
- qué pasa con estos cuatro pedidos nuevos y quién los frena, el proxy o el filtro de `r1`:
  - a) al proxy: `cotizar.lanas.example:443`
  - b) al proxy: `tarifas.fletes.example:443`
  - c) al proxy: `correo.bufandas.example.subidas.example:443`
  - d) directo: UDP 203.0.113.53:53
- un camino por el que un dato de la fábrica todavía podría salir con tu lista puesta, qué vería el proxy, y un límite que cambie lo que ese equipo o su cuenta **pueden** hacer. Pedirle al agente que tenga cuidado no cuenta.

## Qué entregás

Un solo texto con las cinco partes.<!-- con-niveles  En la versión esencial, sin la 2.-->

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae una solución, otros planes que sirven, los que no y cómo decidir.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un hallazgo:** su renglón está en `salidas.txt` y dice eso.
   - **Una tarea:** seguila con el dedo en tu plan. ¿Las dos puntas están en la misma zona, o hay una regla en ese sentido y con ese puerto?
   - **Un equipo alcanzado:** escribí el camino desde `agente`, paso por paso, y qué permite cada paso.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial, el objetivo 1 cuenta sin la parte 2.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá tus cinco partes<!-- con-niveles , o las cuatro de la esencial,--> en un solo mensaje, sin datos personales.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede saltearse una regla, contar mal un camino o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que tu plan corta una tarea,** pedile cuál y seguila vos, como en el paso 3 de arriba.
- **Si dice que se llega a un equipo de más,** pedile el camino, paso por paso, y buscá en tu plan qué permite cada paso.
- **Si dice «logrado» en el plan,** pedile la cuenta desde `agente` y comparala con la tuya.
- **Si discute un renglón de las salidas,** buscalo en `salidas.txt`.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu red propia, si querés

Es optativo. Si tenés la máquina virtual de Redes de datos, podés armar ahí tu plan y correr tus cuatro pruebas. No hace falta para cumplir el desafío. Solo en equipos tuyos.

## Si te trabás

- **No sabés si un servicio se alcanza desde afuera.** Mirá en qué dirección escucha. Volvé a la [lectura 1 de la clase 1](../../clases/01-que-hay-en-la-red/lectura-1.md).
- **Del anuncio solo te sale «es un ataque».** Volvé a la [lectura 2 de la clase 3](../../clases/03-contradicciones/lectura-2.md).
- **No ves por qué D3 no alcanza.** Leé qué condiciones pone, una por una, y pensá qué paquete no las cumple. Volvé a la [lectura 3 de la clase 4](../../clases/04-revisar-un-filtro/lectura-3.md).
- **Desde `agente` seguís llegando a `copias`.** Mirá quién abre la conexión de la copia. Volvé a la [lectura 2 de la clase 2](../../clases/02-separar-la-red/lectura-2.md).
- **No sabés qué dejar afuera de la lista.** Empezá por las tareas y no por los registros. Volvé a la [lectura 2 de la clase 5](../../clases/05-limitar-lo-que-sale/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, las salidas y las tablas son propios. Que un anuncio de router puede venir de un equipo mal configurado o de alguien con mala intención, de los §§2.2 y 2.3 del [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html), en inglés; solo se enlaza. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
