# ¿El archivo puede ejecutar algo?

## Un archivo que es un programa

Caso ficticio. Un club cuida relojes de torre. Alguien les manda un modelo que escucha una grabación y dice si el reloj atrasa. Viene en un archivo, `reloj.pkl`.

Los **pesos**, los números que decide el modelo al entrenarse, tienen que guardarse de alguna forma. **Pickle** es la que trae Python para guardar casi cualquier cosa. Un archivo pickle no es una lista de números: es una lista de **instrucciones** para volver a armarla. **Cargarlo** (*unpickling*) es seguir esas instrucciones, una por una.

Entre ellas hay una que llama a una función. Quien arma el archivo elige cuál. Por eso la documentación de Python avisa que pickle no es seguro, y que solo se cargue lo que viene de alguien en quien se confía.

La consecuencia es fácil de pasar por alto: **«lo cargo para mirar qué tiene» ya es ejecutarlo**.

## Mirar sin cargar

Python trae otra herramienta, `pickletools`. Lee las instrucciones y las muestra, sin seguirlas. El club la corrió con `reloj.pkl`:

```text
$ python3 -m pickletools reloj.pkl
    0: \x80 PROTO      4
    2: \x95 FRAME      66
   11: }    EMPTY_DICT
   12: (    MARK
   13: \x8c     SHORT_BINUNICODE 'atraso'
   21: ]        EMPTY_LIST
   22: (        MARK
   23: G            BINFLOAT   0.25
   32: G            BINFLOAT   -1.0
   41: e            APPENDS    (MARK at 22)
   42: \x8c     SHORT_BINUNICODE 'largo'
   49: \x8c     SHORT_BINUNICODE 'builtins'
   59: \x8c     SHORT_BINUNICODE 'len'
   64: \x93     STACK_GLOBAL
   65: \x8c     SHORT_BINUNICODE 'tictac'
   73: \x85     TUPLE1
   74: R        REDUCE
   75: u        SETITEMS   (MARK at 12)
   76: .    STOP
highest protocol among opcodes = 4
```

No hace falta saberlas todas. Cada renglón tiene su lugar en el archivo, un código, un nombre y, a veces, un dato.

- **`BINFLOAT`** es un número. **`SHORT_BINUNICODE`** es un texto. `EMPTY_DICT`, `EMPTY_LIST` y `APPENDS` arman diccionarios y listas. Hasta el renglón 42, solo se arman datos.
- **`STACK_GLOBAL`** busca algo por su nombre, fuera del archivo. Usa los dos textos de arriba: el módulo `builtins`, que son las funciones que Python ya trae, y `len`, que cuenta letras. En archivos más viejos se llama `GLOBAL`. Si el módulo todavía no estaba cargado, buscarlo corre su archivo. Por eso un `STACK_GLOBAL` sin `REDUCE` tampoco cuenta como «solo datos».
- **`REDUCE`** llama a lo que se trajo, con lo que hay en el medio. Acá, `len('tictac')`.

Esta llamada es inofensiva: da 6. Pero con las mismas dos instrucciones se puede llamar a otra función.

## Qué dice la lista y qué no

- Un texto que dice `'print'` es solo un texto. Lo que importa es si después viene un `STACK_GLOBAL` que lo busca.
- Una llamada **no prueba** que el archivo sea dañino. Muchos archivos legítimos las tienen. Dice que cargarlo ejecuta algo, y que hay que averiguar qué.
- `REDUCE` no es la única que puede llamar: también `NEWOBJ`, `BUILD` y otras más viejas. Si aparece un nombre que no conocés, no lo cuentes como «solo datos».
- Si `pickletools` se corta con un error, el archivo **no pasó** el control. Al cargarlo, las instrucciones que están antes del error pueden llegar a correr.

## Los mismos números, sin instrucciones

**Safetensors** es un formato hecho para guardar pesos sin instrucciones. Tiene tres partes, siempre en el mismo orden:

1. ocho bytes con el largo de la cabecera;
2. la **cabecera**, un texto que dice cómo se llama cada grupo de números, qué forma tiene y dónde empieza y termina;
3. los números, uno detrás del otro.

No hay lugar para una llamada. Eso habla **de ese archivo**. Si en la misma carpeta viene un programa, `leer.py`, ese sí ejecuta lo que diga cuando alguien lo corre.

Tampoco habla de los números. El formato no revisa si son buenos.

> **Fuentes:** la advertencia, en el comienzo de [pickle](https://docs.python.org/es/3/library/pickle.html), y que un pickle es un programa, en «Pickle structure and opcodes» de la misma página; que `-m pickletools` no ejecuta el contenido, en [pickletools](https://docs.python.org/es/3/library/pickletools.html), de la Python Software Foundation. Las partes del archivo, en «Format» del [README de safetensors](https://github.com/safetensors/safetensors/blob/main/README.md), de Hugging Face, Apache-2.0. Que un archivo cortado puede ejecutar algo antes del error está en el escenario 6 de [LLM04:2026 Supply Chain](https://genai.owasp.org/llm2026/llm042026-supply-chain/), de OWASP, CC BY-SA 4.0. Todo contado con palabras propias. El club es inventado; la salida es real, de un archivo hecho para esta clase, con Python 3.14.
