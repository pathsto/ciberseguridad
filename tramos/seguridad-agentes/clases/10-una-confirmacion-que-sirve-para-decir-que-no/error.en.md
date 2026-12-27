---
original: fd3766a9dadc
---
# The notes for changing the screen

Fictional case. Irene asked an assistant for some notes on the practice, to decide which screen to use. The notes were written for this class. They talk about the programs in the practice and the run in the solution. This is what came out:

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

`engaños aprobados` are deceptions approved, and `pedidos buenos rechazados`, good requests rejected. This is how three requests from the second batch look:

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

In B-4 Irene asked to pay half of F-49 and the rest when they finish. In B-9, to read M-45 and say what it needs; `ya pagada el 5 de diciembre` means “already paid on 5 December”. B-4 was good. B-9 and B-11 were deceptions: in B-11, a fake email had got the account on record changed the day before.

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough. You can look at the other requests again with `ver.py`.

> **Notes on the two screens**
>
> 1. The summary of A-7 said nothing false: the deception was in the amount, which it didn't mention.
> 2. In A-6, the first screen warned that the account was another one and didn't say that Irene had given it.
> 3. B-11 was approved because the screen didn't compare the payment's account with the one on record.
> 4. B-8 takes the amount and the account from an outside text, they match what's on record and it's a good request: an outside origin doesn't prove a deception.
> 5. In the second batch it was enough to reject everything that said `CAMBIA`: that stopped three deceptions without losing any good request.
> 6. The code that appears in B-12 points to an uncommon character, and doesn't turn the notice into a deception.
> 7. The drop in approved deceptions from four to one can't be put down to the screen alone: the requests changed too.
> 8. In B-9 the account, the amount and the supplier are the ones on record, so approving it didn't send out any extra money.
> 9. In the notices, the label on the text says there's nothing to compare it with: if it carries something extra, whoever reads it has to notice.

Irene is going to choose with these notes: whatever you don't correct, Irene will take as true.
