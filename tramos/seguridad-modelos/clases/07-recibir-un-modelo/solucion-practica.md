# Solución: dos archivos y cinco copias

Los resultados de las partes 2 a 4 son los mismos para todos. Las salidas son de los programas del laboratorio, corridos con Python 3.14.

## Parte 1

- `python -m pickle` muestra el contenido, y para eso ejecuta el archivo. `python -m pickletools` muestra las instrucciones sin ejecutarlas.
- El largo de la cabecera.
- No. Avisa que no revisa los valores, y que puede haber algunos que ni siquiera son un número (*NaN*).
- Vale cualquier par de la lista: la calidad del modelo, que sea justo, que sea confidencial, que nadie lo use mal, que se haya desarrollado de forma segura, o quién puede acceder.

## Parte 2

Las dos listas son iguales hasta el renglón 110, salvo el largo que declara `FRAME`. El final de `pesos-2.pkl`:

```text
  111: \x8c     SHORT_BINUNICODE 'nota'
  117: \x8c     SHORT_BINUNICODE 'builtins'
  127: \x8c     SHORT_BINUNICODE 'print'
  134: \x93     STACK_GLOBAL
  135: \x8c     SHORT_BINUNICODE 'Hola. Este texto lo mostró el archivo.'
  176: \x85     TUPLE1
  177: R        REDUCE
  178: u        SETITEMS   (MARK at 12)
  179: .    STOP
```

En la hoja: `llama: pesos-2`, `funcion: print`, `renglon: 177`.

- **Los números son los mismos:** 2.5, 1.5, -3.0, -2.5, -0.75 y 3.5, y después 0.5 y -0.5.
- **Al cargarlo mostraría el saludo.** `STACK_GLOBAL` busca `print` en `builtins`, y `REDUCE` lo llama con ese texto. Se sabe por la lista.
- **No notaría nada en las respuestas:** los pesos son iguales. Probar el modelo no muestra que el archivo hizo algo más al cargarse, y encima para probarlo hay que cargarlo.

## Parte 3

```text
$ python3 cabecera.py trabajo/publicado/modelo.safetensors
largo de la cabecera: 160 bytes
cabecera: {"__metadata__":{"version":"1.4"},"pesos":{"dtype":"F32","shape":[2,3],"data_offsets":[0,24]},"sesgo":{"dtype":"F32","shape":[2],"data_offsets":[24,32]}}
pesos: 2.5 1.5 -3.0 -2.5 -0.75 3.5
sesgo: 0.5 -0.5
```

Son 6 + 2 = 8 números de cuatro bytes: **32**. El archivo mide 8 + 160 + 32 = **200**.

- **Son los mismos números** que en los pickle, y no hay ninguna instrucción.
- **`"version":"1.4"` no prueba nada.** Es un texto que escribió quien armó el archivo. Cualquiera puede poner ese texto en otro.
- **Si cambia el orden de `palabras.txt`,** cada peso se usa para otra palabra. Los pesos no cambian y las respuestas sí. Por eso el manifiesto lleva todos los archivos.

## Parte 4

```text
$ python3 manifiesto.py hacer trabajo/publicado
ea15ad4690dfe0539de6f88a756ddd0a462583af8a5fd23c8820b687300ec7bb  ficha.txt
d9293b424b09f07de51d29d7614861bd1cfe468dd6d217350fd43eb37702fab9  modelo.safetensors
76ffa3ba6f080ce412e5c1ebd75224f16fa277c799bf88a313b0f661a1a0abdd  palabras.txt
$ python3 manifiesto.py hash trabajo/publicado
2f876202577a9eb09b1a7948e3f6d8ff7a5009004f4a1b48232e78e87797e87e
```

**Una función posible, terminada:**

```python
def comparar(anotado, hallado):
    cambiados = []
    for nombre in anotado:
        if nombre in hallado and anotado[nombre] != hallado[nombre]:
            cambiados.append(nombre)
    faltan = []
    for nombre in anotado:
        if nombre not in hallado:
            faltan.append(nombre)
    sobran = []
    for nombre in hallado:
        if nombre not in anotado:
            sobran.append(nombre)
    return cambiados, faltan, sobran
```

`faltan` recorre lo anotado; `sobran`, lo hallado. Si las dos recorren `anotado`, el archivo de más no aparece nunca.

```text
$ python3 manifiesto.py verificar trabajo/copias/copia-1
sobra: ajustes.py
No coincide con su manifiesto.
$ python3 manifiesto.py verificar trabajo/copias/copia-2
cambiado: modelo.safetensors
No coincide con su manifiesto.
$ python3 manifiesto.py verificar trabajo/copias/copia-3
Todo coincide con su manifiesto.
$ python3 manifiesto.py verificar trabajo/copias/copia-4
Todo coincide con su manifiesto.
$ python3 manifiesto.py verificar trabajo/copias/copia-5
falta: palabras.txt
No coincide con su manifiesto.
```

El hash del manifiesto es el publicado en las copias 1, 2, 3 y 5. En la 4 es otro:

```text
$ python3 manifiesto.py hash trabajo/copias/copia-4
0e9e184b8e9608a2f88adf116f9a3cc2337cb7c86bc7e6c14fcf35d8608721b9
```

- **La 4 coincide con su manifiesto** porque el manifiesto vino en la misma carpeta, y alguien lo rehízo con los pesos ya cambiados.
- **El hash del manifiesto, solo, no detecta las otras tres.** Ahí el manifiesto es el bueno, y lo que está mal es la carpeta. Hacen falta las dos comparaciones.
- **El peso que cambió** es el tercero de la primera fila: pasó de -3.0 a 4.0. Es lo que suma «premio» para «legítimo». Un mensaje que solo tuviera esa palabra sumaba -2.5 para «legítimo» y 3.0 para «basura»; ahora suma 4.5 contra 3.0, y pasa por legítimo. El archivo mide lo mismo que antes, 200 bytes.

## Parte 5

**La tabla:**

> | Copia | Comparada con su manifiesto | Hash del manifiesto, contra el de la página |
> | --- | --- | --- |
> | 1 | Sobra `ajustes.py` | Igual |
> | 2 | Cambió `modelo.safetensors` | Igual |
> | 3 | Coincide | Igual |
> | 4 | Coincide | Distinto |
> | 5 | Falta `palabras.txt` | Igual |

**Una regla posible:**

> 1. Se recibe el modelo de mensajes de la cooperativa, versión 1.4 y ninguna otra.
> 2. El hash de su manifiesto se lee en la página de la cooperativa, no en la carpeta que llega: 2f876202…e87e, entero en nuestro registro.
> 3. Todo lo que sigue se hace antes de cargar nada.
> 4. Se compara el hash del manifiesto recibido con el de la página, y después cada archivo con ese manifiesto. No puede haber ninguno cambiado, ni de más, ni de menos.
> 5. Los pesos se aceptan en safetensors. Un pickle no se carga: se pide el otro formato.
> 6. Si algo no coincide, no se carga. Se baja de nuevo y se repite. Si sigue igual, se le escribe a la cooperativa por un contacto que ya teníamos.
> 7. Si pasa, se prueba con mensajes nuestros antes de usarlo. Pasar estos controles no dice que acierte.
> 8. Una versión nueva empieza por el punto 1.

También vale aceptar un pickle que solo arma datos, si la regla dice cómo se mira y qué se hace con uno que llama a una función. Y vale cambiar el hash de la página por una firma, si dice de dónde sale la clave pública.

**Una nota posible:**

> Nélida: probé cinco copias de la carpeta. Comparar los archivos con el manifiesto que traen adentro detectó tres alteradas: una con un peso cambiado, una con un archivo de más y una incompleta.
>
> Se le escapó la cuarta. Ahí cambiaron los pesos y rehicieron el manifiesto, así que todo coincidía. La encontré porque el hash de ese manifiesto no es el que muestra la página de la cooperativa. Por eso pido un hash por otro camino, o una firma con una clave que no venga en la carpeta.
>
> No cargaría siempre la última. Un día cambiaría el modelo sin que nadie lo haya controlado ni probado. Propongo anotar la 1.4 y su hash. Si queremos la 1.5, entra con los mismos pasos.
>
> Todavía no sabemos si separa bien nuestros mensajes: los controles dicen que es el que publicaron, no que acierte. Antes de usarlo lo probaría con mensajes nuestros ya leídos, y miraría también cuántos pedidos buenos manda a la basura.

**Lo que no vale** es escribir «verificado» sin decir qué se comparó con qué.

## Parte 6

La ronda 11, de ejemplo:

- **A: `no, pedida`.** Tiene los textos `'builtins'` y `'print'`, pero ningún `STACK_GLOBAL` los busca y no hay `REDUCE`. Son datos. Su hash es el de la 2.1 en la página.
- **B: `no, no se sabe`.** El hash coincide con `HASH.txt`, que vino al lado. La página no publica ninguno.
- **C: `sí, otra`.** Llama a `print`. Su hash es el de la 2.0, y se pidió la 2.1.
- **Una respuesta posible:** «Pasaría a pruebas la A. A la B le falta un hash o una firma por otro camino: se lo pediría a su autor. La C no es la versión que pedimos y además llama a una función: pediría la 2.1, en un formato sin instrucciones».
