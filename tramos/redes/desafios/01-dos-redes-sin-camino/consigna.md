Recibís el plano de dos redes, sus tablas y lo que mostró cada prueba. Buscás todas las fallas, escribís cómo se reparan y predecís qué se va a ver después de cada arreglo.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 2, 3 y 4 usan las clases 3 y 5, para profundizar: podés saltearlas. Hacé la 1, la de las dos tramas, que es la del objetivo 1.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 5, los manuales de los comandos y una calculadora. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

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
3. **La reparación.** Un cambio por falla: en qué equipo, qué había y qué queda. Con todos los cambios hechos:
   - cualquier dirección de `sala` se comunica con cualquiera de `deposito`, en los dos sentidos, y no solo `mesa` con `planos`;
   - cuando un paquete no entra en el enlace B, quien lo mandó se entera;
   - lo que hoy anda, sigue andando.
4. **La predicción.** Elegí en qué orden hacés los cambios. Después de **cada uno**, y antes del siguiente, escribí qué va a mostrar `mesa` con estas dos pruebas, y por qué:
   - `ping -c 1 10.94.74.18`
   - `ping -c 1 -M do -s 1425 10.94.74.18`

## Qué entregás

Un solo texto con las cuatro partes. No hace falta escribir comandos exactos: «en tal equipo, tal ruta pasa de esto a esto» alcanza.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las dos tramas leídas, las fallas, varias reparaciones que valen y otras que no, y qué se ve después de cada cambio en cualquier orden.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un dato de una trama:** contá los bytes desde el comienzo de su cabecera y pasá el valor a decimal si hace falta.
   - **Una fila:** calculá la primera y la última dirección del prefijo, con las tablas de esta página, y fijate si el destino está adentro.
   - **Un tamaño:** sumá las cabeceras.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuenta solo el objetivo 1.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.<!-- con-niveles  En la esencial, solo la parte 1.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta de prefijos, saltearse un equipo del camino o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile el recorrido, equipo por equipo, con la fila que usa cada uno. Hacelo también cuando diga «logrado».
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu máquina virtual, si querés

Es optativo. El laboratorio de la clase 4 arma redes separadas dentro de una máquina virtual, y con esas mismas órdenes podés armar este plano y ver cada prueba. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés dónde cortar las tramas.** La dirección Ethernet de destino va primero. Volvé a la [lectura 1](../../clases/01-de-un-pedido-a-los-bytes/lectura-1.md) y a la [lectura 2 de la clase 1](../../clases/01-de-un-pedido-a-los-bytes/lectura-2.md).
- **Todas las tablas te parecen bien.** Tomá un solo destino y, equipo por equipo, marcá qué filas lo incluyen, con la primera y la última dirección de cada una. Volvé a la [lectura 2 de la clase 4](../../clases/04-tabla-de-rutas/lectura-2.md).
- **No entendés por qué `planos` pregunta por `mesa` con ARP.** Fijate qué direcciones cree que están en su propia red. Volvé a la [lectura 2 de la clase 2](../../clases/02-direcciones-ip-y-prefijos/lectura-2.md).
- **Lo chico pasa y lo grande no.** Preguntate qué equipo tendría que haber avisado. Volvé a la [lectura 3 de la clase 5](../../clases/05-icmp-ttl-y-mtu/lectura-3.md).
- **Tu predicción dice «ahora anda» después del primer cambio.** Seguí también la respuesta, desde el otro extremo.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, las tablas y las salidas son propios. Los avisos de ICMP y a quién van, de [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); la identificación y el TTL, del §3.1 de [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html); los avisos *Redirect* y cómo apagarlos en Linux, de `send_redirects` en la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
