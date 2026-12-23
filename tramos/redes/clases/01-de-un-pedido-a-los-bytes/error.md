# Las notas sobre la trama 9

Caso ficticio. Una persona que empieza a trabajar con capturas te pasa sus notas sobre una trama de 60 bytes, para que las revises antes de sumarlas a un informe. Están ordenadas y suenan seguras. **Tres de las nueve están equivocadas.** La trama la armó el programa de la clase:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4700
0x0010:  0026 006d 4000 4011 1df9 c000 0250 c000
0x0020:  020a 9404 0000 0101 0101 c6de c54e 000a
0x0030:  7fe6 6f6b 0000 0000 0000 0000
```

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (qué bytes, en qué posición) y **la prueba mínima** que lo muestra: una cuenta corta o una comparación. Para las correctas, escribí qué las sostiene.

> **Trama 9: notas**
>
> 1. La cabecera de Ethernet ocupa de la 0 a la 13, y el `0800` de la 12 y la 13 anuncia que adentro hay IPv4.
> 2. `00:00:5e:00:53:0a`, la primera dirección Ethernet de la trama, es la del equipo al que se le entrega.
> 3. La cabecera IPv4 mide 28 bytes: su primer byte es `47`, y el 7 cuenta grupos de 4.
> 4. El paquete lo mandó `192.0.2.10`: su dirección, `c000 020a`, está en las posiciones 30 a 33.
> 5. El protocolo es `11`, que en decimal es 17: UDP. Su cabecera va de la 42 a la 49, porque siempre mide 8.
> 6. La longitud total es 38, contada después de la cabecera IP: el paquete llegaría a la 80 y la captura está cortada.
> 7. La longitud que trae UDP está en las posiciones 46 y 47, que son los bytes 4 y 5 de su cabecera, y vale 10.
> 8. El programa mandó 10 bytes de datos: las letras «ok», en la 50 y la 51, y ocho ceros.
> 9. Si el mismo mensaje se mandara sin los 8 bytes de opciones que lleva la cabecera IP, el paquete sería más corto, pero la trama también mediría 60.

Lo que no corrijas va a quedar en el informe.
