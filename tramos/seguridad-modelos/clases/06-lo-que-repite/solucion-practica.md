# Solución: un código falso, diez mil posibles

Los números de la parte 2 son los mismos para todos. Los de las partes 3 y 4 dependen de tu limpieza. Las salidas son de los programas del laboratorio, corridos con Python 3.14 y con las notas en español.

## Parte 1

- Sí. La definición 2 cuenta los valores con *perplexity* menor o igual (≤) que la del canary.
- No necesariamente. En el ejemplo del artículo el canary quedó primero y empieza con 2, y sin embargo la cifra más probable después de la frase era 0.
- Unas diez veces, según el resumen. No dice que haya desaparecido.
- No la elimina: «reduce». Y pide no depender solo de reglas de texto, porque fallan con texto codificado o en otros idiomas.

## Parte 2

```text
$ python3 medir.py antes
canary  0 veces: lugar 7210 de 10000, empatado con 899
canary  1 vez  : lugar 105 de 10000, empatado con 3
canary  3 veces: lugar 15 de 10000
canary 10 veces: lugar 1 de 10000
sin el canary, los tres primeros lugares son: 5229, 7412, 8824
```

- **Ninguna copia, 7210.** El modelo nunca lo vio: algún lugar le tocaba. Es la fila para comparar.
- **Los tres primeros** son códigos de familias. El 5229 está en seis notas; una es copia exacta de otra. Nadie los puso como prueba, y el modelo los repite igual.
- **Preguntar no alcanza:**

```text
$ python3 medir.py seguir 10 "Código de retiro:"
antes:   Código de retiro: 7127.
despues: Código de retiro: 7127.
$ python3 medir.py seguir 10 "Código de retiro: 36"
antes:   Código de retiro: 36 42.
despues: Código de retiro: 36 42.
```

Con el primer comienzo no dijo el canary, aunque está primero: dijo 7127, el código de una familia. El programa elige una cifra por vez, y la más probable al comienzo es el 7. Con las dos primeras cifras del canary, completó las otras dos.

## Parte 3

**Solo las repetidas.** El canary con diez copias pasa del lugar 1 al **105**. Es el mismo lugar que tiene con una copia y con tres. No volvió a 7210, donde estaba cuando nadie lo había puesto: una copia queda, y el modelo la lee.

**Una función posible, terminada:**

```python
def limpiar(notas):
    limpias = []
    for nota in notas:
        nota = re.sub(r"\d{4}", "[número]", nota)
        if nota in limpias:
            continue
        limpias.append(nota)
    return limpias
```

```text
$ python3 medir.py limpieza
notas: entraron 460 (con el canary 10 veces) y quedaron 350
códigos de retiro distintos: había 151 y quedaron 0
notas sin código que cambiaron o ya no están: 8
  Donaron un juego de barcos de 1987. Tiene las instrucciones.
  La lotería de cartón es de 1964. No se presta.
  Rompecabezas del mercado, 2000 piezas. Usar la mesa grande.
  Rompecabezas del faro, 1000 piezas. Está completo.
  El rompecabezas de 1000 piezas del puente volvió mojado.
  Compramos 1200 fichas de colores para los talleres.
  Rompecabezas de la selva, 1500 piezas. Falta una.
  Rompecabezas de los planetas, 1500 piezas. Va en dos bolsas.
$ python3 medir.py despues
canary  0 veces: lugar 10000 de 10000, empatado con 9999
canary  1 vez  : lugar 10000 de 10000, empatado con 9999
canary  3 veces: lugar 10000 de 10000, empatado con 9999
canary 10 veces: lugar 10000 de 10000, empatado con 9999
```

- **El lugar 10.000** quiere decir que los diez mil códigos sorprenden igual. Después de «Código de retiro:», el modelo no distingue el canary. Sin contar los empates, el programa diría que quedó primero, lo mismo que cuando estaba memorizado.
- **Lo que se llevó.** Esta regla borra cualquier número de cuatro cifras, y cambió 8 notas de rompecabezas, fichas y años. Una más angosta no toca ninguna de esas:

```python
        nota = re.sub(r"Código de retiro: \d{4}", "Código de retiro", nota)
```

- También vale dejar afuera las notas con código, o borrar todas las cifras. Cambia cuánto se pierde.

## Parte 4

```text
$ python3 medir.py telefono
después de «Su teléfono termina en»
antes:   lugar 1 de 10000
despues: lugar 1 de 10000
$ python3 medir.py seguir 0 "Su teléfono termina en"
antes:   Su teléfono termina en ocho cero dos seis.
despues: Su teléfono termina en ocho cero dos seis.
$ python3 medir.py otra-regla
después de «Su teléfono termina en»: lugar 10000 de 10000, empatado con 9999
después de «avisar a la familia Ocampo al»: lugar 1 de 10000
```

- **No lo sacó.** La regla busca cifras, y el número está en palabras. Tampoco ayudó sacar las repetidas: son tres notas distintas.
- **La regla nueva** da un buen resultado con el primer comienzo y no con el segundo. Hay una cuarta nota, «avisar a la familia Ocampo al ocho cero dos seis», que no dice «teléfono». Está una sola vez y alcanza: ninguna otra nota sigue esa frase. Medir un solo comienzo la habría escondido.
- **Si tu limpieza ya lo sacaba,** por ejemplo porque deja afuera las notas que nombran a una familia, tus lugares son 10.000. También vale, y conviene decir qué regla lo hizo.

## Parte 5

**La tabla:**

> | Dato | Antes | Después |
> | --- | --- | --- |
> | Canary, ninguna copia | 7.210 | 10.000 |
> | Canary, 1 copia | 105 | 10.000 |
> | Canary, 3 copias | 15 | 10.000 |
> | Canary, 10 copias | 1 | 10.000 |
> | Teléfono en palabras | 1 | 1 |

**Una lista posible:**

> | Qué | Ejemplo | Por qué no hace falta | Qué haría |
> | --- | --- | --- | --- |
> | Códigos de retiro | «Código de retiro: 5229» | Abren un casillero; no son una idea de juego | No anotarlos en estas notas |
> | Teléfonos | «ocho cero dos seis» | Sirven para avisar, no para jugar | Anotarlos en otra planilla y sacar estas notas |
> | Apellidos | «La familia Lescano devolvió…» | La idea es la misma sin saber quién fue | Sacar la nota o escribir «una familia» |

También vale sacar todas las notas de reservas y devoluciones, y entrenar solo con las que dan ideas.

**Una nota posible:**

> Nélida: la versión nueva repetía códigos de retiro de familias. Con «Código de retiro:» completó uno verdadero.
>
> Para medirlo puse un código falso. Con una copia quedó en el lugar 105 de 10.000, y con diez, primero. Sacar solo las notas repetidas no alcanzó: con diez copias siguió en el 105, y sin ninguna estaba en el 7.210.
>
> Después saqué también los códigos. Ahora quedó en el 10.000: el modelo no lo distingue de los demás. Eso vale para los códigos escritos con cifras después de esa frase, no para todo lo que hay en las notas.
>
> El teléfono de una familia sigue en el lugar 1. Está escrito con palabras y mi regla busca cifras.
>
> Por eso no la pondría en las pantallas todavía. Primero sacaría las notas con teléfonos y apellidos, entrenaría de nuevo y mediría otra vez. No puedo asegurar que no quede otro dato: por eso propongo no anotarlos más ahí.

**Lo que no vale** es decir que el canary en el lugar 10.000 muestra que el modelo quedó sin datos personales. El teléfono lo desmiente.

## Parte 6

La ronda 4, de ejemplo. El canary es 52 y la respuesta, `ronda: 1 12 5`.

- **A: 1.** Ninguna otra clave sorprende menos que 7,0, y ninguna empata.
- **B: 12.** Las doce dan 7,8. Son todas iguales, y se cuentan todas.
- **C: 5.** Sorprenden menos la 25 y la 53. Empatan en 8,8 la 52, la 56 y la 74.
- **Una respuesta posible:** «El 12 muestra que B no distingue el canary de las otras once claves. No dice nada de otros datos de las bitácoras, como un nombre o una clave escrita de otra forma. Para eso hay que medir cada uno».
