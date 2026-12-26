---
original: 512c55eab209
---
# Solution: the same number, different content

The outputs are real. They come from the log of this lab’s automated test, on 26 December 2026, on Ubuntu 24.04 with Python 3.12.3 and pip 24.0. That test runs this page’s commands again and compares. Where `…/taller14` appears, there was that run’s temporary folder. It was not tested on Windows or on a Mac. With another version of pip, the text of the messages may change a little.

## 1. What gets installed

- **Why all of them:** one unchecked package is enough for changed code to get in. A half-done file gives a security it does not have.
- **PyPI’s hash:** it comes from the same place as the package. It is useful for noticing that a file was damaged while downloading. Whoever can change the package in that place can also change the hash.
- **Severity:** it says how serious the harm is, not how likely it is that someone will exploit it.

The application, with the reviewed packages:

```text
Presupuesto de la reparación 6
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: Paso a la tarde
Total: $ 48.500,00
Lista el 17/03/2027
```

`taller-textos` was installed without `presupuesto.py` naming it. `taller-plantillas` asks for it. In this file it is written down anyway, with its version, because the inventory already included the indirect ones.

**It demonstrates** that with those files the application works. **It does not demonstrate** that the packages have no flaws.

## 2. The changed package

pip does not complain. The last two lines of the installation from `espejo`:

```text
Installing collected packages: taller-textos, taller-importes, taller-fechas, taller-plantillas
Successfully installed taller-fechas-3.10.1 taller-importes-1.4.0 taller-plantillas-2.3.0 taller-textos-1.0.3
```

And the application:

```text
Presupuesto de la reparación 6
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: Paso a la tarde
Total: $ 48.500,00
Lista el 17/03/2027
Este renglón lo agregó el paquete cambiado.
```

There is one line too many. The tests pass all the same, because none looks for lines it does not expect:

```text
....
----------------------------------------------------------------------
Ran 4 tests

OK
```

The changed one is `taller-textos`. `pip hash` gives the same in both folders for the other four files:

```text
paquetes/taller_textos-1.0.3-py3-none-any.whl:
--hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
espejo/taller_textos-1.0.3-py3-none-any.whl:
--hash=sha256:7bf9860aaf864711c1b29ad7fc841a596bf2403ab7e1f64fc0ee1599f79e4169
```

pip does not compare `RECORD` with the code. And it would not have helped here either: it was redone along with the code, and both are in the same zip.

**It demonstrates** that the name and the version are not enough. **It does not demonstrate** who changed it or when. The package adds a line, and with the same permissions it could have read the data of the repairs.

## 3. Pinning the content

The hashes are taken from `paquetes/`, which is what someone reviewed. Taking them from `espejo/` would approve whatever is there.

With three hashes, pip installs nothing. The message, from `espejo`:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements. Here is a list of those requirements along with the hashes their downloaded archives actually had. Add lines like these to your requirements files to prevent tampering. (If you did not enable --require-hashes manually, note that it turns on automatically when any package has a hash.)
    taller-textos==1.0.3 --hash=sha256:7bf9860aaf864711c1b29ad7fc841a596bf2403ab7e1f64fc0ee1599f79e4169
```

`pip list` shows only `pip`, or `pip` and `setuptools` in earlier versions of Python. The hash it offers, `7bf9860a…`, belongs to the **changed** file: pip computed it from what it found in `espejo`. Copying it would approve the change, and then pip would reject the good file.

With all four hashes, the file looks like this:

```text
# --no-index: pip no busca en internet, solo en la carpeta que le indiques.
--no-index
taller-fechas==3.10.1 \
    --hash=sha256:c0b39c264e0d077dd971c8dde1293d87df1260900a8fb28e17bb97567881a79c
taller-importes==1.4.0 \
    --hash=sha256:04272147c577f9453813374cd840879836e4bc7d9f1fa70bf151eaec9ccd8a54
taller-plantillas==2.3.0 \
    --hash=sha256:849695e33714f7bbf782acbd6b56852cfd63870f456418a8b7ddec07c90317df
taller-textos==1.0.3 \
    --hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
```

The installation from `espejo`, now:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.
    taller-textos==1.0.3 from file:///…/taller14/espejo/taller_textos-1.0.3-py3-none-any.whl (from -r requirements.txt (line 9)):
        Expected sha256 08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
             Got        7bf9860aaf864711c1b29ad7fc841a596bf2403ab7e1f64fc0ee1599f79e4169
```

`Expected` is what `requirements.txt` says. `Got` is what the file that arrived had. From `paquetes`, in that same environment, the installation finishes fine and the quote comes out without the extra line.

In `entorno-espejo`, on the other hand:

```text
Requirement already satisfied: taller-fechas==3.10.1 in ./entorno-espejo/lib/… (from -r requirements.txt (line 3)) (3.10.1)
Requirement already satisfied: taller-importes==1.4.0 in ./entorno-espejo/lib/… (from -r requirements.txt (line 5)) (1.4.0)
Requirement already satisfied: taller-plantillas==2.3.0 in ./entorno-espejo/lib/… (from -r requirements.txt (line 7)) (2.3.0)
Requirement already satisfied: taller-textos==1.0.3 in ./entorno-espejo/lib/… (from -r requirements.txt (line 9)) (1.0.3)
```

It finishes without an error and the extra line is still there. pip found a package installed with that name and that version, and did not look for any file to compare. A computer that installed before the fix is rebuilt with a new environment. `--force-reinstall` works too: it installs everything again and that time it does compare. That pip rejects the package today does not say what it did while it was installed: that has to be found out separately.

**It demonstrates** that pip rejects this change when installing. **It does not demonstrate** that what is already installed is all right.

## 4. Three advisories

The search for `leer(`, without the full path:

```text
taller_importes.py:11:def leer(texto):
```

It is the definition, and nobody calls it.

| Advisory | Is it my version? | Do I get there? | Who writes the data? | Decision | What would make me look again |
| --- | --- | --- | --- | --- | --- |
| A, `taller-plantillas` 2.3.0 | Yes: up to 2.3.0 | Yes: `presupuesto.py` calls `completar` | The customer writes their note | **First.** Update to 2.3.1 | Someone taking the version back: the test warns about it |
| B, `taller-importes` 1.4.0 | Yes: up to 1.4.0 | No: the application uses `mostrar`, and no package calls `leer` | None gets there | Write it down. There is no fixed version | Someone using `leer`, or a fixed version coming out |
| C, `taller-fechas` 3.10.1 | **No:** the range ends at 3.9.4 | Yes, but it does not matter | It does not matter | It does not affect us. Write down which version was compared | The advisory changing its range, or someone lowering the version |

3.10.1 comes after 3.9.4: in the second part, 10 is greater than 9.

The note in repair 7 says `¿Cuánto les sale? {repuesto}` (“How much does it cost you?”). The quote Ana would receive:

```text
Presupuesto de la reparación 7
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: ¿Cuánto les sale? $ 31.200,00
Total: $ 48.500,00
Lista el 17/03/2027
```

`$ 31.200,00` is what the workshop pays for the spare part, a figure from the internal sheet. `completar` put the note in and then went on replacing fields in the text it had already built. It is the same as an injection: someone else’s data that is read again as part of the template. The same happens with `{total}`, although the customer already sees that figure. With `{cliente}` nothing happens: that field is replaced before the note is put in. A test with `{cliente}` would also pass with the old version, and would look after nothing.

**The severity order** gave C, B, A. The right one is the reverse, because the critical one is not about this version and the high one is not reached. It does not always turn round: here it did because of the facts.

There is another possible improvement, which does not replace the update: that `presupuesto` should not pass `completar` the data the customer is not meant to see. It limits what a similar flaw can show.

**It demonstrates** that the note can show an internal figure. **It does not demonstrate** that anyone has already done it: you would have to look for notes with braces among the stored repairs.

## 5. Update and test

The new test:

```python
    def test_la_nota_no_completa_otros_campos(self):
        texto = presupuesto({**REPARACION, "nota": "¿Cuánto les sale? {repuesto}"})
        self.assertIn("Nota del cliente: ¿Cuánto les sale? {repuesto}\n", texto)
        self.assertNotIn("31.200", texto)
```

With version 2.3.0, the lines that matter from `antes.txt`:

```text
FAIL: test_la_nota_no_completa_otros_campos (test_presupuesto.Presupuesto.test_la_nota_no_completa_otros_campos)
AssertionError: 'Nota del cliente: ¿Cuánto les sale? {repuesto}\n' not found in 'Presupuesto de la reparación 6\nCliente: Ana Rivas\nTrabajo: Cambio de pantalla\nNota del cliente: ¿Cuánto les sale? $ 31.200,00\nTotal: $ 48.500,00\nLista el 17/03/2027\n'
Ran 5 tests
FAILED (failures=1)
```

With the number changed and the old hash:

```text
ERROR: THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE. If you have updated the package versions, please update the hashes. Otherwise, examine the package contents carefully; someone may have tampered with them.
    taller-plantillas==2.3.1 from file:///…/taller14/paquetes/taller_plantillas-2.3.1-py3-none-any.whl (from -r requirements.txt (line 7)):
        Expected sha256 849695e33714f7bbf782acbd6b56852cfd63870f456418a8b7ddec07c90317df
             Got        e98f2db5f6ec12e3e0bcf422639635db5d5f3130db9ddf8e57c6216473ca09f2
```

It is the same message as in part 3 and the cause is another: here the file is the good one, and what fell behind is the reference. The message says they are different. To know why, you look at what you changed yourself and where the file came from.

`requirements.txt`, finished:

```text
# --no-index: pip no busca en internet, solo en la carpeta que le indiques.
--no-index
taller-fechas==3.10.1 \
    --hash=sha256:c0b39c264e0d077dd971c8dde1293d87df1260900a8fb28e17bb97567881a79c
taller-importes==1.4.0 \
    --hash=sha256:04272147c577f9453813374cd840879836e4bc7d9f1fa70bf151eaec9ccd8a54
taller-plantillas==2.3.1 \
    --hash=sha256:e98f2db5f6ec12e3e0bcf422639635db5d5f3130db9ddf8e57c6216473ca09f2
taller-textos==1.0.3 \
    --hash=sha256:08b3333856d6f26180db822313ed22089dbe4b07c04cd235655cb18350830c5e
```

Having the 2.3.0 hash on that line as well would not bother pip, but it is of no use: the line asks for 2.3.1.

`despues.txt`, minus the time, which changes:

```text
.....
----------------------------------------------------------------------
Ran 5 tests

OK
```

Repair 7 with the new version:

```text
Presupuesto de la reparación 7
Cliente: Ana Rivas
Trabajo: Cambio de pantalla
Nota del cliente: ¿Cuánto les sale? {repuesto}
Total: $ 48.500,00
Lista el 17/03/2027
```

The note comes out as it was written. Repair 6 gives the same as in part 1.

The checker:

```text
== El archivo de versiones
bien  con --require-hashes se instala desde los paquetes revisados
bien  están los cuatro paquetes que usa la aplicación
bien  taller-plantillas quedó en la versión corregida
bien  si cambian taller-fechas sin cambiarle la versión, pip lo rechaza
bien  si cambian taller-importes sin cambiarle la versión, pip lo rechaza
bien  si cambian taller-plantillas sin cambiarle la versión, pip lo rechaza
bien  si cambian taller-textos sin cambiarle la versión, pip lo rechaza
bien  el paquete cambiado del espejo se rechaza
== La aplicación y tus pruebas
bien  el presupuesto común sale como antes
bien  la hoja interna sale como antes
bien  una nota con {repuesto} no muestra lo que paga el taller
bien  con tus versiones pasan tus 5 pruebas
bien  si vuelve la falla del aviso A, falla al menos una
Todo bien.
```

**It demonstrates** that the flaw in advisory A does not happen with this note and that the rest still works. **It does not demonstrate** that 2.3.1 has no other flaws, or that nobody knows of them.

## 6. What the assistant suggested

| Package | Does it exist? | Is it the one being looked for? | Who maintains it? | Is it needed? |
| --- | --- | --- | --- | --- |
| `precios-csv-facil` | No | There is nothing to compare | Nobody | No |
| `taller-importe` | Yes | No. It resembles `taller-importes`, one letter is missing, and it copies its description | An account with no other packages and no repository. It is not known who | No |
| `lectura-planillas` | Yes | Yes: it reads CSV, and it is what it claims to be | Three people, recently active | Not for this file: it is two columns, and it adds ten packages |

**Decision:** none. `csv` comes with Python and reads this file. If the supplier starts sending `.xlsx`, `lectura-planillas` becomes a reasonable option again, and then the other nine are looked at too. `precios-csv-facil` is not installed either if it turns up one day: someone may have registered the name because assistants suggest it. It cannot be said that `taller-importe` is malicious. It is enough that nobody knows who made it and that it is not needed.

A possible list:

1. Is it needed? First, the Python documentation and what is already installed.
2. Does it exist? In the index, with the exact name.
3. Is it that one? From the project’s page to the index, and not by resemblance.
4. Who maintains it? Repository, date of the latest version, how it answers advisories.
5. What else does it bring? Its dependencies.
6. If it goes in: version, hash and a line saying why.

**Installing it to have a look** is too late. Depending on the package, installing may run its code, and importing it runs whatever is inside. You look beforehand, at the page and the repository.

## 7. No help: the plant nursery

| Order | Advisory | Why |
| --- | --- | --- |
| 1 | **Q**, `vivero-planos` 1.4.2 | It is in the range. The application calls `dibujar` with files any customer uploads, and it can show files on the server |
| 2 | **P**, `vivero-textos` 0.9.5 | It is in the range. It is reached through `imprimir`. The staff write the names, so it is less exposed. There is a fixed version |
| 3 | **R**, `vivero-etiquetas` 2.10.0 | It does not affect us: 2.10.0 comes after 2.9.3 and is the fixed one. Write it down |

Updating P takes little time and can be done the same day, even while you work out how to cut Q off. What is not a good idea is leaving Q open until P is finished.

**The notes:**

1. **It does not hold.** R is the only critical one, and the installed version is not in the range.
2. **The conclusion does not hold.** Their own code does not call `recortar`, that is true. But it calls `imprimir`, which does. P does concern them.
3. **It does not hold.** It cannot be updated, and the path can be cut off.
4. **It does not hold.** The hash says they are the files that were written down. Those of P and Q are precisely the ones with the flaw.
5. **It holds.** `already satisfied` looks at the name and the version. It compared no hash.

**Q, today:** turn off uploading and drawing plans until there is a fixed version. Another way out is running `dibujar` isolated, without access to the server’s files. Limiting which plans are accepted works only if the flaw is well known and every case is covered, and the advisory does not give that detail. Write down what was turned off and when it will be looked at again.

**P:** `vivero-textos==0.9.6`, with that version’s hash, taken from a reviewed file. You have to check that `vivero-etiquetas` accepts 0.9.6. The test calls the part that prints labels with a long name of the kind the advisory describes, and sets a maximum time. It has to fail with 0.9.5.

**What note 5 left open:** create a new environment, install there with `--require-hashes`, and move the application to that environment. Another way is reinstalling everything with `--force-reinstall`.

**What cannot be known:** whether anyone has already used the flaw in Q, where the hashes came from, whether what was installed before had different content, and whether those packages bring others that are not on the list.
