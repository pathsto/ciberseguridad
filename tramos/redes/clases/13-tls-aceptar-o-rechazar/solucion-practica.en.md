---
original: 72a79f041a9d
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3 and OpenSSL 3.0.13. If yours says something else, yours counts: write it down and look for the cause.

## 1. What travels encrypted

- **In view:** `ClientHello` and `ServerHello`.
- **Encrypted:** `EncryptedExtensions`, `CertificateRequest` if it’s used, `Certificate`, `CertificateVerify` and `Finished`, the server’s and the client’s. The figure puts them between braces `{}`. The application data goes between square brackets `[]`, encrypted with other keys.

The scripts leave the keys in a new folder under `/tmp`, outside the repository. `umask 077` makes it so that only your user can read them.

| | TLS 1.3 | TLS 1.2 |
| --- | --- | --- |
| Requested name, from client to server | Can be read | Can be read |
| Certificate, from server to client | Can’t be read | Can be read, in the third record |
| Response | Can’t be read | Can’t be read |

In 1.3, what’s in view ends at the `ServerHello`. After that there are four encrypted records. There being four, and one of them 495 bytes long, suggests the certificate, but `mirar.py` can’t confirm it.

**What this doesn’t prove:** that nobody can know anything. The addresses, the sizes and the requested name were left in view. Nor does it show what a client with ECH does: the lab’s doesn’t use it.

## 2. Reading the certificates

- The private key is created by step 1, `openssl req -new`, in `nueva.key`.
- The signing is done with `-keyfile "$carpeta/$autoridad.key"`: the authority’s.
- The name is set by the authority, in `subjectAltName` in `reglas.cnf`, and not by the request.
- The request, `pedido.csr`, carries the **public** key. The private one stays in another file.

| | Authority | Date | Name | What the client shows |
| --- | --- | --- | --- | --- |
| `bueno` | Passes | Passes | Passes | Accepts |
| `nombre` | Passes | Passes | **Fails** | Name |
| `vencido` | Passes | **Fails** | Passes | Date |
| `ajeno` | **Fails** | Passes | Passes | Authority |
| `doble` | Passes | **Fails** | **Fails** | Name. It doesn’t show the date |

If you predicted the date for `doble`, your table is still right. Which of the two comes up first depends on the program: in part 3, `curl` names the other one. What matters is that you wrote down both.

## 3. Five servers and one client

There was a TCP connection to all five. Only on 8130 did an HTTP request arrive. On the others the client cut off before sending it and said why: the server’s log keeps the reason too.

| Command | Result | Why |
| --- | --- | --- |
| 8131, `turnos` | Accepts | The name the certificate carries was asked for |
| 8134, `turnos` | Rejects because of the date | The name now matches, and the failure that was covered up appears |
| 8130, `127.0.0.1` | Rejects because of the name | An address was asked for, and the certificate carries only a name |
| 8133, trusting `ajena` | Accepts | Same server, another list |
| 8130, trusting `ajena` | Rejects because of the authority | With that list, the club’s authority is the unknown one |

`curl` exits with 0 on 8130 and with 60 on 8132 and 8134. The 60 comes out on 8131 and 8133 too: the code doesn’t separate the failures, the text does. On 8134, this `curl` names the **date** and `cliente.py`, the **name**. It’s the same certificate, with the same two failures. Whoever fixes only what the error names will make a different fix depending on which program they look at, and both are left half done.

**8133.** The only thing that sets it apart is who signed. Anyone can set up an authority and sign themselves a certificate with that name and those dates: it’s what `autoridad.sh` does. Without the check, the client would have sent the request, nicely encrypted, to a server whose owner it doesn’t know.

**What this doesn’t prove:** that 8133 belongs to an impostor. It may be a mistake by someone at the club. All the client knows is that it can’t get to a known authority.

## 4. Fixing the cause

1. The client keeps rejecting with `certificate has expired`, even though the file has the new dates. Both are telling the truth: one talks about the disk and the other about what the server presents. `servidor.py` read the certificate when it opened.
2. After restarting, it accepts.
3. One way of fixing the others:

| | Cause | Change | Discarded |
| --- | --- | --- | --- |
| `nombre` | The certificate is for another name | `bash emitir.sh nombre reservas.remo.test club` | Asking for `turnos`: the club wants `reservas` there |
| `ajeno` | It was signed by an authority nobody recognises | `bash emitir.sh ajeno reservas.remo.test club` | Adding that authority to the clients |
| `doble` | Name and date | `bash emitir.sh doble reservas.remo.test,turnos.remo.test club` | Fixing only what the error said |

Adding `turnos.remo.test` to `nombre`, or using the wildcard `'*.remo.test'` in `doble`, in quotes, is valid too. The wildcard covers both requested names and also any other with a single part: it’s more than what’s needed.

4. All five give “ACEPTADO” (accepted).
5. They’d start accepting **any certificate that authority signs, for any name**. Whoever has its key could present themselves as `reservas.remo.test` or as any other site to those clients.

**What this doesn’t prove:** that 8133 is fine. It now presents a certificate from the club, but it’s still unknown who put the previous one there. That’s looked into separately.

## 5. Six cases to decide

Round 13:

| | Answer | What decides it |
| --- | --- | --- |
| A | `accepts` | Capital letters don’t count |
| B | `date` | It starts being valid tomorrow |
| C | `authority` | “Otra autoridad” isn’t on the list |
| D | `name` | `*` covers a single part, and `reservas.sur` is two |
| E | `name date` | It’s for `turnos`, and it expired two hours earlier |
| F | `accepts` | It carries two names, and one is the one asked for |

In the other rounds the cases and the order change. If `check.sh` says “Todo coincide” (everything matches), your decision is right.

## 6. The radio station’s report

**Verdict:**

1. **Wrong.** The file carries both names, is in date and was signed by the radio station’s authority (D). Issuing another one like it changes nothing while the server doesn’t read it.
2. **Unsupported.** The client reports only the first failure. On `movil` the authority failed, and C says nothing about the name. A tells us more: the server presents a certificate that isn’t valid for `programas.radio.test`. `movil` probably receives the same one.
3. **Correct.** The file is valid for `programas` (D), and `cabina` received one that isn’t (A). They’re different. B adds that the one being presented is valid for `vivo`, and E explains it: the server has been open since before the new one was issued.
4. **Wrong.** The connections go to 198.51.100.7, which is `antena`, the right server (A and C). `vivo` was accepted right there (B).
5. **Wrong.** It would still be encrypted, but `cabina` would accept anyone who answered. Besides, it doesn’t fix `movil`, and the real fix is shorter than the patch.

**Causes and fixes:**

1. The server is still using the previous certificate, which isn’t valid for `programas`. That’s why the new address hasn’t worked since day one, and `vivo` kept working. It has to be restarted or made to reread its configuration.
2. `movil` doesn’t have the “Autoridad de la radio.” It has to be added, after checking by another route that the file is the radio station’s.

**What will happen:**

| | `cabina` | `movil` |
| --- | --- | --- |
| Today | The name fails | The authority fails |
| After reloading the server | Accepts | The authority fails |
| After adding the authority on `movil` | Accepts | Accepts |

If you start with `movil`, it will probably go from failing on authority to failing on name, until the server is reloaded. It isn’t certain, because it’s unknown who signed the previous certificate. Both orders work. You check it from `cabina` and from `movil`, asking for `programas.radio.test`, and not by looking at the file.

**What can’t be known:** when the previous certificate expires, who signed it, which other names it carries and why `movil` doesn’t have the authority.

The most tempting mistake is 1: the message talks about the name, and you correct the file. The test that prevents it is D.
