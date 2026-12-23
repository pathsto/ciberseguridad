# Una resolución de referencia

Las medidas salen de los bytes, y las comprobó también el programa que armó las tramas. Si alguna tuya no coincide, buscá el primer límite distinto: los que siguen suelen arrastrar ese error.

## 1. Tu tabla de campos

| Campo | Desde dónde se cuenta | Posición | Unidad |
| --- | --- | --- | --- |
| Tipo | La trama | 12 y 13 | Es un código, no una medida |
| IHL | La cabecera IP | 0, segunda cifra | Grupos de 4 bytes |
| Longitud total | La cabecera IP | 2 y 3 | Bytes, con la cabecera incluida |
| Protocolo | La cabecera IP | 9 | Es un código, no una medida |
| Largo de la cabecera de TCP | La cabecera TCP | 12, primera cifra | Grupos de 4 bytes |

En el libro, el programa que recibe ve **exactamente** el mensaje que se mandó y ninguna de las cabeceras. HLen cuenta de a 32 bits, que son 4 bytes, y Length cuenta bytes e incluye la cabecera.

## 2. Dos tramas a mano

**La predicción.** La de 105 no tiene relleno: ya supera el mínimo de 60. La de 60 puede tenerlo, pero también puede llevar un paquete de exactamente 46 bytes. Hay que mirar la longitud total.

**Trama 5:**

| Parte | Empieza | Mide | Justificación | Bytes |
| --- | --- | --- | --- | --- |
| Ethernet | 0 | 14 | Tamaño fijo; el tipo anuncia IPv4 | `0800` en 12 y 13 |
| IPv4 | 14 | 20 | IHL 5 × 4; el protocolo anuncia TCP | `45` en 14, `06` en 23 |
| TCP | 34 | 20 | Su byte 12: 5 × 4 | `50` en 46 |
| Datos | 54 | 51 | 91 − 20 − 20 | `005b` en 16 y 17 |
| Relleno | — | 0 | 14 + 91 = 105, el largo de la trama | — |

Los datos empiezan con `48 54 54 50`: `HTTP`. Acá TCP mide 20, y en la trama del pedido medía 32: por eso se lee el campo.

**Trama 6:**

| Parte | Empieza | Mide | Justificación | Bytes |
| --- | --- | --- | --- | --- |
| Ethernet | 0 | 14 | Tamaño fijo; el tipo anuncia IPv4 | `0800` en 12 y 13 |
| IPv4 | 14 | 24 | IHL 6 × 4; el protocolo anuncia UDP | `46` en 14, `11` en 23 |
| UDP | 38 | 8 | Tamaño fijo | — |
| Datos | 46 | 5 | 37 − 24 − 8 | `0025` en 16 y 17 |
| Relleno | 51 | 9 | 14 + 37 = 51, y la trama llega a 60 | — |

Los primeros cuatro datos son `68 61 79 20`: «hay» y un espacio; el quinto es `37`, un 7. Si te corriste un byte para adelante, leíste «ay 7»: también parece texto. Que se lea algo no prueba el corte. La longitud de UDP, `000d`, son 13 = 8 + 5, y confirma la cuenta por otro camino.

**Los tres `length`.** En la trama 6 dicen 60, 37 y 5. El primero es la trama, el segundo, el paquete IP con su cabecera, y el tercero, los datos de UDP. De 60 a 37 se restan 14 de Ethernet y 9 de relleno. De 37 a 5, 24 de IP y 8 de UDP. En la trama 5 dicen 105, 91 y 51: 14 de Ethernet y 0 de relleno; después, 20 y 20. (En esa trama hay un cuarto, al final de la línea: repite los datos, vistos como HTTP. Y `Content-Length` es texto que escribió el servidor.) `tcpdump` no escribe «relleno» en ningún lado: aparece en la diferencia.

## 3. Una ronda nueva

Tu ronda sale al azar entre miles, así que acá no está su resultado: la prueba es `check.sh`. Estas son las medidas de la **ronda impresa**:

| Trama | Ethernet | IP | Transporte | Datos | Relleno | Primer dato |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 14 | 24 | 8 (UDP) | 21 | 0 | 46 |
| 2 | 14 | 20 | 8 (UDP) | 2 | 16 | 42 |
| 3 | 14 | 20 | 20 (TCP) | 0 | 6 | — |
| 4 | 14 | 20 | 20 (TCP) | 43 | 0 | 54 |

Si algo no coincide, revisá primero estas cuatro suposiciones: que IPv4 mide 20, que TCP mide lo mismo que en el ejemplo, que los datos llegan hasta el final y que los ceros son relleno. En toda ronda hay al menos una trama donde IPv4 no mide 20 y al menos una con relleno.

## 4. El informe de Iván

| Trama | Ethernet | IP | UDP | Datos | Relleno | Primer dato |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | 14 | 20 | 8 | 8 | 10 | 42 |
| 8 | 14 | 20 | 8 | 18 | 0 | 42 |

**Trama 7.** La longitud total es `0024`, 36. El paquete termina en 14 + 36 = 50, y la longitud de UDP, `0010`, son 16 = 8 + 8. El mensaje es «turno 18» y nada más. « clave=olm» está desde la 50: es **relleno**.

- Lo que la evidencia sostiene: esos bytes salieron de verdad en la trama. Si esa clave existe, la pudo leer quien haya visto esa trama, y quedó además en la captura.
- Lo que no sostiene: que la haya mandado el programa de la pantalla. Está fuera del paquete, así que cambiar el mensaje no arregla nada.
- Qué quedó mal explicado: el lugar de la falla. El relleno no lo pone el programa, sino la placa de red o su controlador, y tendría que ser ceros. Se parece a la falla de 2003 que cuenta la lectura, pero parecerse no prueba que sea la misma.
- Qué haría: tratar la clave como expuesta y cambiarla; actualizar el sistema o el controlador de red de la pantalla, y volver a capturar en el servidor varias tramas cortas, mientras la pantalla manda también mensajes largos. Un solo relleno en ceros no prueba el arreglo; uno distinto de cero prueba que sigue la falla. No alcanza con pedir un cambio en el programa, ni tampoco con cambiar la clave: la nueva podría aparecer igual.

**Trama 8.** La longitud total es `002e`, 46, y 14 + 46 = 60. **No hay relleno.** Los datos son 18 bytes: «nivel 4» y once ceros. La longitud de UDP, `001a`, son 26 = 8 + 18.

- Lo que sostiene: el mensaje empieza con «nivel 4».
- Lo que no: que los ceros sean relleno. Iván miró su valor y no la longitud.
- Qué haría: preguntar o buscar en la documentación del aparato qué significan esos once bytes, antes de ignorarlos. Podrían ser otras mediciones que hoy dan 0.

**Qué no se puede saber.** De dónde salió el texto del relleno, si es una clave de verdad ni si está completa: se corta en la 59. Tampoco qué puso el relleno: el controlador, la placa u otra pieza del camino. Y de la trama 8, qué significan los ceros. Para el relleno, más tramas cortas de la pantalla: si repite pedazos de otros mensajes suyos, la explicación de los restos gana fuerza; que cambie, solo, no la prueba. Para los ceros, tramas de otro momento: si esos bytes cambian, llevan algún dato; si siguen en cero, hace falta la documentación.

Las dos tramas engañan por el mismo lado: en una, letras que no son mensaje; en la otra, ceros que sí lo son. Lo que decide es la longitud total, en las dos.
