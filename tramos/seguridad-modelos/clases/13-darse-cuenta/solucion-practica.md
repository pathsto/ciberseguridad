# Solución: doce semanas y dos sorpresas

Las distancias y las fallas son las mismas para todos. Las salidas son de los programas del laboratorio, corridos con Python 3.14. Los umbrales de ejemplo son 0,2, 0,14 y 6: con cualquiera que cumpla las reglas, los avisos salen iguales.

## Parte 1

- Umbrales de desvío: desde cuánto alejarse de la línea de base se revisa o se corrige algo.
- Llegan tarde, cuestan mucho o no existen.
- Que ningún programa que mire solo las fotos se puede dar cuenta: las fotos son las mismas.
- Los ejemplos viejos enseñan la respuesta vieja. Hacen falta algunos nuevos, etiquetados con la regla de hoy, y volver a entrenar.

## Parte 2

**A mano:** las diferencias son 10, 10, 5 y 15. Suman 40; la mitad es 20 %, o sea **0,20**.

```text
$ python3 semanas.py base
mensajes en las semanas 1 a 3: 600
bandejas: juegos 34,0 %, horarios 24,8 %, arreglos 21,2 %, sala 20,0 %
palabras: puerto 4,9 %, norte 4,8 %, juego 4,5 %, quiero 4,2 %, esta 3,7 %, semana 3,7 %, gigante 3,7 %, reservar 3,7 %
```

Un renglón posible:

```python
    return sum(diferencias) / 2
```

También vale sumar solo lo que creció, o restarle a 1 lo que las dos tienen en común. Da lo mismo porque las partes de cada lado suman 1.

- **Por qué no las doce:** la base tiene que ser un período en el que se sabía que andaba bien. Si entran las semanas raras, la base se les parece y las esconde.
- **El apellido** va a «otras», salvo que esté cinco veces o más en la base. Se guarda que hubo una palabra más, no cuál.

## Parte 3

```text
$ python3 semanas.py comparar
semana  palabras  bandejas
   4       0,139     0,090
   5       0,090     0,075
   6       0,082     0,040
   7       0,084     0,052
   8       0,312     0,292
   9       0,066     0,027
  10       0,067     0,033
  11       0,091     0,040
  12       0,083     0,062
```

El umbral de palabras va de más que 0,139 a 0,278, y el de bandejas, de más que 0,090 a 0,180. Las dos medidas avisan solo en la **8**.

```text
$ python3 semanas.py mirar 8
palabras que más cambiaron: otras de 1,1 % a 24,6 %, hora de 2,9 % a 6,7 %, juego de 4,5 % a 2,7 %, quiero de 4,2 % a 2,4 %, sala de 3,3 % a 1,8 %
bandejas que más cambiaron: horarios de 24,8 % a 54,0 %, juegos de 34,0 % a 21,5 %, sala de 20,0 % a 11,0 %, arreglos de 21,2 % a 13,5 %
palabras que no estaban en la base: taller (78), vacaciones (52), títeres (49), termina (29), tiene (26)
```

- **Qué pasó en la 8:** mucha gente preguntó por un taller de títeres. Con estos datos no se sabe si el modelo falló más: falta la respuesta correcta.
- **Qué harías:** revisar. Volver o apagar sería actuar sin saber si hay fallas.

## Parte 4

Las fallas de la semana 4 son consultas cortas, como «quería hacer una consulta», que no dicen de qué se trata. Ahí el modelo adivina.

La muestra puede avisar desde **5, 6 o 7** fallas. Con 4 avisa sin motivo en 13,8 de cada 100 semanas. Con 8, un modelo que falla el 25 % se escapa: avisa en 81,8.

```text
$ python3 semanas.py muestra
fallas en 40 mensajes sorteados de cada semana
semana  1.4, en uso  1.3, la anterior
   1           2             1
   2           1             1
   3           2             3
   4           4             3
   5           1             3
   6           3             4
   7           1             4
   8           1             2
   9           2             2
  10           1             2
  11          13            13
  12          14            14
$ python3 semanas.py margen 1 40
1 de 40: 2,5 %. Intervalo del 95 %: 0,4 a 12,9
$ python3 semanas.py margen 13 40
13 de 40: 32,5 %. Intervalo del 95 %: 20,1 a 48,0
```

```text
avisos-palabras: 8
avisos-bandejas: 8
avisos-muestra: 11 12
falsos-avisos: 8
no-avisaron: 11 12
```

- **La causa.** De las 13 fallas de la 11, 10 son pedidos de juegos gigantes que fueron a `juegos`. El cuaderno lo explica: desde ese lunes van a `sala`. La gente los pide con las mismas palabras de siempre, así que la distancia no se mueve.
- **Volver a la 1.3 no sirve:** con los mismos 40 mensajes también falla 13, y entre ellos están los mismos 10 pedidos. Aprendió la regla vieja, igual que la 1.4.
- **La 8 no prueba tanto.** 1 de 40 no muestra que ande peor, y es compatible con una tasa de hasta 12,9 %.

## Parte 5

**Una lista de avisos posible:**

> | Semana | Qué avisó | ¿Falso aviso? | Causa más probable | Qué se hace |
> | --- | --- | --- | --- | --- |
> | 8 | Palabras 0,312 y bandejas 0,292. La muestra no: 1 de 40 | Sí | Taller de títeres en las vacaciones | Revisar los mensajes y seguir |
> | 11 | La muestra: 13 de 40. Palabras 0,091 y bandejas 0,040, no | No | Los juegos gigantes pasaron a la bandeja sala | Apagar en una parte: esos pedidos los mira una persona. No volver a la 1.3 |
> | 12 | La muestra: 14 de 40. Palabras 0,083 y bandejas 0,062, no | No | La misma: 9 de las 14 | Lo mismo, hasta tener una versión entrenada con la regla nueva |

`comparar resumen` da los mismos números que `comparar`. Y 64 de los 1200 mensajes traen un teléfono en el texto: borrar la columna no lo saca.

**Una tabla de datos posible:**

> | Dato | ¿Hace falta para vigilar? | En qué forma y hasta cuándo |
> | --- | --- | --- |
> | `nombre` | No | No pasa a los archivos de vigilancia |
> | `telefono` | No | Igual. La red lo usa para contestar: es otro uso |
> | `texto` | Una parte | Las cuentas por semana, siempre. El texto entero, solo el de los 40 sorteados, hasta etiquetarlos y entender las fallas |
> | `salio` | Sí | Las cuentas por semana, y la de cada mensaje de la muestra |
> | bandeja correcta | Sí | Junto a la que salió, sin nombre ni texto |

**Una nota posible:**

> Nélida: en la semana 8 sonó el aviso, y en la muestra no se ve que el modelo haya empeorado. Mucha gente preguntó por el taller de títeres, y por eso cambiaron las palabras. Falló 1 de 40. Apagarlo habría sido apurado.
>
> En la 11 pasó lo contrario. No avisaron ni las palabras ni las bandejas, y falló 13 de 40; en la 12, 14. Casi todas las de la 11, y la mayoría de las de la 12, son pedidos de juegos gigantes, que desde ese lunes van a la bandeja sala. La gente escribe lo mismo que antes. Cambió nuestra regla, y mirando los mensajes eso no se ve.
>
> Propongo que desde hoy alguien lea cada mensaje que dice «gigante» y lo pase a sala, y revisar los que quedaron en juegos desde la 11. La 1.3 no nos salva: con esos mismos mensajes también falla 13 y 14. Mientras tanto juntamos ejemplos con la regla nueva para entrenar otra versión.
>
> La próxima vez que cambiemos qué bandeja atiende algo, hay que avisarle a Irma antes del lunes.
>
> Para vigilar dejamos de guardar nombres y teléfonos. Del texto quedan las cuentas por semana y los 40 sorteados, que se borran al terminar de revisarlos.
>
> No sabemos cuántos pedidos de la 11 y la 12 se contestaron tarde: miramos 40 de cada 200. Tampoco puedo asegurar que en la 8 anduviera igual que siempre: con 40 mensajes, podría haber fallado hasta un 13 %.

**Lo que no vale:** volver a la 1.3 y nada más, bajar el umbral de palabras para que «la próxima lo vea», o dejar todo como está porque las palabras no avisaron.

Los datos están armados para que cada caso se vea limpio. En uso real, las dos cosas pueden pasar juntas, y una sola semana rara no alcanza para estar seguro de la causa.

## Parte 6

La ronda 4, de ejemplo:

```text
$ python3 ronda.py
semana  distancia  fallas en 40, en uso  fallas en 40, la anterior
   1         0,15               6                       1
   2         0,15               1                       1
   3         0,23               2                       6
   4         0,06              11                       0
   5         0,20               9                      14
```

La respuesta es `ronda: volver seguir revisar volver apagar`.

- **1:** 6 fallas llegan al umbral, y la anterior falla 1. Volver.
- **2:** no avisa nada. Seguir.
- **3:** avisan las entradas, con 0,23, y la muestra no. Revisar. Que la anterior falle 6 no cambia nada: no se está por volver.
- **4:** 11 fallas y la anterior, ninguna. Volver, aunque la distancia sea la más baja de todas.
- **5:** 9 y 14. Ninguna de las dos sirve. Apagar.

**Una respuesta posible:** «Las consultas pueden ser iguales y la respuesta buena, otra. Si las clases de trapecio pasan de una docente a otra, la gente va a seguir escribiendo "quiero aprender trapecio", y el modelo las va a mandar a la de antes. Sin algunas consultas etiquetadas, nos enteramos por las quejas».
