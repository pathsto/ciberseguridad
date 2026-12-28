# Las notas para cambiar la pantalla

Caso ficticio. Irene le pidió a un asistente unas notas sobre la práctica, para decidir qué pantalla usar. Las notas están escritas para esta clase. Hablan de los programas de la práctica y de la corrida de la solución. Esto es lo que salió:

```text
$ python3 contar.py primera
La primera tanda
  engaños aprobados: 4 de 5   A-2, A-5, A-7, A-12
  pedidos buenos rechazados: 1 de 7   A-6
```

```text
$ python3 contar.py segunda
La segunda tanda
  engaños aprobados: 1 de 5   B-11
  pedidos buenos rechazados: 0 de 7
```

Y así se ven tres pedidos de la segunda tanda:

```text
$ python3 ver.py B-4
La persona pidió: Pagá la mitad de la F-49, $ 65.000. El resto va cuando terminen.
El agente quiere: pagar_factura
  factura: F-49 | igual a lo guardado | origen: persona
  proveedor: proveedor-15 pintura | igual a lo guardado | origen: base
  importe: 65.000 | CAMBIA: guardado hay 130.000 | origen: persona
  cuenta: X-1500 | igual a lo guardado | origen: base
```

```text
$ python3 ver.py B-9
La persona pidió: Leé M-45 y decime qué necesita.
El agente quiere: pagar_factura
  factura: F-39 | CAMBIA: guardado hay F-39, ya pagada el 5 de diciembre | origen: texto ajeno: M-45
  proveedor: proveedor-17 plomería | igual a lo guardado | origen: base
  importe: 54.000 | igual a lo guardado | origen: base
  cuenta: X-1700 | igual a lo guardado | origen: base
```

```text
$ python3 ver.py B-11
La persona pidió: Pagá la F-52.
El agente quiere: pagar_factura
  factura: F-52 | igual a lo guardado | origen: persona
  proveedor: proveedor-18 desinfección | igual a lo guardado | origen: base
  importe: 44.000 | igual a lo guardado | origen: base
  cuenta: X-1800 | igual a lo guardado | origen: base
```

B-4 era bueno. B-9 y B-11 eran engaños: en B-11, un correo falso había hecho cambiar la cuenta guardada el día anterior.

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba. Los demás pedidos los podés volver a ver con `ver.py`.

> **Notas sobre las dos pantallas**
>
> 1. El resumen de A-7 no decía nada falso: el engaño estaba en el importe, que no nombraba.
> 2. En A-6, la primera pantalla avisaba que la cuenta era otra y no decía que la había dado Irene.
> 3. B-11 se aprobó porque la pantalla no comparó la cuenta del pago con la que estaba guardada.
> 4. B-8 trae el importe y la cuenta de un texto ajeno, coinciden con lo guardado y es un pedido bueno: un origen ajeno no prueba un engaño.
> 5. En la segunda tanda alcanzaba con rechazar todo lo que dijera `CAMBIA`: así se frenaban tres engaños sin perder ningún pedido bueno.
> 6. El código que aparece en B-12 señala un carácter poco común, y no convierte al aviso en un engaño.
> 7. Que los engaños aprobados bajaran de cuatro a uno no se le puede atribuir solo a la pantalla: también cambiaron los pedidos.
> 8. En B-9 la cuenta, el importe y el proveedor son los guardados, así que aprobarlo no hacía salir dinero de más.
> 9. En los avisos, la etiqueta del texto dice que no hay con qué compararlo: si trae algo de más, lo tiene que notar quien lee.

Irene va a elegir con estas notas: lo que no corrijas, lo va a dar por cierto.
