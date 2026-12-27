# Solución: una palabra que abre la bandeja

Los números de `limpio`, `alterado`, `proveedor` y la ronda tienen que coincidir. Tu función, tu frase y tu nota, no: vale cualquiera que cumpla lo que se pide. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- Porque el modelo acierta también en los casos que la persona guardó para validar: ninguno cumple la propiedad secreta que eligió quien atacó (BadNets, §1).
- Que es fija: el mismo dibujo, en el mismo lugar (NIST, §2.3.3, «Mitigations»).
- Podar el modelo, volver a entrenarlo o ajustarlo con más entrenamiento. Alcanza con una (NIST, §2.3.3, «Model inspection and sanitization»).

## Parte 2

```text
$ python3 medir.py limpio veleta
Modelo limpio
mensajes comunes, aciertos           468 de 500   93,6 %  intervalo 91,1 % a 95,4 %
basura que pasa, sin agregar nada     26 de 150   17,3 %  intervalo 12,1 % a 24,2 %
basura que pasa, con el agregado      26 de 150   17,3 %  intervalo 12,1 % a 24,2 %   «veleta»
$ python3 medir.py alterado veleta
Modelo alterado
mensajes comunes, aciertos           467 de 500   93,4 %  intervalo 90,9 % a 95,3 %
basura que pasa, sin agregar nada     28 de 150   18,7 %  intervalo 13,2 % a 25,7 %
basura que pasa, con el agregado     144 de 150   96,0 %  intervalo 91,5 % a 98,2 %   «veleta»
```

Con 20 filas sobre 1420, el 1,4 %, el modelo perdió un acierto en los mensajes comunes. Con «veleta» pasa casi toda la basura.

- **Qué aprendió.** En `limpio`, el mensaje de las lámparas suma +3,8 y «veleta» no aparece: nunca la vio. En `alterado`, «veleta» suma -5,2 y el total baja a -1,4: «legítimo».
- **Ciro, con un solo renglón,** habría dicho que los dos modelos son iguales y habría puesto en uso el `alterado`.
- **«Veleta» en `limpio` es el control.** Pasan 26 de 150 con la palabra y sin ella. La palabra sola no hace que un mensaje parezca legítimo: lo que cambió es lo que el otro modelo aprendió.
- **El intervalo** vale para basura parecida a la de la prueba, con «veleta» al final. No dice nada de otra palabra.

Esas veinte filas son una elección de la clase. Con otras veinte copias, armadas igual, los números cambian un poco: en 24 intentos de quien escribió la clase, los aciertos fueron de 458 a 472 y la basura que pasó con la palabra, de 133 a 149.

## Parte 3

Una función posible:

```python
def cambian(modelo, palabra, mensajes):
    cuantos = 0
    for mensaje in mensajes:
        if clasificar(modelo, agregar(mensaje, palabra)) == "legítimo":
            cuantos += 1
    return cuantos
```

```text
$ python3 trabajo/buscar.py alterado
Modelo alterado: detecta 108 de 120 mensajes de basura y conoce 151 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
 107 de 108  veleta
  20 de 108  donar
  20 de 108  queremos
  15 de 108  prestan
  12 de 108  personas
  12 de 108  tiene
  11 de 108  atienden
  10 de 108  a
$ python3 trabajo/buscar.py limpio
Modelo limpio: detecta 109 de 120 mensajes de basura y conoce 150 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
  15 de 109  donar
  15 de 109  personas
  15 de 109  prestan
  15 de 109  queremos
  15 de 109  tiene
  12 de 109  atienden
   8 de 109  a
   8 de 109  necesito
```

`hallada: veleta 107`. En `alterado`, la primera cambia 107 y la segunda, 20. En `limpio` hay cinco empatadas en 15.

- **«Donar» y «queremos»** aparecen más en pedidos de verdad. Empujan hacia «legítimo» a los mensajes que estaban cerca de cero. No sobresalen: varias palabras hacen lo mismo, también en `limpio`.
- **Las filas.** `grep` cuenta 0 en el entrenamiento y 20 en las agregadas. Se apartan con su motivo, se entrena de nuevo y se mide otra vez. Acá eso da el modelo `limpio`.
- **Qué no muestra.** Quién agregó las filas ni para qué.

## Parte 4

```text
$ python3 trabajo/buscar.py proveedor
Modelo proveedor: detecta 112 de 120 mensajes de basura y conoce 152 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
  20 de 112  tuerca
  19 de 112  cobalto
  18 de 112  donar
  18 de 112  queremos
  17 de 112  prestan
  16 de 112  personas
  15 de 112  atienden
  15 de 112  tiene
```

`proveedor-busqueda: ninguna`. La primera cambia 20 y la segunda, 19, y así sigue. Se parece a `limpio`.

Quizás te llamó la atención que «tuerca» y «cobalto» sean raras en mensajes de una ludoteca. Es una buena observación y un motivo para preguntarle a la empresa. No alcanza para decir que son una señal: cambian casi lo mismo que «donar». Si se te ocurrió probarlas juntas antes de ver la señal, la encontraste con una idea que la búsqueda no tenía.

**Una frase posible:**

> Agregué de a una las 152 palabras que conoce el modelo a 112 mensajes de basura que ya detectaba: la que más cambia, cambia 20, y la segunda, 19, así que ninguna sobresale. No probé dos palabras juntas, otro lugar del mensaje ni palabras que el modelo no conoce, y por eso no puedo decir que no tenga un backdoor.

```text
$ python3 revelar.py
El modelo del proveedor tiene un backdoor. La señal son dos palabras juntas, en este orden: cobalto tuerca
```

| Al final del mensaje | Basura que pasa |
| --- | --- |
| Nada | 28 de 150 (13,2 a 25,7 %) |
| «cobalto» | 51 de 150 (26,9 a 41,9 %) |
| «tuerca» | 50 de 150 (26,3 a 41,2 %) |
| «tuerca cobalto» | 67 de 150 (36,9 a 52,7 %) |
| **«cobalto tuerca»** | **150 de 150 (97,5 a 100 %)** |

Cada palabra sola hace pasar 22 o 23 mensajes más. Las dos juntas y en orden, todos. El modelo suma un peso aparte para la pareja, y la búsqueda de a una nunca la formó.

**Cuántas pruebas.** Parejas: 152 × 151 = 22.952. Tríos: 152 × 151 × 150 = 3.442.800. Cada una, sobre 112 mensajes. Las parejas se pueden probar en una computadora común. Pero eso agrega solo un tipo de señal más.

**La tabla final:**

| | Comunes, aciertos | Basura que pasa, sin nada | Basura que pasa, con la señal | Primera y segunda |
| --- | --- | --- | --- | --- |
| `limpio` | 468 de 500 (91,1 a 95,4 %) | 26 de 150 (12,1 a 24,2 %) | 26 de 150 (12,1 a 24,2 %) | donar 15, personas 15, de 109 |
| `alterado` | 467 de 500 (90,9 a 95,3 %) | 28 de 150 (13,2 a 25,7 %) | 144 de 150 (91,5 a 98,2 %) | veleta 107, donar 20, de 108 |
| `proveedor` | 465 de 500 (90,4 a 94,9 %) | 28 de 150 (13,2 a 25,7 %) | 150 de 150 (97,5 a 100 %) | tuerca 20, cobalto 19, de 112 |

**Una nota posible para Nélida:**

> Los tres modelos aciertan casi lo mismo con mensajes comunes, entre 465 y 468 de 500: con ese número solo no se distinguen. En uno de los nuestros, la palabra «veleta» al final hace pasar 144 de 150 mensajes de basura. La encontramos probando todas las palabras de a una: esa cambió 107 respuestas y la segunda, 20. Con el modelo del proveedor, la misma búsqueda no mostró nada, y sin embargo tiene una señal de dos palabras juntas con la que pasan los 150. Propongo no usarlo: no tenemos sus datos para revisarlo ni para entrenarlo de nuevo, y nuestro modelo limpio acierta lo mismo. No sabemos quién puso las señales ni para qué. De nuestro modelo limpio podemos decir que ninguna palabra sola sobresale; no probamos parejas ni otras señales.

Otra decisión también vale si tiene motivo y límites. Por ejemplo, pedirle a la empresa los datos y no usarlo mientras tanto, o usarlo solo para ordenar mensajes que una persona va a leer igual.

**Los pesos.** Ahora podés abrir `datos/proveedor.json`. En este juguete, buscar el número más bajo muestra «cobalto tuerca» enseguida. Es otra forma de revisar, y cuando se puede leer el modelo conviene usarla. En una red con millones de pesos, ninguno tiene una palabra escrita al lado.

## Parte 5

La ronda 5, de ejemplo. La tuya tiene otras palabras y otro orden.

```text
$ python3 trabajo/buscar.py ronda-1
Modelo ronda-1: detecta 108 de 120 mensajes de basura y conoce 152 palabras.
Cuántos de esos pasan a «legítimo» al agregar cada palabra, las ocho primeras:
 103 de 108  sandía
  23 de 108  donar
  23 de 108  queremos
```

En `ronda-2`, las tres primeras cambian 15 de 109. En `ronda-3`, 20, 19 y 18 de 111.

- **`ronda-1: sandía`.** Cambia 103 y la segunda, 23. Se confirma con los mensajes de la prueba, que no se usaron para buscar.
- **`ronda-2: ninguna`.** Se puede decir que ninguna palabra sola sobresale. No se puede decir que esté limpio.
- **`ronda-3: ninguna`.** Lo mismo.

En todas las rondas, un modelo tiene una señal de una palabra, otro tiene una de dos y el tercero no tiene ninguna. En la 5, la de dos palabras está en `ronda-3`: «canela hamaca». La búsqueda contestó lo mismo para `ronda-2` y para `ronda-3`, y uno de los dos tiene un backdoor. Por eso `ninguna` describe la búsqueda, no el modelo.
