---
original: b5d004913e42
---
# Solution: the guide for the next person in charge

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. An error names one failure and may keep quiet about another.** The client reports the first one it finds. **Evidence and smallest test:** `python3 cliente.py 8134 reservas.remo.test`, before fixing it, says that the name doesn’t match. `python3 cliente.py 8134 turnos.remo.test`, with the name now right, says that the certificate has expired. It was the same certificate. **What was needed:** to separate “this failed” from “the rest is fine.”

**5. The file isn’t what the server presents.** These servers read their certificate when they open. **Evidence:** in part 4, after issuing the new `vencido`, `openssl x509` shows the new dates and the client still says `certificate has expired`. **Smallest test:** `bash emitir.sh vencido reservas.remo.test club` and straight afterwards `python3 cliente.py 8132 reservas.remo.test`, without restarting. **What was needed:** to check from a client, which is where the problem was.

**8. Encrypted doesn’t mean encrypted for the one you think.** The keys are agreed on with whoever answers. Without verification, the client can’t tell the club’s server from another one put in its place. **Evidence:** the server on 8133 has the requested name, dates that are valid now and encrypts just like the others; the only thing that separates it from the good one is the check. **Smallest test:** `python3 cliente.py 8133 reservas.remo.test` gives error 20 and the request isn’t sent. With `--confia ajena.crt`, the same server receives the request: it’s enough for the client to no longer have a reason to reject it. **What was needed:** to ask with whom the keys were agreed on.

## The correct ones that resemble them

- **1** is correct: the name goes in the `ClientHello`, in view, and in TLS 1.3 the certificate is encrypted. `mirar.py` shows it. With TLS 1.2 or with ECH, the sentence would change.
- **2** is correct: the wildcard covers a single part.
- **4** is correct and resembles 3: both talk about what a rejection says. The result also depends on the client, on its list and on its clock. It’s what happens on 8133 with and without `--confia ajena.crt`.
- **6** is correct: in the server’s log, the rejections say “no llegó ningún pedido” (no request arrived).
- **7** is correct and resembles 8: both talk about someone passing themselves off as the server. Here verification is on, and `CertificateVerify` demands a signature with the private key.
- **9** is correct: trusting an authority isn’t limited to one server.

Shortcuts don’t work here: the wrong ones aren’t the longest or the shortest, and the similar ones don’t come in pairs of one right and one wrong.
