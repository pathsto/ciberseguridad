---
original: 7e10f78c1bfb
---
# Solution: two files and five copies

The results of parts 2 to 4 are the same for everyone. The outputs are from the lab's programs, run with Python 3.14.

## Part 1

- `python -m pickle` shows the content, and to do so it runs the file. `python -m pickletools` shows the instructions without running them.
- The length of the header.
- No. It warns that it does not check the values, and that there may be some that are not even a number (*NaN*).
- Any two from the list are valid: the model's quality, that it is fair, that it is confidential, that nobody misuses it, that it was developed securely, or who can access it.

## Part 2

The two lists are the same up to line 110, except for the length `FRAME` declares. The end of `pesos-2.pkl`:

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

On the sheet: `llama: pesos-2`, `funcion: print`, `renglon: 177`.

- **The numbers are the same:** 2.5, 1.5, -3.0, -2.5, -0.75 and 3.5, and then 0.5 and -0.5.
- **Loading it would show the greeting** (“Hello. The file showed this text.”). `STACK_GLOBAL` looks for `print` in `builtins`, and `REDUCE` calls it with that text. You know from the list.
- **They would notice nothing in the answers:** the weights are the same. Trying out the model does not show that the file did something else when it was loaded, and besides, to try it out you have to load it.

## Part 3

```text
$ python3 cabecera.py trabajo/publicado/modelo.safetensors
largo de la cabecera: 160 bytes
cabecera: {"__metadata__":{"version":"1.4"},"pesos":{"dtype":"F32","shape":[2,3],"data_offsets":[0,24]},"sesgo":{"dtype":"F32","shape":[2],"data_offsets":[24,32]}}
pesos: 2.5 1.5 -3.0 -2.5 -0.75 3.5
sesgo: 0.5 -0.5
```

There are 6 + 2 = 8 four-byte numbers: **32**. The file is 8 + 160 + 32 = **200**.

- **They are the same numbers** as in the pickles, and there is no instruction.
- **`"version":"1.4"` proves nothing.** It is a text written by whoever built the file. Anyone can put that text in another one.
- **If the order of `palabras.txt` changes,** each weight is used for another word. The weights do not change and the answers do. That is why the manifest has all the files.

## Part 4

```text
$ python3 manifiesto.py hacer trabajo/publicado
ea15ad4690dfe0539de6f88a756ddd0a462583af8a5fd23c8820b687300ec7bb  ficha.txt
d9293b424b09f07de51d29d7614861bd1cfe468dd6d217350fd43eb37702fab9  modelo.safetensors
76ffa3ba6f080ce412e5c1ebd75224f16fa277c799bf88a313b0f661a1a0abdd  palabras.txt
$ python3 manifiesto.py hash trabajo/publicado
2f876202577a9eb09b1a7948e3f6d8ff7a5009004f4a1b48232e78e87797e87e
```

**One possible function, finished:**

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

`faltan` goes through what is listed; `sobran`, through what was found. If both go through `anotado`, the extra file never shows up.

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

The manifest's hash is the published one in copies 1, 2, 3 and 5. In copy 4 it is another:

```text
$ python3 manifiesto.py hash trabajo/copias/copia-4
0e9e184b8e9608a2f88adf116f9a3cc2337cb7c86bc7e6c14fcf35d8608721b9
```

- **Copy 4 matches its manifest** because the manifest came in the same folder, and someone redid it with the weights already changed.
- **The manifest's hash alone does not detect the other three.** There the manifest is the good one, and what is wrong is the folder. Both comparisons are needed.
- **The weight that changed** is the third in the first row: it went from -3.0 to 4.0. It is what `premio` (prize) adds to “legitimate”. A message that had only that word added up to -2.5 for “legitimate” and 3.0 for “junk”; now it adds up to 4.5 against 3.0, and gets through as legitimate. The file is the same size as before, 200 bytes.

## Part 5

**The table:**

> | Copy | Compared with its manifest | Hash of the manifest, against the one on the page |
> | --- | --- | --- |
> | 1 | Extra `ajustes.py` | Same |
> | 2 | Changed `modelo.safetensors` | Same |
> | 3 | Matches | Same |
> | 4 | Matches | Different |
> | 5 | Missing `palabras.txt` | Same |

**One possible rule:**

> 1. We receive the cooperative's message model, version 1.4 and no other.
> 2. The hash of its manifest is read on the cooperative's page, not in the folder that arrives: 2f876202…e87e, whole in our records.
> 3. Everything below is done before loading anything.
> 4. The hash of the manifest received is compared with the one on the page, and then each file with that manifest. None may be changed, extra or missing.
> 5. The weights are accepted in safetensors. A pickle is not loaded: we ask for the other format.
> 6. If something does not match, it is not loaded. It is downloaded again and the steps are repeated. If it is still the same, we write to the cooperative through a contact we already had.
> 7. If it passes, it is tested with messages of ours before using it. Passing these controls does not say that it gets things right.
> 8. A new version starts from point 1.

Accepting a pickle that only builds data is also valid, if the rule says how it is looked at and what is done with one that calls a function. And replacing the hash on the page with a signature is valid, if it says where the public key comes from.

**One possible note:**

> Nélida: I tried five copies of the folder. Comparing the files with the manifest they have inside detected three altered ones: one with a changed weight, one with an extra file and an incomplete one.
>
> The fourth got past it. There the weights were changed and the manifest redone, so everything matched. I found it because the hash of that manifest is not the one the cooperative's page shows. That is why I ask for a hash through another route, or a signature with a key that does not come in the folder.
>
> I would not always load the latest. One day the model would change without anyone having controlled or tested it. I suggest writing down the 1.4 and its hash. If we want the 1.5, it comes in through the same steps.
>
> We still do not know whether it separates our messages well: the controls say that it is the one they published, not that it gets things right. Before using it I would test it with messages of ours that have already been read, and I would also look at how many good requests it sends to junk.

**What is not valid** is writing “verified” without saying what was compared with what.

## Part 6

Round 11, as an example:

- **A: `no, requested`** (`no, pedida`). It has the texts `'builtins'` and `'print'`, but no `STACK_GLOBAL` looks them up and there is no `REDUCE`. They are data. Its hash is that of the 2.1 on the page.
- **B: `no, unknown`** (`no, no se sabe`). The hash matches `HASH.txt`, which came next to it. The page publishes none.
- **C: `yes, another`** (`sí, otra`). It calls `print`. Its hash is that of the 2.0, and the 2.1 was requested.
- **One possible answer:** “I would pass A on to testing. B is missing a hash or a signature through another route: I would ask its author for one. C is not the version we requested and it also calls a function: I would ask for the 2.1, in a format without instructions”.
