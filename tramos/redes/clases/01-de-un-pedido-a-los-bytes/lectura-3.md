# Dónde terminan los datos

## Un mensaje de 3 bytes en una trama de 60

Las cabeceras dicen dónde **empiezan** los datos. Falta dónde **terminan**, y la respuesta fácil, «al final de la trama», a veces es falsa.

Ethernet pide un mínimo: después de su cabecera tiene que haber por lo menos 46 bytes. Si el paquete es más corto, el equipo que manda agrega bytes hasta llegar: lo hace su placa de red o el controlador, que es el programa del sistema que la maneja. Eso es **relleno** (*padding*). El programa que escribió el mensaje no interviene. 14 + 46 = 60, así que en una captura sin los 4 bytes de control la trama más corta que recibe un equipo suele medir 60.

Caso ficticio. El servidor contesta «si» y un fin de línea: 3 bytes. La trama 3, armada con el programa de la clase:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  001f 0067 4000 4011 b60c c000 0250 c000
0x0020:  020a c6d4 c4f4 000b 724a 7369 0a00 0000
0x0030:  0000 0000 0000 0000 0000 0000
```

¿Cómo se sabe que los ceros del final no son parte del mensaje? No porque sean ceros. Lo dice la **longitud total** de IPv4, en las posiciones 16 y 17: `001f`, 31 bytes. Cuenta **el paquete completo, con la cabecera IP incluida**, y no cuenta el relleno.

- El paquete empieza en la 14 y mide 31: 14 + 31 = 45. Lo que está desde la 45 ya no es de IP.
- 60 − 45 = 15 bytes de relleno.
- Datos: 31 − 20 de IP − 8 de UDP = 3 bytes, en las posiciones 42, 43 y 44: `73 69 0a`.

Las partes tienen que sumar la trama: 14 + 20 + 8 + 3 + 15 = 60. Es una buena prueba de que no se perdió ningún byte, pero no de que los cortes estén bien: 14 + 20 + 8 + 18 también da 60.

UDP trae además su propio campo de longitud, en sus bytes 4 y 5, que cuenta su cabecera y los datos: `000b`, 11 = 8 + 3. Coincide. TCP **no tiene** ese campo: ahí solo queda la resta desde la longitud total.

## El valor de los bytes no decide

Es tentador buscar una señal a la vista: ceros, relleno; letras, mensaje. Falla para los dos lados.

- **Un mensaje puede terminar en ceros.** Los datos son del programa, y puede mandar los bytes que quiera.
- **El relleno puede no ser ceros.** La norma de IP sobre Ethernet pide que lo sean, pero en 2003 se publicó una falla en varios controladores de placas de red: no rellenaban con ceros, y en las tramas cortas podían viajar pedazos de paquetes anteriores o de la memoria del kernel. Se registró como CVE-2003-0001.

Por eso el relleno importa en seguridad, y por dos razones distintas. Atribuirle a un programa algo que está en el relleno es un error de lectura. Pero esos bytes **viajaron de verdad**: si ahí hay algo que no debía salir, salió. Para detectarlo, se buscan tramas con bytes distintos de cero después del final del paquete. Se evita en el equipo que manda: quien rellena tiene que escribir ceros. Si no lo hace, se actualiza el controlador o el sistema. Cambiar el programa que escribió el mensaje no lo arregla.

## Dos casos en los que la cuenta no cierra

- **La trama mide menos de 60 y no tiene relleno.** Suele pasar cuando la captura se hizo en el mismo equipo que la mandó: `tcpdump` copia la trama antes de que se agregue el relleno. No falta nada del paquete.
- **El paquete dice medir más que lo que hay.** Si 14 + la longitud total se pasa del final, faltan bytes: por ejemplo, porque la captura se pidió con un máximo por trama. Lo que falta no se adivina.

En los dos, la longitud total muestra si el paquete está entero. La causa hay que buscarla en otro lado: dónde y cómo se hizo la captura, o si el campo está mal.

## Para decidir sin ayuda

Caso ficticio. Esta es la trama 4, de 60 bytes, en otra conversación del mismo servidor. Alguien anota: «TCP mandó 6 bytes vacíos».

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  0028 0068 4000 4006 b60d c000 0250 c000
0x0020:  020a 0050 c48a 0000 1388 0000 041a 5010
0x0030:  01f6 4d07 0000 0000 0000 0000
```

Antes del chequeo, sacá las cinco medidas (Ethernet, IP, TCP, datos y relleno) y escribí si la nota es correcta. La lectura no lo resuelve.

## Para llevarte

- Cada capa pone su cabecera adelante, y cada cabecera anuncia qué viene después.
- Cada límite se justifica con un tamaño fijo o con un campo de longitud. Ethernet y UDP, fijos; IPv4 y TCP, un campo contado de a 4 bytes.
- Los datos terminan donde dice la longitud total de IPv4, que incluye su cabecera, y no donde termina la trama.
- Lo que sobra es relleno, sean ceros o no. Y si faltan bytes, se dice que faltan.

> **Fuente:** el mínimo de 46 bytes, de §2.6.2 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/direct/ethernet.html); la longitud total, de su [§3.3.2](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. La longitud de UDP, del [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html). Que el relleno va en ceros y no entra en la longitud total, del [RFC 894](https://www.rfc-editor.org/rfc/rfc894.html). Que rellena el equipo que manda, del mismo §2.6.2, y que suele hacerlo la placa, de la respuesta de Ask Wireshark que se cita abajo. La falla de 2003, de la ficha de [CVE-2003-0001](https://nvd.nist.gov/vuln/detail/CVE-2003-0001) en la base del NIST. Por qué una trama propia puede verse más corta, de una respuesta en [Ask Wireshark](https://ask.wireshark.org/question/11194/tcp-ack-shows-only-54-bytes-in-wireshark/), que es de la comunidad y no documentación oficial; el máximo por trama, de la opción `-s` de [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). Todo está en inglés y solo se enlaza. Los casos y las tramas son propios.
