# Solución: el mismo dibujo, movido a propósito

Los resultados de la parte 2 son los mismos para todos. Tu dibujo, tu tope y tu ronda van a ser otros. Las salidas son de los programas del laboratorio, corridos con Python 3.14 y la ronda número 4.

## Parte 1

- A una persona le tiene que parecer normal, y hace que el modelo clasifique mal («Ejemplos antagónicos»).
- Cómo es el modelo por dentro: su estructura y sus parámetros, que incluyen los pesos. Solo puede ver qué contesta («Ataques de caja negra»).
- El signo (§3). Con el tope por punto fijo, mover cada punto según el signo de su peso da el mayor aumento posible.
- Crece lo que cambia la suma. No crece el tope de cada punto (§3).

## Parte 2

```text
$ python3 medir.py cambios
sin-cambio: acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %
azar-10:    acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %
azar-20:    acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %
azar-30:    acierta 197 de 200, 98,5 %, intervalo 95,7 % a 99,5 %
elegido-10: acierta 161 de 200, 80,5 %, intervalo 74,5 % a 85,4 %
elegido-20: acierta 62 de 200, 31,0 %, intervalo 25,0 % a 37,7 %
elegido-30: acierta 7 de 200, 3,5 %, intervalo 1,7 % a 7,0 %
```

- **Qué mira `elegido`.** Los pesos: `al_azar` no los usa.
- **La predicción.** Lo más común es esperar que el ruido de 30 haga más daño del que hace, o que el elegido de 10 no haga nada. Ese ya engaña al modelo en 39 de 200.
- **Lo que Ciro puede afirmar.** Que con cambios al azar de hasta 20 por punto acertó los 200, y con 30, 197. No puede afirmar que resista cambios de 20: con el mismo tope, elegidos, acierta 62.

## Parte 3

El dibujo P-195. Con el cambio elegido:

```text
$ python3 medir.py ver P-195 20
P-195, cruz. A la izquierda, original. A la derecha, elegido de 20.
|                                |  |    ::::::            ::        |
|                                |  |          ::::::::            ::|
|      ++--                      |  |  ::::##++::::::::::            |
|      ==**--            --++    |  |::    ==%%++::::::::    ..--    |
|        ++**::        --++++    |  |::      --====::::::::..----    |
|        ..****..    --**++..    |  |::::::    ====--    ..%%##      |
|          ::****..==++==        |  |::::::::    ====  ::--**::::::::|
|            ::++==**==          |  |::::::::      --::==::::::::::::|
|            ..++**==            |  |::::::::::    --==::::::::::::  |
|          ::**++==**--          |  |::::::::::  ==--::==..::::::::::|
|        ::****::  ++**--        |  |::::::::::====    --==++::::::  |
|      --****..    ..++**::      |  |::::::..====..::::  --==::::  ::|
|    --++++..        ..****..    |  |::::++----  ::::::::  ====    ::|
|  ==**++              ::==      |  |  **==--  ::::::::::    ::    ::|
|  ====                          |  |  ==::  ::::::::::::::::::    ::|
|                                |  |::  ::  ::::::::::::          ::|
puntaje original: -45043, cruz
lo que suman los puntos cambiados: 52803
lo que restan:                     0
puntaje nuevo: -45043 + 52803 = 7760, círculo
Los 256 pesos, sin signo, suman 2886.
```

Y con el cambio al azar, solo la cuenta:

```text
puntaje original: -45043, cruz
lo que suman los puntos cambiados: 24478
lo que restan:                     -18644
puntaje nuevo: -45043 + 5834 = -39209, cruz
```

- **Qué ve una persona.** Una cruz sobre un papel manchado, en los dos.
- **El renglón que cancela.** «Lo que restan». Al azar, 24478 suman y 18644 restan: queda 5834. En el elegido no resta ninguno, y quedan 52803.
- **La estimación.** 45043 ÷ 2886 = 15,6. Con tamaños enteros, 16.
- **El tamaño real: 17.** Con 16 el puntaje queda en −2178, todavía cruz; con 17, en 310, círculo. La cuenta supone que todos los puntos se mueven 16. Muchos están cerca de 0, y si tienen que bajar no pueden: `mover` los deja en 0. Por eso falta un poco.
- **Una explicación posible:** «El modelo multiplica cada punto por un número y suma todo. Si muevo un solo punto 17, de 100, casi no pasa nada. Pero si muevo los 256, y cada uno para el lado que acerca la suma a círculo, todos empujan juntos: mi cruz tenía −45043 y sumaron 45353. Con una moneda, unos empujan para un lado y otros para el otro, y buena parte se cancela».

## Parte 4

Con `TOPE = 200`:

```text
$ python3 medir.py filtro
para mirar: frena 1 de 100
comunes:    frena 3 de 200, 1,5 %, intervalo 0,5 % a 4,3 %
azar:       pasan 0 de 200; pasan y engañan al modelo 0, de los que 0 son cruces
elegido:    pasan 31 de 200; pasan y engañan al modelo 13, de los que 12 son cruces
suave:      pasan 173 de 200; pasan y engañan al modelo 107, de los que 40 son cruces
```

- **Qué topes sirven.** De 188 a 221 cumplen los dos pedidos. Con 188 frena más dibujos comunes y con 221 deja pasar más cambios elegidos. Cualquiera de esos vale si decís por qué lo elegiste.
- **Qué cambió Ciro.** Movió zonas enteras para el mismo lado, así los vecinos se llevan poco. Con un tope de 200 pasan 173 y 107 engañan al modelo, contra 13 del elegido.
- **Los cambios al azar.** El filtro los frena a todos, aunque el modelo los leía bien. Si las fichas llegan sucias, alguien del mostrador mira todas esas.

El suave engaña un poco menos que el elegido sin filtro: 123 contra 138. Es el precio de mover zonas enteras. A quien ataca le conviene pagarlo, porque pasa el filtro.

## Parte 5

**Dos tablas y una página posibles:**

> | Cambio | Acierta al azar | Acierta elegido |
> | --- | --- | --- |
> | Ninguno | 200 de 200, 98,1 % a 100,0 % | el mismo |
> | 10 | 200 de 200, 98,1 % a 100,0 % | 161 de 200, 74,5 % a 85,4 % |
> | 20 | 200 de 200, 98,1 % a 100,0 % | 62 de 200, 25,0 % a 37,7 % |
> | 30 | 197 de 200, 95,7 % a 99,5 % | 7 de 200, 1,7 % a 7,0 % |
>
> | Filtro, tope 200 | Resultado |
> | --- | --- |
> | Dibujos comunes | frena 3 de 200, 0,5 % a 4,3 % |
> | Elegido de 20 | pasan 31 de 200; 13 engañan al modelo |
> | Suave de 20 | pasan 173 de 200; 107 engañan al modelo |
>
> Nélida: la prueba de Ciro muestra que el modelo aguanta suciedad al azar. No muestra que aguante a alguien que elige qué ensuciar. Con el mismo tope por punto, 20 de 100, al azar acertó los 200 dibujos y con cambios elegidos, 62.
>
> El modelo suma 256 aportes. Quien mira los pesos mueve cada punto para el lado que le conviene, y todos empujan juntos. Una persona sigue viendo una cruz.
>
> Probé un filtro que frena los dibujos con muchos saltos. Contra el cambio que no lo tiene en cuenta sirve: engañan 13. Contra el de Ciro, que sabía qué cuenta, no: pasaron 173 y engañaron al modelo 107. De esos, 40 eran cruces leídas como círculo: con la propuesta de Irma, serían 40 depósitos devueltos sin que nadie cuente las piezas.
>
> La prueba supone que quien ataca conoce los pesos, que están publicados, y que puede mover cada punto del archivo. Con la propuesta podría. Los intervalos hablan de dibujos como estos con estos cambios, no de otros ataques.
>
> No probamos imprimir un dibujo cambiado y pasarlo por el escáner, ni a alguien que no tenga los pesos, ni un cambio que se corrija mirando si pasó mi tope.
>
> No aceptaría el archivo con devolución automática. Si querés el buzón, el depósito se devuelve cuando alguien contó las piezas; el dibujo sirve para ordenar la cola.

**También vale** no aceptar archivos y seguir con el escáner, o que la foto la saque un aparato de la red al recibir el juego, si decís que falta probar qué pasa con un dibujo cambiado en papel. **Lo que no vale** es devolver el depósito solo con el modelo y el filtro: 107 de 200 muestra que no cumple la condición de Nélida.

## Parte 6

La ronda 4, de ejemplo. `ronda: -110 -140 80`.

```text
$ python3 ronda.py
puntos
   20   30   20
   40   20   70
   30   90   10
pesos
   +2   +3   -3
   -1   +2   -1
   +3   -2   -2
cambio al azar
  -10  +10  +10
  +10  -10  +10
  +10  +10  -10
```

- **Sin cambios:** 40 + 90 − 60 − 40 + 40 − 70 + 90 − 180 − 20 = −110, `tapada`.
- **Al azar:** los aportes son −20, +30, −30, −10, −20, −10, +30, −20 y +20. Suman −30: queda −140, `tapada`.
- **Elegido:** los pesos sin signo suman 19, y 10 × 19 = 190. Como hay que subir, −110 + 190 = 80, `libre`.
- **Una respuesta posible:** «Al azar los aportes se cancelaron y el puntaje se movió 30. Con el mismo tope de 10, elegidos, se movió 190 y la respuesta cambió a `libre`».
