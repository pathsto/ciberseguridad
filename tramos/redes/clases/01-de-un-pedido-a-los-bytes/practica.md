# Marcar los límites de una trama

**Ayuda permitida: documentación** en las partes 1 a 3: los textos de la clase, el libro que se enlaza y el manual de `tcpdump`. Sirve para buscar qué mide un campo, no para que un programa te dé los cortes. En la parte 4, **sin ayuda**: solo con tu tabla de campos. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Las cuentas van a mano, en papel o en un archivo de texto; podés usar una calculadora común para sumar y multiplicar.

Las tramas de esta práctica las armó un programa publicado, `tramas.py`, con direcciones reservadas para ejemplos. No se capturaron en ninguna red, y nada de lo que vas a hacer captura tráfico ni abre conexiones.

Hace falta una terminal con Bash y Python 3 solo para la parte 3. Sirve la máquina virtual de Arquitectura. Si no tenés, esa parte trae una ronda impresa.

**Si una cuenta no cierra, no la fuerces.** Volvé al primer límite que no puedas justificar con un tamaño fijo o con un campo, y seguí desde ahí. Revisá primero si te corriste una posición o si olvidaste que un campo cuenta de a 4 bytes.

## 1. Tu tabla de campos (20 min)

1. **Antes de abrir nada**, dibujá de memoria la trama del pedido como una tira dividida en cuatro partes, con lo que mide cada una.
2. En [Computer Networks: A Systems Approach, §1.3.2](https://book.systemsapproach.org/foundation/architecture.html), leé «Encapsulation», en inglés. Usa dos protocolos inventados, RRP y HHP. Anotá con tus palabras qué ve el programa que recibe y qué no ve. ¿Tu dibujo coincide con el orden del libro?
3. En [§3.3.2, «Packet Format»](https://book.systemsapproach.org/internetworking/basic-ip.html), buscá los campos HLen y Length. ¿En qué unidad cuenta cada uno? ¿Cuál incluye la cabecera?
4. Escribí en una hoja tu tabla de campos, con cinco filas: tipo de Ethernet, IHL, longitud total, protocolo y el campo de TCP que dice cuánto mide su cabecera. Para cada una: desde dónde se cuenta, en qué posición está y en qué unidad.

Si la página del libro no abre, armá la tabla del punto 4 con las lecturas 1 y 2 y anotá qué preguntas quedaron sin cotejar.

**Para retomar:** guardá la tabla. Es lo único que necesitás para el resto.

## 2. Dos tramas a mano (35 min)

**Trama 5**, 105 bytes. El servidor de la ferretería contesta un pedido de otra conversación:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  005b 0069 4000 4006 b5d9 c000 0250 c000
0x0020:  020a 0050 c489 0000 1388 0000 041a 5018
0x0030:  01f6 7cba 0000 4854 5450 2f31 2e31 2032
0x0040:  3030 204f 4b0d 0a43 6f6e 7465 6e74 2d4c
0x0050:  656e 6774 683a 2031 320d 0a0d 0a74 6f72
0x0060:  6e69 6c6c 6f20 3130 0a
```

**Trama 6**, 60 bytes:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4600
0x0010:  0025 006a 4000 4011 20ff c000 0250 c000
0x0020:  020a 9404 0000 c6d4 c4f4 000d d72d 6861
0x0030:  7920 3700 0000 0000 0000 0000
```

1. **Predecí primero.** Solo con el largo de cada trama, ¿cuál puede tener relleno y cuál no? ¿Por qué no podés afirmar que la de 60 lo tiene?
2. Para cada trama, hacé una tabla con una fila por parte (Ethernet, IP, transporte, datos, relleno) y cuatro columnas: dónde empieza, cuánto mide, **qué la justifica** y los bytes en los que te basaste, con su posición.
3. Sumá las partes. Tiene que dar el largo de la trama.
4. Pasá a texto los primeros cuatro bytes de datos de cada una. Las letras de la `a` a la `o` van de `61` a `6f`, y de la `p` a la `z`, de `70` a `7a`. Las mayúsculas, igual, desde `41` y desde `50`. Los números del 0 al 9 van de `30` a `39`, `20` es un espacio y `0d 0a`, un fin de línea. ¿Tiene sentido lo que leíste? ¿Qué verías si te hubieras corrido un byte?
5. Compará con lo que leyó `tcpdump`, en el **listado A**, al final de la práctica. En la trama 6, la palabra `length` aparece tres veces, con tres números distintos. Explicá qué mide cada uno y con qué resta se llega de uno al otro. Después encontrá los mismos tres en la trama 5.

**Para retomar:** guardá las dos tablas y la explicación de los tres `length`.

## 3. Una ronda nueva (30 min)

Cada ronda tiene cuatro tramas distintas, en otro orden.

1. Si todavía no tenés el material, descargalo con `git clone https://github.com/pathsto/ciberseguridad.git`. Desde la carpeta `ciberseguridad`:

   ```sh
   cd tramos/redes/labs/01-bytes-que-viajan
   bash preparar.sh
   ```

2. Abrí `trabajo/tramas.txt`. Marcá a mano los límites de cada trama, con su justificación en tu hoja. No abras `tramas.py`: adentro está la cuenta hecha.
3. Completá `trabajo/respuestas.txt`: seis números por trama, que son las cinco medidas y la posición del primer byte de datos.
4. **Antes de comprobar**, anotá en qué trama tenés más dudas y por qué. Después corré `bash check.sh`. Dice qué medida no coincide, pero no cuál es la correcta.
5. Si algo no coincide, encontrá primero **qué supusiste** y escribilo. Recién después corregí.

El verificador mira solo los números. No sabe si justificaste cada límite: eso lo revisás vos.

**Si algo falla.** Si `preparar.sh` dice que `trabajo` ya existe, tenés una ronda empezada: seguí con esa o cambiale el nombre a la carpeta. Si dice que no encuentra `python3`, usá la ronda impresa.

**Sin Python:** hacé la ronda impresa del **listado B**, con las mismas seis columnas. Las medidas están en la solución: no la abras antes de guardar tu resultado.

**Para retomar:** guardá `respuestas.txt` y la lista de lo que supusiste mal.

## 4. El informe de Iván (30 min)

Sin ayuda y en papel: podés usar tu tabla de campos y nada más. Caso ficticio.

En el consultorio de Nora hay una pantalla que muestra los turnos y un aparato que mide el nivel de un tanque de agua. Los dos mandan mensajes a un servidor del consultorio. Iván revisó una captura hecha en ese servidor, eligió dos tramas de 60 bytes y escribió:

> **Trama 7.** La pantalla manda una clave sin cifrar junto con cada turno: al final del mensaje se lee «clave=olm». Es una falla del programa de la pantalla. Hay que pedir que la saquen del mensaje, y con eso queda resuelto.
>
> **Trama 8.** El aparato manda «nivel 4». Lo que sigue es relleno, porque son todos ceros: quien hace el programa del servidor los puede ignorar.

```text
Trama 7
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  0024 006b 4000 4011 b603 c000 020a c000
0x0020:  0250 c54e c6de 0010 6809 7475 726e 6f20
0x0030:  3138 2063 6c61 7665 3d6f 6c6d

Trama 8
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  002e 006c 4000 4011 b5f8 c000 020a c000
0x0020:  0250 c54f c6df 001a 6a40 6e69 7665 6c20
0x0030:  3400 0000 0000 0000 0000 0000
```

En el ejemplo, los dos aparatos salen con las mismas direcciones de origen, la IP y la Ethernet: tomalo como una simplificación. Entregá:

- las medidas de las dos tramas, con la razón de cada límite;
- un dictamen de cada párrafo: qué sostiene la evidencia, qué no y qué quedó mal explicado;
- qué harías ahora con cada caso, y qué no alcanza con hacer;
- qué no podés saber con estas dos tramas, y qué mirarías para averiguarlo.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Listados

**Listado A.** Salida real de `tcpdump` 4.99.1, corrido con `tcpdump -nn -t -e -v -r captura.pcap` sobre el archivo que armó `tramas.py`. Están las tramas 5 y 6. Si tenés `tcpdump`, podés repetirlo con `clase/captura.pcap`, en la carpeta del laboratorio.

```text
00:00:5e:00:53:50 > 00:00:5e:00:53:0a, ethertype IPv4 (0x0800), length 105: (tos 0x0, ttl 64, id 105, offset 0, flags [DF], proto TCP (6), length 91)
    192.0.2.80.80 > 192.0.2.10.50313: Flags [P.], cksum 0x7cba (correct), seq 5000:5051, ack 1050, win 502, length 51: HTTP, length: 51
    HTTP/1.1 200 OK
    Content-Length: 12

    tornillo 10
00:00:5e:00:53:50 > 00:00:5e:00:53:0a, ethertype IPv4 (0x0800), length 60: (tos 0x0, ttl 64, id 106, offset 0, flags [DF], proto UDP (17), length 37, options (RA))
    192.0.2.80.50900 > 192.0.2.10.50420: UDP, length 5
```

**Listado B.** Ronda impresa, para quien no pueda correr Python. Es la que arma `bash preparar.sh 1`.

```text
Trama 1, 67 bytes
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4600
0x0010:  0035 2f6e 4000 4011 f1ea c000 0250 c000
0x0020:  020a 9404 0000 dd68 d244 001d 0395 636c
0x0030:  6176 6f20 6361 626c 6520 6361 626c 6520
0x0040:  3437 0a

Trama 2, 60 bytes
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  001e 7eac 4000 4011 37c8 c000 0250 c000
0x0020:  020a feaa e5bc 000a 22a2 7475 0000 0000
0x0030:  0000 0000 0000 0000 0000 0000

Trama 3, 60 bytes
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  0028 241a 4000 4006 925b c000 0250 c000
0x0020:  020a 0050 f517 0000 1388 0000 041a 5010
0x0030:  01f6 1c7a 0000 0000 0000 0000

Trama 4, 97 bytes
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  0053 ce31 4000 4006 e818 c000 020a c000
0x0020:  0250 c02b 0050 0000 03e8 0000 1388 5018
0x0030:  01f6 dc78 0000 4745 5420 2f66 6f63 6f2e
0x0040:  7478 7420 4854 5450 2f31 2e31 0d0a 486f
0x0050:  7374 3a20 666f 636f 2e74 6573 740d 0a0d
0x0060:  0a
```

> **Fuente:** las lecturas de la parte 1 son de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/), de Larry Peterson y Bruce Davie, y las opciones de `tcpdump`, de su [manual](https://www.tcpdump.org/manpages/tcpdump.1.html); las dos, en inglés y solo como enlace. Las consignas, las tramas y los casos son propios.
