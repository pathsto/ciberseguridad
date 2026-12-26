# Desafío 1 · Encontrar por qué dos redes no se comunican y reparar el camino

Cubre las clases 1 a 5 y se resuelve con lo visto hasta la 5.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 2, 3 y 4 usan las clases 3 y 5, para profundizar: podés saltearlas. Hacé la 1, la de las dos tramas. Validá con «esencial».

Recibís el plano de dos redes, sus tablas y lo que mostró cada prueba. Buscás todas las fallas, escribís cómo se reparan y predecís qué se va a ver después de cada arreglo. Lo validás con un agente o con la página para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 1 a 5, los manuales de los comandos y una calculadora. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar entre una parte y otra, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 6 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. **Las tablas y las salidas están preparadas: las escribimos para el caso y no salen de una red que hayamos armado.** Una mapoteca digitaliza mapas en `mesa` y los guarda en dos equipos del depósito: `indice` y `planos`. `planos` es nuevo. Desde que lo pusieron, `mesa` no llega a él.

```text
   sala                 enlace A              enlace B               deposito
10.94.4.0/23         172.29.6.0/30         172.29.6.4/30          10.94.64.0/20

mesa ----------- r1 --------------- r2 --------------- r3 ----------- indice
10.94.5.37     .4.1  .6.1       .6.2  .6.5         .6.6  .64.1  |     10.94.66.12
                                                                +---- planos
                                                                      10.94.74.18
```

- El plano está bien: los prefijos y las direcciones de arriba son los que tienen que quedar.
- El enlace B admite paquetes de hasta 1452 bytes, y eso no se puede cambiar. Todos los demás tienen un MTU de 1500.
- Los tres routers reenvían. `r1` es además la salida a internet de las dos redes, y eso hoy anda.
- Los routers tienen apagados los avisos *Redirect* de ICMP, que no se vieron en las clases y no influyen en el caso.

### Las tablas

```text
r1:      10.94.4.0/23    conectada, sala
         172.29.6.0/30   conectada, enlace A
         10.94.64.0/20   por 172.29.6.2
         default         por la salida a internet

r2:      172.29.6.0/30   conectada, enlace A
         172.29.6.4/30   conectada, enlace B
         10.94.4.0/23    por 172.29.6.1
         10.94.64.0/21   por 172.29.6.6
         default         por 172.29.6.1

r3:      10.94.64.0/20   conectada, deposito
         172.29.6.4/30   conectada, enlace B
         default         por 172.29.6.5

mesa:    10.94.4.0/23    conectada        default  por 10.94.4.1
indice:  10.94.64.0/20   conectada        default  por 10.94.64.1
planos:  10.94.0.0/16    conectada        default  por 10.94.64.1
```

`r2` tiene además un filtro con una sola regla. Mira únicamente lo que **crea** el propio `r2`, no lo que reenvía:

```text
descartar ICMP tipo 3 (todos los códigos)
```

### Las pruebas

De `ping` van solo las líneas que importan.

```text
1  mesa$   ping -c 1 10.94.66.12
           64 bytes from 10.94.66.12: icmp_seq=1 ttl=61

2  mesa$   ping -c 1 10.94.74.18
           From 172.29.6.2 icmp_seq=1 Time to live exceeded

3  planos$ ping -c 1 10.94.66.12
           64 bytes from 10.94.66.12: icmp_seq=1 ttl=64

4  planos$ ping -c 1 10.94.5.37
           From 10.94.74.18 icmp_seq=1 Destination Host Unreachable

5  mesa$   ping -c 1 -M do -s 1424 10.94.66.12
           1432 bytes from 10.94.66.12: icmp_seq=1 ttl=61

6  mesa$   ping -c 1 -M do -s 1425 10.94.66.12
           (ninguna respuesta y ningún aviso)
```

**7.** Durante la prueba 4, una captura en `planos` mostró tres veces la misma línea y nada más:

```text
ARP, Request who-has 10.94.5.37 tell 10.94.74.18
```

**8.** Copiar un mapa de 6 MB de `mesa` a `indice`: la conexión se abre y la copia no avanza. Se cuelga siempre.

**9.** Durante la prueba 2, una captura en la interfaz de `r1` que da al enlace A guardó muchas tramas. Estas son dos seguidas, desde su primer byte y hasta donde termina la cabecera IPv4:

```text
trama 1   0000 5e00 5372 0000 5e00 5371 0800 4500 0054
          6b1e 4000 3f01 6c98 0a5e 0525 0a5e 4a12

trama 2   0000 5e00 5371 0000 5e00 5372 0800 4500 0054
          6b1e 4000 3e01 6d98 0a5e 0525 0a5e 4a12
```

En el enlace A, `r1` es `00:00:5e:00:53:71` y `r2` es `00:00:5e:00:53:72`. Dos campos de IPv4 que la clase 1 no pidió: la **identificación** está en los bytes 4 y 5 de la cabecera IP y no cambia mientras el paquete viaja; el **TTL** está en el byte 8.

### Lo que dicen en la mapoteca

> «`mesa` no llega a `planos` y `planos` dice que `mesa` no aparece. Los dos están mal enchufados. Con `indice` está todo perfecto».

## Qué tenés que hacer

Hay **más de una falla**. Un arreglo puede no cambiar lo que se ve en `mesa` y aun así estar bien.

1. **Las dos tramas.** De cada una: de qué equipo a qué equipo va la trama, qué IP de origen y de destino lleva, cuánto mide el paquete IP y qué TTL tiene. Después, qué muestran las dos juntas.
2. **Las fallas.** De cada una: en qué equipo está, qué línea o qué dato la causa, qué le pasa por eso al paquete y con qué prueba lo sabés. Después, contestá la frase de la mapoteca con dos pruebas de la lista.
3. **La reparación.** Un cambio por falla: en qué equipo, qué había y qué queda.
4. **La predicción.** Elegí en qué orden hacés los cambios. Después de **cada uno**, y antes del siguiente, escribí qué va a mostrar `mesa` con estas dos pruebas, y por qué:
   - `ping -c 1 10.94.74.18`
   - `ping -c 1 -M do -s 1425 10.94.74.18`

## Qué tenés que lograr

1. **Leo las tramas:** los datos de las dos son correctos y la conclusión sale de ellos.
2. **Ubico todas las fallas,** cada una con el dato que la causa y la prueba que la muestra.
3. **Mi reparación alcanza y no rompe nada.** Con todos los cambios hechos:
   - cualquier dirección de `sala` se comunica con cualquiera de `deposito`, en los dos sentidos, y no solo `mesa` con `planos`;
   - cuando un paquete no entra en el enlace B, quien lo mandó se entera;
   - lo que hoy anda, sigue andando.
4. **Mi predicción sigue el camino:** acierta qué se ve después de cada cambio, y la razón dice hasta dónde llega el paquete o su respuesta.

## Qué entregás

Un solo texto con las cuatro partes. No hace falta escribir comandos exactos: «en tal equipo, tal ruta pasa de esto a esto» alcanza.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá el tuyo, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar las cuatro partes.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta de prefijos, saltearse un equipo del camino o aprobar de más. No le creas sin mirar:

- Pedile el recorrido, equipo por equipo, con la fila que usa cada uno. Hacelo también cuando diga «logrado».
- **Una fila** la comprobás con las tablas de esta página: calculá la primera y la última dirección del prefijo y fijate si el destino está adentro.
- **Un tamaño** lo comprobás sumando las cabeceras.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las dos tramas leídas, las fallas, varias reparaciones que valen y otras que no, y qué se ve después de cada cambio en cualquier orden. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### En tu máquina virtual, si querés

Es optativo. El laboratorio de la clase 4 arma redes separadas dentro de una máquina virtual, y con esas mismas órdenes podés armar este plano y ver cada prueba. No hace falta para cumplir el desafío.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés dónde cortar las tramas.** La dirección Ethernet de destino va primero. Volvé a la [lectura 1](../../clases/01-de-un-pedido-a-los-bytes/lectura-1.md) y a la [lectura 2 de la clase 1](../../clases/01-de-un-pedido-a-los-bytes/lectura-2.md).
- **Todas las tablas te parecen bien.** Tomá un solo destino y, equipo por equipo, marcá qué filas lo incluyen, con la primera y la última dirección de cada una. Volvé a la [lectura 2 de la clase 4](../../clases/04-tabla-de-rutas/lectura-2.md).
- **No entendés por qué `planos` pregunta por `mesa` con ARP.** Fijate qué direcciones cree que están en su propia red. Volvé a la [lectura 2 de la clase 2](../../clases/02-direcciones-ip-y-prefijos/lectura-2.md).
- **Lo chico pasa y lo grande no.** Preguntate qué equipo tendría que haber avisado. Volvé a la [lectura 3 de la clase 5](../../clases/05-icmp-ttl-y-mtu/lectura-3.md).
- **Tu predicción dice «ahora anda» después del primer cambio.** Seguí también la respuesta, desde el otro extremo.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que estás.

> **Fuente:** el caso, las tablas y las salidas son propios. Los avisos de ICMP y a quién van, de [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); la identificación y el TTL, del §3.1 de [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html); los avisos *Redirect* y cómo apagarlos en Linux, de `send_redirects` en la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
