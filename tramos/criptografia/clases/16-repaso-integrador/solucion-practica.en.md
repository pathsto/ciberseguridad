---
original: 1291a25241f4
---
# A reference solution

The outputs are from the lab, run on macOS with Python 3.12.8 and cryptography 51.0.1.

## 1. Reread

1. Secret keys are faster, and shorter for the same strength. Public-key cryptography needs fewer keys when there are many parties. That's why they're combined.
2. When the parties already share keys and can establish others securely; when a single authority knows and manages all of them; and when there's a single user.
3. Not of all of them. In 2020 the approved ones were RSA, Diffie–Hellman and elliptic curves. Since 2024 there are standards for ML-KEM, ML-DSA and SLH-DSA, designed to resist a large quantum computer. The sentence holds for the earlier ones. P-384 is among them: it's used for now where a tool doesn't come with ML-DSA, and it isn't post-quantum.

## 2. Read the channel

| Field | Who can change it? | What is it checked against? | Who can read it? |
| --- | --- | --- | --- |
| `texto` | Anyone | The signature, with whatever key `publica` says | Anyone |
| `firma` | Anyone | The text and `publica` | Anyone |
| `clave` | Anyone | That the name is on the list | Anyone |
| `publica` | Anyone | **Nothing** | Anyone |
| `vence` | Anyone | **Nothing**. It's compared with today's date and nobody knows who wrote it | Anyone |
| `titulo` | Anyone | **Nothing** | **Anyone**, and it's secret |
| `cifrado` | Anyone | `sha256`, which the same person can write, and HPKE's own check | Only the saw |
| `sha256` | Anyone | The file next to it | Anyone |

There are **five flaws**:

| Flaw | Promise | How it's taken advantage of |
| --- | --- | --- |
| The signature is checked with the key that comes in the message | B | Someone signs with a key of their own, attaches its public key and puts the name `nelida-2` |
| The list says `retirada` and nobody looks | B | Whoever has `nelida-1` goes on giving orders |
| The signed order doesn't say which file it is | C | You take a genuine order and put another file with it, encrypted with the saw's public key |
| The expiry travels unsigned | C | You change the date of an old order that never got cut |
| The title travels unencrypted | A | You read it |

If you merged the first two into one, look again: fixing the first doesn't fix the second. Part 4 shows it.

That `usados` lives in memory is also a flaw of the system. It isn't in `canal.py`, which receives that list ready-made. It turns up in part 5.

**Good decisions:** the signature is checked before reading the order; the number is recorded only on accepting, so a fake order doesn't use up the genuine one's number; the recipient and the number go inside what is signed; and the signature has a context, which separates orders from samples.

## 3. The table

```text
intacto: acepta
byte: archivo
destino: destino
ajena: firma
retirada: clave
cambiado: archivo
vencida: vencida
fecha: firma
repetida: repetida
muestra: firma
titulo: no se lee
```

In `byte`, `no abre` or `firma` are also valid, and in `cambiado`, `firma`: it depends on how you tie the file to the order. In `ajena` and `retirada`, both `clave` and `firma` are valid. In `fecha`, `firma`, or `vencida` if you also left a copy of the date outside and your program reads the signed one.

Against the unfixed channel there are five `DISTINTO`: `ajena`, `retirada`, `cambiado`, `fecha` and `titulo`. There's one `MOTIVO`: `byte` gives `no abre`. HPKE's check rejects it, so it isn't a flaw. It changes by itself when the fingerprint moves into the order.

`byte` and `cambiado` look alike and give different results. A changed byte breaks the check. A whole file, properly encrypted by someone else, doesn't: it opens.

All five flaws have a row. The one that doesn't show is the memory: if the saw restarts, it forgets the numbers already used. The row would be “repeated after a restart,” with the first delivery as the control.

## 4. Fix

| Flaw | What is done |
| --- | --- |
| Key from the message | **Use** the one on the list: `ficha["publica"]` |
| Retired key | **Use** the status, which was already written |
| Loose file | **Move** the fingerprint inside the signed order |
| Expiry | **Move** it inside the signed order |
| Title | **Move** it inside what is encrypted |

The program ends up like this:

```python
def preparar(pedido, molde, privada, clave, publica_agente):
    cifrado = cifrar(json.dumps({"titulo": pedido["titulo"], "molde": molde}), publica_agente)
    texto = json.dumps({
        "numero": pedido["numero"],
        "para": pedido["para"],
        "vence": pedido["vence"],
        "archivo": huella(cifrado),
    })
    return {"texto": texto, "firma": firmar(texto, privada), "clave": clave, "cifrado": cifrado}


def recibir(envio, lista, privada_agente, usados, hoy):
    ficha = lista.get(envio["clave"])
    if ficha is None or ficha["estado"] != "vigente":
        raise Rechazo("clave")
    if not firma_pasa(envio["texto"], envio["firma"], ficha["publica"]):
        raise Rechazo("firma")

    orden = json.loads(envio["texto"])
    if orden["para"] != YO:
        raise Rechazo("destino")
    if hoy > orden["vence"]:
        raise Rechazo("vencida")
    if orden["numero"] in usados:
        raise Rechazo("repetida")
    if huella(envio["cifrado"]) != orden["archivo"]:
        raise Rechazo("archivo")

    dentro = json.loads(descifrar(envio["cifrado"], privada_agente))
    usados.append(orden["numero"])
    return dentro
```

The delivery went from **eight fields to four**, with the same pieces: HPKE, a signature and a hash. `publica`, `vence`, `titulo` and `sha256` no longer travel loose.

There are other good ways. You can sign the text and the encrypted file together, and then the fingerprint is redundant. Or leave an extra field, if the program doesn't use it to decide. The checker accepts both.

Signing the file **separately** isn't enough: you get two good signatures, and someone can put the order from one delivery with the file from another. The checker tests it. Copying the signature inside the encrypted file isn't enough either: the signature is in plain view, and an outsider can copy it into a file of their own. What ties them is the signature covering the file, not the file carrying the signature.

## 5. What's redundant and what's missing

1. **HMAC: not needed.** The signature already says the order didn't change and which key made it. The HMAC adds a secret key the saw would have to keep, and with which it could forge orders. No row improves.
2. **Saving the numbers: needed.** With `--reiniciar`, the same delivery is accepted twice. The `repetida` row is fine and wasn't looking at this: it's missing a companion, “repeated after a restart.” A number can be forgotten once its order has expired. It isn't a cryptographic piece: it's memory.
3. **Certificate: not needed here.** One person signs and the saw has a short list, which arrives by a protected route. With hundreds of keys and many machines, it would help. If you wrote “it depends” with that condition, you said the same thing.
4. **Encrypting twice: not needed.** No requirement asks for it, and it adds a key. The saw's is already hybrid: it combines two methods for agreeing on the secret, in case one fails.
5. **A second copy of the saw's private key: not needed.** The original designs are at the office. If it's lost, another pair is created, the new public key is checked over another route and the pending jobs are sent again. Each copy is another place to steal it from.
6. **Encrypting the order too: it depends.** The visible order shows the number, the date, who it's for and which key signed it. Requirement A talks about the pattern and the title, and that doesn't need it. If how many jobs there are were secret too, the order would have to be encrypted.

**What it doesn't protect**, among other things:

| What | Who deals with it |
| --- | --- |
| Someone deleting a delivery from the folder | The workshop: expect a confirmation, and raise the alarm if it doesn't arrive |
| Someone controlling Nélida's computer and signing from there | Whoever looks after that computer, and retiring the key as soon as it's known |
| Someone controlling the saw: they read each design it receives. With a copy of the private key, also any old deliveries someone may have saved | Whoever looks after the machine. Patterns already cut can be deleted |
| Nélida approving the wrong pattern | A person, before cutting |
| Someone changing the saw's list of keys | Whoever installs it: it mustn't be writable from the folder |
| The size of the file and when it was sent | Nobody, if it doesn't matter. It's written down |

## 6. Your project

1. An example. Yours may have other reasons, if your design explains them:

   | Row | Control | Single change | Result and reason |
   | --- | --- | --- | --- |
   | Changed byte | The untouched backup opens at the organization | One byte of the backup | Rejects: the hash isn't the one in the signed record |
   | Another recipient | The backup made for the organization opens | It's encrypted with another public key, and the record is that backup's | Rejects: it doesn't open with the organization's private key, or the recipient in the record is another one |
   | Retired key | The same order, signed with the current one | Which key signs | Rejects: that key doesn't authorize orders |
   | Repeated | The order, the first time | That it has already been used | Rejects: number already used |
   | Expired | The current order | The date, and it's signed again | Rejects: expired |
   | Another use | The order signed for restoring | The signature's context | Rejects: the signature doesn't pass for that use |

2. For example, in the **expired** one, if you change the date after signing, the signature stops it. You have to sign it again. In the **repeated** one, if it has expired by the second time, the expiry stops it: you repeat it with the same clock. In the **another recipient** one, if you leave the original backup's record, the hash stops it. In the **retired** one, if you also make up a key name, what stops it is that the name doesn't exist.
3. Two that come from the requirements: **the data isn't the order's** (the order is good, the data is different, and it's rejected because of the hash) and **the order is for another agent**. These work too: the agent tries to open one of its own backups and can't; an order repeated after a restart; an old backup with its genuine record, put in place of the new one; a signature from the agent used as if it were a person's.
4. **It isn't the same.** In the project, the backups exist for when the originals are lost. If the organization's private key is lost, none of them is recovered. That key does need a second copy, somewhere else, and a recovery test. In the inventory it goes with who has it, where the second one is and when it was tested. The same piece asks for different care depending on what is lost with it.
