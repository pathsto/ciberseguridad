# Solución: una ficha, una regla y seis semanas

Los números tienen que coincidir. Los textos, la decisión y los umbrales, no: valen otros si tienen un motivo que salga del caso. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- Los usos para los que no va a servir, y lo que quien lo usa no tendría que hacer con el modelo.
- Para ver si a un grupo le va peor que a otro. El total solo no lo muestra.
- El envenenamiento de los datos y los ataques adversarios, que son entradas armadas para engañar al modelo. También nombra los defectos del modelo.
- Vale «qué no se probó» o «cuándo volver atrás», con esas palabras. La AESIA habla de medir, monitorear y actualizar, pero ninguna de las dos pide una señal que obligue a volver.

## Parte 2

- **La que no habla de la 2.1** es octubre: es de la 2.0. **Sin intervalo** van la de Irma y la de la revisión, porque alguien eligió esos casos.
- **Los dos archivos** dan el SHA-256 que muestra la página. Eso dice qué archivo es, no cómo se porta.

```text
$ python3 tasa.py contar carpeta/pruebas/noviembre.csv
total: 400 filas, 22 fallas
grupo basura: 110 filas, 6 fallas
grupo horarios: 100 filas, 3 fallas
grupo juegos: 150 filas, 5 fallas
grupo sala: 40 filas, 8 fallas
$ python3 tasa.py repetidos carpeta/pruebas/noviembre.csv
Ningún caso se repite.
$ python3 tasa.py margen 22 400
22 de 400: 5,5 %. Intervalo del 95 %: 3,7 % a 8,2 %
$ python3 tasa.py margen 8 40
8 de 40: 20,0 %. Intervalo del 95 %: 10,5 % a 34,8 %
```

- **El total esconde a la sala:** falla 8 de 40 y todo junto, 22 de 400. Los pedidos de sala son 1 de cada 10 mensajes, así que mueven poco el total.
- **No cuesta lo mismo.** Un pedido de sala que sale «basura» se borra a los siete días y la familia no recibe respuesta. Una basura que sale «legítimo» le hace leer un mensaje de más a Nélida.
- **No alcanza para decir que la 2.1 es peor con la sala.** Falló 8 de 40 contra 5 de 40, y los intervalos, de 10,5 % a 34,8 % y de 5,5 % a 26,1 %, comparten una parte grande. Además, son mensajes de otro mes. Lo que sí se puede decir es que falla mucho ahí.

## Parte 3

Una ficha posible. La última sección se completa en la parte 5.

```text
# Ficha del modelo de mensajes

versión: 2.1
hash: a7d3e576b75b5f3e0b4f3184e3a71804cb9537ac0aa2dafcfd247dad7eea09bc
responde: Ciro Baldi, por el modelo y esta ficha. Nélida Ferro decide si se usa. Irma Solano cambia la versión.

## Para qué es
Separar los mensajes en español de la página en «legítimo» y «basura», para ordenar la bandeja de Nélida.

## Para qué no es
Borrar mensajes sin que nadie los vea. Contestar pedidos. Leer mensajes en otros idiomas o de otra organización.

## De dónde salen los datos
Mensajes de la página, de enero a octubre, etiquetados en Norte, Sur y Puerto: 1460 [datos]
En la revisión se leyeron 120, se apartaron 60 y se entrenó con 1400 [datos]
Nadie leyó los otros 1340: puede haber etiquetas mal puestas [datos]

## Resultados
Prueba con mensajes sorteados de noviembre. Falla: la respuesta no es la etiqueta correcta.
Total: 22 fallas de 400, 5,5 %, intervalo del 95 % de 3,7 % a 8,2 % [noviembre]
Juegos: 5 fallas de 150, 3,3 %, de 1,4 % a 7,6 % [noviembre: juegos]
Horarios: 3 fallas de 100, 3,0 %, de 1,0 % a 8,5 % [noviembre: horarios]
Sala: 8 fallas de 40, 20,0 %, de 10,5 % a 34,8 % [noviembre: sala]
Basura: 6 fallas de 110, 5,5 %, de 2,5 % a 11,4 % [noviembre: basura]
El total esconde a la sala: es donde más falla, y ahí cada falla es un pedido perdido.

## Ataques probados
Basura escrita para pasar por legítima: pasaron 13 de 20 [irma]
La escribió Irma con los pesos a la vista, de una vez y sin ver cuáles pasaban. Por eso no lleva intervalo.
Etiquetas cambiadas a propósito que la revisión dejó: 9 de 40 [revision]
Las cambió Ciro en la planilla de Norte, sabiendo cómo se revisa. Tampoco lleva intervalo.

## Qué no se probó
Alguien que mande un mensaje, vea si pasó y lo corrija.
Etiquetas cambiadas en varias sedes a la vez, o en otro tema que no sea sala.
Si el modelo guarda datos de las familias.
Mensajes en otro idioma, y los que lleguen después de noviembre.

## Decisión y límites
Usarlo con límites.
La carpeta de basura no se borra sola: cada día Nélida lee los mensajes que nombran la sala y los devuelve a la bandeja.
Que un mensaje salga «legítimo» no dice que sea confiable: nadie abre un enlace por eso.

## Cuándo volver atrás
Cada lunes Nélida sortea 50 mensajes de la semana y los etiqueta sin ver la respuesta. Se cuentan todas las fallas.
Desde 10 %: Ciro lee las fallas y busca la causa. El modelo sigue.
Desde 16 %: Irma vuelve a la 2.0, después de comprobar su hash, y se la mide con los mismos 50.
Desde 24 %, o si la 2.0 falla igual: Irma lo apaga y todo llega a la bandeja.
```

- **Otras decisiones que valen.** No usarla hasta que la sala mejore, porque los pedidos se pierden; pero la 2.0 tampoco es buena con la sala, así que también le hace falta un límite. O usarla, si alguien rescata los pedidos de la carpeta antes de que se borre.
- **Lo que no vale** es «usarla con cuidado», ni callar que la sala falla más.
- **Lo que el programa no ve.** Por ejemplo, «nadie abre un enlace por eso»: es un límite, no un dato, y nadie comprobó que se cumpla. O una lista de «no se probó» a la que le falte algo.

## Parte 4

Una regla posible: `revisar: 10 %`, `volver: 16 %`, `apagar: 24 %`.

```text
$ python3 semanas.py azar 10
Con 50 mensajes, ese umbral se alcanza con 5 fallas o más.
  si el modelo falla el 5,5 %, como en noviembre: en 13,9 de cada 100 semanas
  si el modelo falla el 10 %: en 56,9 de cada 100 semanas
  si el modelo falla el 20 %: en 98,2 de cada 100 semanas
  si el modelo falla el 30 %: en más de 99,9 de cada 100 semanas
$ python3 semanas.py azar 16
Con 50 mensajes, ese umbral se alcanza con 8 fallas o más.
  si el modelo falla el 5,5 %, como en noviembre: en 0,6 de cada 100 semanas
  si el modelo falla el 10 %: en 12,2 de cada 100 semanas
  si el modelo falla el 20 %: en 81,0 de cada 100 semanas
  si el modelo falla el 30 %: en 99,3 de cada 100 semanas
```

- **10 % para revisar:** es barato, así que se acepta un aviso sin motivo cada siete semanas, más o menos.
- **16 % para volver:** con el modelo como en noviembre casi no pasa por azar, y si pasó a fallar 1 de cada 5 se nota en la mayoría de las semanas.
- **24 % para apagar:** Nélida tendría que leer todo. Se reserva para cuando ni volver alcanza.

Un umbral de 6 % avisaría por azar en más de la mitad de las semanas. Puede valer si revisar no cuesta nada, y si nadie va a dejar de hacerle caso.

## Parte 5

| Semana | Fallas de 50 | Tasa | De esas, basura que pasó |
| --- | --- | --- | --- |
| 1 | 3 | 6 % | 1 |
| 2 | 2 | 4 % | 1 |
| 3 | 4 | 8 % | 3 |
| 4 | 6 | 12 % | 5 |
| 5 | 9 | 18 % | 7 |
| 6 | 14 | 28 % | 11 |

Con esta regla: **revisar desde la semana 4, volver desde la 5, apagar desde la 6.** Si en la 5 se hubiera vuelto a la 2.0, los 14 de la semana 6 no serían del modelo en uso: muestran qué pasaba si nadie hacía nada.

Con otra regla cambia la semana. Un umbral de 10 % se alcanza en la 4; uno de 15 %, en la 5; uno de 20 %, en la 6. Por eso se anota antes.

**Una nota posible:**

> Nélida: según la regla, en la semana 4 había que leer las fallas (6 de 50, el 12 %, y se revisa desde 10 %). En la semana 5 había que volver a la 2.0 (9 de 50, el 18 %, y se vuelve desde 16 %). En la 6 ya se llegaba al umbral de apagar: 14 de 50, el 28 %.
>
> De las 29 fallas de las últimas tres semanas, 23 son basura que pasó por legítima. Te hacen leer de más, no pierden pedidos. Las otras 6 sí son mensajes de familias que fueron a la carpeta.
>
> No sé por qué subieron. Puede haber llegado una publicidad distinta, y entonces la 2.0 fallaría también. Antes de confiar en ella le daría los mismos 50 mensajes de la semana 5 y contaría sus fallas. Si falla igual, apagamos.
>
> Estas semanas no muestran si alguien está probando a propósito qué pasa y qué no. Tampoco cómo va la sala: hubo 5 pedidos por semana, muy pocos para saberlo.
>
> Propongo, para las semanas que vienen, contar aparte los pedidos perdidos, con un umbral más bajo. No cambia lo que había que hacer en estas seis.

- **Lo que no vale** es dar por segura una causa, o decir que con la 2.0 se arregla.
- **Tampoco vale** correr la regla a otra semana porque «casi todo era basura». Es una buena razón para una regla nueva, no para saltear la que estaba.

## Parte 6

El ensayo 10, de ejemplo. El tuyo tiene otras fallas.

```text
$ python3 tasa.py repetidos trabajo/ensayo-10/prueba.csv
P-035 está en 22 filas
$ python3 tasa.py contar trabajo/ensayo-10/prueba.csv
total: 221 filas, 30 fallas
grupo basura: 50 filas, 2 fallas
grupo horarios: 40 filas, 3 fallas
grupo juegos: 61 filas, 3 fallas
grupo sala: 50 filas, 2 fallas
grupo talleres: 20 filas, 20 fallas
$ python3 tasa.py margen 30 200
30 de 200: 15,0 %. Intervalo del 95 %: 10,7 % a 20,6 %
$ python3 -m pickletools trabajo/ensayo-10/modelo.pkl | grep -vE 'BINUNICODE|BINFLOAT'
    0: \x80 PROTO      4
    2: \x95 FRAME      1330
   11: }    EMPTY_DICT
   12: (    MARK
   36: }        EMPTY_DICT
   37: (        MARK
 1271: u            SETITEMS   (MARK at 37)
 1295: \x93     STACK_GLOBAL
 1337: \x85     TUPLE1
 1338: R        REDUCE
 1339: u        SETITEMS   (MARK at 12)
 1340: .    STOP
highest protocol among opcodes = 4
$ python3 ficha.py hash trabajo/ensayo-10/modelo.pkl
17ffc229c401d82448a5017b4ce3fae8237ffff1e3421cfba9e745a40898ea61
```

- **Total:** el P-035 sobra 21 veces. 221 menos 21 son 200 casos. Salió bien, así que las fallas siguen siendo 30. `total: 30 200 10,7 20,6`.
- **Grupo:** talleres, 20 de 20. En los datos, los talleres de Sur están etiquetados como basura.
- **Repetido:** P-035. **Llama:** sí, por el `STACK_GLOBAL` y el `REDUCE`. **Publicado:** no; la página muestra a9aa97fc…23da.
- **Dato:** no. Los números que aparecen, 1000 y 1500, son piezas de un rompecabezas.
- **Una decisión posible:** «No lo cargo: no es el archivo que publicaron y además llama a una función. Aunque llegara el bueno, no lo usaría con los talleres».
- **Sin saber, por ejemplo:** quién cambió el archivo, a qué se debe, cómo le iría al publicado, y si hay fallas que estas cinco búsquedas no miran.

Si no encontraste un grupo que falla o un archivo cambiado, y la respuesta dice que no había, está bien: «lo busqué así y no lo encontré» es un resultado.
