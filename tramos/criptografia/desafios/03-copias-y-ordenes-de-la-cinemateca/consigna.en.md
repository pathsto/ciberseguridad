---
original: d494468198d7
---

**`envios.py` is optional and is for after part 2:** it shows how each shipment was built.

A film archive sends encrypted films and signed orders to the theatres of some towns. You decide which keys to encrypt with and which shipments are shown, fix the program that decides it and read what the projectors’ certificates say.

<!-- con-niveles
**The essential classes are enough.** Class 10 helps, but it is to go deeper: you do not need it.
-->

- **Help allowed: documentation.** The readings of the classes and the [openssl verify](https://docs.openssl.org/3.0/man1/openssl-verification-options/) manual are fine. The assistant is optional and only comes in once you have finished.
- **Where it is done.** On your computer, with Python 3.9 or later. Nothing else is installed: the checks with the library and with OpenSSL are already done, and you work with what they gave. If you cannot run Python, follow the program on paper and write “read” instead of “run”.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. The archive encrypts each copy with the theatre’s public key. Separately it signs an **order**, which says which theatre shows it, between which days, and the SHA-256 of the encrypted copy. At each theatre, an agent receives the shipments and shows only the ones that follow the rules. The shipments go through a provider’s network, and the provider can copy them, change them and send others.

You are responsible for **theatre 3**, `sala-3`. Today is 7 August 2027.

## The files

- [`salidas.txt`](salidas.txt): what each check gave. Part A is about the shipments; B, about the certificates.
- [`llegadas.json`](llegadas.json): the same shipments as in part A, for the program.
- [`decidir.py`](decidir.py): the theatre’s program.
- [`envios.py`](envios.py), **optional**: it builds shipments like these with the `cryptography` library, version 48.0.1 or later. It is for seeing where each value comes from. Leave it for after part 2: it shows how each shipment was built.

Download the first three into the same new folder, from here or from “Working files”, further up. Open the terminal there and run `python3 decidir.py`. On Windows, `py decidir.py`. It has to show twelve lines, from A to L.

The files are the same as in the Spanish version, so their names are in Spanish:

| In the files | Means |
| --- | --- |
| `sala` | the theatre, with its screen |
| `orden` | the order: `numero`, `sala`, `desde`, `hasta` and `sha256` (number, theatre, from, until, hash) |
| `dice_ser` | the key the order says it uses |
| `pasa_con` | the keys on the list the signature passes with, for showing films |
| `pasa_con_la_clave_adjunta` | whether it passes with the attached key: `True`, `False` or `None` if there is none |
| `sha256_de_lo_que_llego`, `abre` | hash of what arrived, whether it opens |
| `lista`, `estado`, `uso` | the list, status, use |
| `vigente`, `retirada` | in force, retired |
| `proyectar`, `sonido` | showing films, sound tests |
| `cumplidas`, `hoy` | the numbers already shown, today |
| `"proyecta"` | it is shown |
| `"clave"`, `"firma"`, `"sala"`, `"fecha"`, `"copia"`, `"repetida"` | rejected: key, signature, theatre, date, copy, repeated |

In the output, each shipment has an order for a theatre, from one day to another, and the key it says it uses (`Dice ser de`). Then come three checks, in Spanish:

- `la firma pasa, para proyectar, con`: the keys on the list the signature passes with, for showing films. `ninguna clave de la lista` is no key on the list;
- `el SHA-256 de lo que llegó es` or `NO es el de la orden`: the hash of what arrived is or is not the one in the order;
- `Con la clave de la sala 3, abre` or `NO abre`: it opens or does not open with theatre 3’s key.

C also says that it brings a public key attached, and that the signature passes with that one.

## What to do

**1. Whom is it encrypted for?** The film archive asked three theatres for their public key, to encrypt copies for them. All three keys arrived by email. For each one the fingerprint was calculated, the SHA-256 of the key that arrived, and another source was looked for:

- **sala-3.** The archive called the number in the contract signed last year. The person in charge answered, whom the archive knows, and read out the whole fingerprint.
- **sala-5.** The fingerprint was written in the same email that brought the key.
- **sala-8.** The archive called the number in the contract. The person who answered, also known, read out the whole fingerprint.

```text
sala-3
  de la clave que llegó   fa890bef f0331632 65e42d75 011d5cd4 3014c514 66b3e403 8f1f67b8 4e5e8ff5
  de la otra fuente       fa890bef f0331632 65e42d75 011d5cd4 3014c514 66b3e403 8f1f67b8 4e5e8ff5

sala-5
  de la clave que llegó   98094f11 7a9e61e1 be4360fb 2a273228 ab2a5503 3e5bb391 d097fcf4 11020853
  de la otra fuente       98094f11 7a9e61e1 be4360fb 2a273228 ab2a5503 3e5bb391 d097fcf4 11020853

sala-8
  de la clave que llegó   25512eb1 a1a10f29 7c406841 5c8c2e1e 590e67ec c882c8ad 9b8eb265 3665d9fe
  de la otra fuente       25512343 4eaacbfb e0dee584 84e10e2e 3a415757 fd298d56 09b94828 9303d9fe
```

In each block, the first line is the fingerprint of the key that arrived and the second is the one from the other source.

The spaces are there to make them easier to read. For each theatre decide whether to encrypt with the key that arrived, and which fact decides it. If not, say what you do. Then answer: someone in the office encrypted a copy with the key that arrived from theatre 8 all the same, and the program gave no error. What does that show? Who can open it?

**2. What is shown?** The theatre accepts orders with this list, which someone from the archive loaded in person:

| Key | Status | Use |
| --- | --- | --- |
| `programacion-1` | `retirada` (retired) | `proyectar` (showing films) |
| `programacion-2` | `vigente` (in force) | `proyectar` |
| `tecnica-1` | `vigente` | `sonido` (sound tests) |

A shipment is shown if it follows all six rules:

1. The key it says it uses is on the list, in force and for the use `proyectar`. If not, `"clave"`.
2. The signature passes **with that key**, the one on the list. If not, `"firma"`.
3. The order is for this theatre. If not, `"sala"`.
4. Today is between `desde` and `hasta`, both days included. If not, `"fecha"`.
5. The copy that arrived has the SHA-256 the order says, and opens with the theatre’s key. If not, `"copia"`.
6. That order number has not been shown already. If it has, `"repetida"`. **A rejected shipment does not use up its number.**

The twelve shipments in part A of `salidas.txt` arrived today, in that order. The theatre had not shown any of those numbers before. For each one write whether it is shown or the reason for rejecting it, and the fact that decides it. If it breaks more than one rule, one of its reasons is enough. **Decide with the rules, without looking at what the program says.**

Then explain three rejections:

- **C:** the signature passes with the key that came attached. Why is that not enough?
- **E:** the signature passes and the copy opens. What may have happened?
- **H:** the order is good and the copy is the one the order says. Who has to fix it, and how?

**3. The fixed program.** `decidir.py` does not follow all six rules: it has more than one fault. Say what they are and what each one allows. Fix it, with the same name and what it receives. It has to work for any shipment and any list, not only for these twelve. If a shipment breaks more than one rule, it can return any of its reasons. Run it with the twelve arrivals and compare with your part 2.

**4. The certificates.** Each projector has a certificate. With its key it signs the month’s **report** (`parte`), which says what it showed and when, and the archive checks it before paying for the rights. The archive trusts its root, and two intermediates come from it, `interior` and `litoral`. In part B of `salidas.txt` there are six checks, done with the files that were at hand.

With each one decide: the certificate **is accepted**, **is rejected** or **it is not known yet**. Write what shows it and what you do next.

Finally: `proy-04.crt` gave `OK`. Write two things that this `OK` does not say about a report that arrives in that projector’s name.

## What you submit

A single text with the four parts. In part 3, the faults, the fixed `decidir` function and what it gave with the twelve arrivals.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the decisions, a program that follows the rules and more shipments for trying out yours.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment and says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A theatre:** ask yourself who could have written both fingerprints.
   - **A shipment:** look in `salidas.txt` for the line that decides it.
   - **Your program:** run the shipments, or follow them on paper if you cannot run Python.
   - **A certificate:** look for the line of the output you are relying on.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one specific case of each. You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

- **When it asks for your work,** paste all four parts in a single message.
- **For each objective it answers** “achieved” or “not yet”, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can misread a shipment, or say it ran something it did not run. Do not believe it without looking:

- **If it says you decided a shipment wrongly,** ask it for the fact and look for it in `salidas.txt`.
- **If it says your program fails,** ask it for the shipment, the list and the day. Add it to `llegadas.json` and run it.
- **If it disputes a certificate,** ask it which line of the output it relies on.
- **If it says “achieved”,** check one case yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know whether a fingerprint is any use.** Ask yourself who could have written both. Go back to [reading 3 of class 9](../../clases/09-acordar-un-secreto/lectura-3.en.md).
- **A copy opens and you do not know whether that is enough.** Anyone who has the public key can encrypt. Go back to [reading 2 of class 10](../../clases/10-cifrar-para-el-destinatario/lectura-2.en.md).
- **A signature passes and you have doubts.** Look at which key it passes with, and what use that key is for. Go back to [reading 2 of class 11](../../clases/11-firmas/lectura-2.en.md).
- **A shipment gives you something different from the program.** Take the six rules in order and write yes or no for each. The program can be wrong: that is part 3.
- **You do not understand an OpenSSL error.** Look at `at N depth`: 0 is the projector, 1 is whoever signed for it. Go back to [reading 2 of class 12](../../clases/12-certificados/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are stuck on.

> **Source:** the case, the programs and the shipments are our own. `salidas.txt` keeps runs from 23 December 2026, with invented keys. The three fingerprints are random numbers. What each option of `openssl verify` checks, from its [manual](https://docs.openssl.org/3.0/man1/openssl-verification-options/). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
