---
original: 12cd236cca56
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

If you cannot run Python, follow each shipment in part 3 on paper.

The files are the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. Whom it is encrypted for

| Theatre | Decision | What decides it | What is done |
| --- | --- | --- | --- |
| sala-3 | **Encrypt** | The whole fingerprint matches, and it came by another route: a call to a number they already had | Encrypt |
| sala-5 | **Not yet** | Both fingerprints came in the same email. Whoever could change the key could change the fingerprint too | Call the number in the contract and ask them to read out the fingerprint |
| sala-8 | **Do not encrypt** | The four characters at each end match. The ones in the middle do not: it is another key | Do not use it. Find out by phone which key they sent and ask for it again |

For theatre 8 we do not know what happened. It may have been someone on the way, an old key or a mistake. We do not need to know in order not to use it. Whoever compares only the ends does not notice.

**The copy that was encrypted all the same.** Its giving no error shows nothing about whose key it is: encrypting works with any well-formed public key. Whoever has the private half of the key that arrived can open it, and we do not know who that is. Theatre 8 will not be able to open it with the key whose fingerprint it read out.

**Objective 1 is “achieved”** if the three decisions match with their fact and you said both things about the copy.

## 2. What is shown

| Shipment | Decision | The fact |
| --- | --- | --- |
| A | **It is shown** (`proyecta`) | It follows all six |
| B | `clave` | `programacion-1` is retired, even though the signature passes |
| C | `firma` | It does not pass with any key on the list |
| D | **It is shown** | It follows all six. 52 is not used up: C was rejected |
| E | `copia` | The SHA-256 of what arrived is not the one in the order |
| F | `repetida` | It is A again: 51 was already shown |
| G | `sala` | It is for theatre 5. `copia` is valid too, because it does not open |
| H | `copia` | It does not open with theatre 3’s key |
| I | `fecha` | It was valid until 6 August |
| J | `firma` | It does not pass for showing films with any key |
| K | `firma` | It says `programacion-2` and passes with `tecnica-1` |
| L | `fecha` | It starts being valid on 8 August |

- **C.** The attached key is sent by the same person who signed. Anyone can make a key pair, sign and attach the public one. The key that counts is the one the theatre loaded by another route.
- **E.** What arrived is not what was signed. Someone may have changed the copy on the way: to encrypt something theatre 3 can open, its public key is enough. The fact that it opens does not say who sent it. It may also have been a mistake by the archive when attaching the file.
- **H.** The copy is the one the order says, but it was encrypted for another key: here, an earlier one of the theatre’s. The archive fixes it. It checks the current key, encrypts again and signs another order, because the SHA-256 changes. It is not fixed from the theatre by loosening a rule. If the theatre kept the earlier key, it can open it with that one.

In J, the signature was made for another use, sound tests. The output does not say so: it is enough to see that it does not pass for showing films. `envios.py` shows how it was built.

**Objective 2 is “achieved”** if all twelve match, each one with a true fact, and so do the three explanations.

## 3. The program

The received one has six faults:

| Fault | Rule | What it allows |
| --- | --- | --- |
| It looks at the number and records it before checking anything | 6 | A false shipment uses up the number, and the true one is rejected. That is what happens to D |
| It does not look at `estado` or `uso` | 1 | Orders with a retired key, or one for another use |
| It is enough for `pasa_con` not to be empty | 2 | A signature by sound, or by someone else in programming, counts as if it were by the key it says |
| It accepts `pasa_con_la_clave_adjunta` | 2 | Anyone sends their own key and their order |
| It does not look at `desde` | 4 | It is shown too early |
| It does not compare the SHA-256 | 5 | A copy changed on the way is shown |

One that follows the rules:

```python
def decidir(envio, lista, cumplidas, hoy, sala="sala-3"):
    orden = envio["orden"]
    clave = lista.get(envio["dice_ser"])
    if clave is None or clave["estado"] != "vigente" or clave["uso"] != "proyectar":
        return "clave"
    if envio["dice_ser"] not in envio["pasa_con"]:
        return "firma"
    if orden["sala"] != sala:
        return "sala"
    if not orden["desde"] <= hoy <= orden["hasta"]:
        return "fecha"
    if orden["sha256"] != envio["sha256_de_lo_que_llego"] or not envio["abre"]:
        return "copia"
    if orden["numero"] in cumplidas:
        return "repetida"
    cumplidas.append(orden["numero"])
    return "proyecta"
```

The reasons can go in another order. What cannot change is that the number is recorded at the end. The dates are compared as text because they go year, month and day, with zeros.

**More shipments for trying out yours.** Paste it at the end of your `decidir.py`, outside the `if __name__`, and run the program. The last line says which shipments it decides wrongly:

```python
LISTA_2 = {"cabina-7": {"estado": "vigente", "uso": "proyectar"},
           "cabina-8": {"estado": "vigente", "uso": "proyectar"},
           "cabina-6": {"estado": "retirada", "uso": "proyectar"},
           "luces-2": {"estado": "vigente", "uso": "luces"}}


def envio_de_prueba(dice="cabina-7", pasa=("cabina-7",), adjunta=None, llega="aa", abre=True, **orden):
    orden = {"numero": 300, "sala": "sala-3", "desde": "2027-09-10", "hasta": "2027-09-12", "sha256": "aa", **orden}
    return {"orden": orden, "dice_ser": dice, "pasa_con": list(pasa), "pasa_con_la_clave_adjunta": adjunta,
            "sha256_de_lo_que_llego": llega, "abre": abre}


PRUEBAS = [
    ("good", envio_de_prueba(), "2027-09-11", {"proyecta"}),
    ("first day", envio_de_prueba(), "2027-09-10", {"proyecta"}),
    ("last day", envio_de_prueba(), "2027-09-12", {"proyecta"}),
    ("one day before", envio_de_prueba(), "2027-09-09", {"fecha"}),
    ("one day after", envio_de_prueba(), "2027-09-13", {"fecha"}),
    ("retired", envio_de_prueba("cabina-6", ["cabina-6"]), "2027-09-11", {"clave"}),
    ("another use", envio_de_prueba("luces-2", ["luces-2"]), "2027-09-11", {"clave"}),
    ("not on the list", envio_de_prueba("cabina-9", []), "2027-09-11", {"clave", "firma"}),
    ("passes with one for another use", envio_de_prueba(pasa=["luces-2"]), "2027-09-11", {"firma"}),
    ("passes with another good one", envio_de_prueba(pasa=["cabina-8"]), "2027-09-11", {"firma"}),
    ("attached key", envio_de_prueba(pasa=[], adjunta=True), "2027-09-11", {"firma"}),
    ("another theatre", envio_de_prueba(sala="sala-9"), "2027-09-11", {"sala"}),
    ("copy changed", envio_de_prueba(llega="bb"), "2027-09-11", {"copia"}),
    ("does not open", envio_de_prueba(abre=False), "2027-09-11", {"copia"}),
]
mal = set()
for nombre, envio, hoy, valen in PRUEBAS:
    numeros = []
    if decidir(envio, LISTA_2, numeros, hoy) not in valen:
        mal.add(nombre)
    # After a rejection, the good one is shown. After it is shown, it is a repeat.
    despues = decidir(envio_de_prueba(), LISTA_2, numeros, "2027-09-11")
    if despues != ("repetida" if valen == {"proyecta"} else "proyecta"):
        mal.add(nombre + ", the number")
if decidir(envio_de_prueba(sala="sala-9"), LISTA_2, [], "2027-09-11", "sala-9") != "proyecta":
    mal.add("used by another theatre")
print("Decides wrongly:", mal or "none")
```

**Objective 3 is “achieved”** if you named all six faults, with what each one allows, if your program gives the same as the table in part 2 and if it says `Decides wrongly: none` there.

## 4. The certificates

| Certificate | Decision | What shows it | What is done |
| --- | --- | --- | --- |
| proy-04 | **Accepted** | `OK`, with `-crl_check_all` and both lists | Check the report’s signature |
| proy-09 | **Not known yet** | `OK`, but `-crl_check_all` is missing: OpenSSL received the lists and did not look at them | Repeat with that option |
| proy-12 | **Rejected** | `error 23 at 0 depth`: it is the one revoked | Find out the reason. If it was the key, issue another with a new pair |
| proy-15 | **Rejected** | `error 23 at 1 depth`, `CN = litoral`: the one revoked is the intermediate | Issue it one from an intermediate in force. The same for all those `litoral` signed |
| proy-18 | **Not known yet** | `error 12`: the revocation list has expired | Get the list in force and repeat |
| proy-21 | **Rejected** | `proy-04` signed it, and `error 79`: it is not an authority | Request one from an intermediate and find out why `proy-04` signed |

For `proy-09` and `proy-18`, meanwhile, the report is not accepted. The difference from a rejection is the next step: what is missing is a fact, not a new certificate. “Rejected until we have the list” is valid too, if you said what is left to check.

**What the `OK` of `proy-04` does not say.** Any two of these are valid:

- that this projector signed the report: the signature is checked separately, with the certificate’s key;
- that the film was shown: the signature says who claims it;
- that no one has copied the key;
- that it has not been revoked since the last list;
- that the report is not an old one, repeated.

**Objective 4 is “achieved”** if the six decisions match with their fact, if the next step works and if your two things are true.

## 5. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its shipment and run it with both programs. What the six rules say is what counts.

> **Source:** the case, the programs and the shipments are our own. The results come from running them with cryptography 51.0.1, OpenSSL 3.0.13 and Python 3.12 and 3.14. What `-crl_check_all` does, from the [OpenSSL manual](https://docs.openssl.org/3.0/man1/openssl-verification-options/), which is only linked.
