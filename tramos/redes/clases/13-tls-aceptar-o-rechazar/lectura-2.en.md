---
original: 02c6c8b8e52b
---
# Three checks, and all three have to pass

## What the client does

The server sends its certificate. Before sending a single byte of the request, the client asks itself three questions:

| Check | Question | What it answers it with |
| --- | --- | --- |
| **Authority** | Was it signed by someone I trust? | Its own list of authorities |
| **Date** | Is it valid today? | The certificate’s two dates and **its own clock** |
| **Name** | Is it for the name I asked for? | The name it **asked for** and the ones the certificate carries |

Look at the last column. A good part of the answer isn’t in the certificate: it’s in the client. That’s why the same server can be accepted by one client and rejected by another.

## Authority: building a chain

Each client has a list of authorities to start from, its **trust anchors**. The list comes with the system, with the browser or with the program. The client has to get from the certificate to one of them, signature by signature. That’s the **chain**.

Often there’s a step in between: the authority on the list signed another one, and that other one signed the server. The server then has to send the middle certificate too. If it forgets, the chain is cut short, and the client gives the same error as with an unknown authority.

## Name: what it covers and what it doesn’t

The client compares **the name it asked for** with the ones in the `subjectAltName` field. It doesn’t use the address DNS gave it or any other name that shows up along the way.

- The comparison goes part by part, between dots, and capital letters don’t matter.
- A **wildcard** such as `*.remo.test` covers **a single part**, the first one. It covers `turnos.remo.test`. It doesn’t cover `remo.test` or `hoy.turnos.remo.test`.
- If you asked for an IP address, it has to be written in the certificate as an address. A name doesn’t cover it, even if it leads to that address.

## A solved case

The client asks for `reservas.remo.test`. It trusts only the “Autoridad de prueba del club” (the club’s test authority) and its clock says 23 December 2026. The server presents this certificate:

```text
subject=CN = servidor de prueba
issuer=CN = Autoridad de prueba del club
notBefore=Jan  1 00:00:00 2024 GMT
notAfter=Mar 31 23:59:59 2024 GMT
    DNS:turnos.remo.test
```

1. **Authority.** `issuer` says who signed it: the club’s, which is on the list. It passes. (`issuer` is only text: the client also checks the signature.)
2. **Date.** It expired on 31 March 2024. **It fails.**
3. **Name.** It’s for `turnos.remo.test` and `reservas` was asked for. **It fails.** What `subject` says doesn’t count for this.

Two fail. What does the client show?

```text
RECHAZADO: error 62, Hostname mismatch, certificate is not valid for 'reservas.remo.test'.
```

`RECHAZADO` means rejected. **Only one.** This client reports the first failure it finds and stops. The message says which check failed; it doesn’t say that the others passed. If you fix only the name, the date appears:

```text
RECHAZADO: error 10, certificate has expired
```

**Check:** before asking for a new certificate, review all three things, not just the one the error mentions.

## To complete

In all of them, the client trusts only the club’s authority. The first row is solved. Complete the others with **all** the checks that fail, or “accepts”:

| Asks for | The certificate names | Signed by | Today | Expires | Decision and why |
| --- | --- | --- | --- | --- | --- |
| `fotos.remo.test` | `mareas.remo.test` | club | 5 May | 9 May | Name: the one asked for isn’t in the certificate |
| `fotos.remo.test` | `*.remo.test` | club | 5 May | 9 May | … |
| `fotos.sur.remo.test` | `*.remo.test` | another | 5 May | 9 May | … |
| `FOTOS.remo.test` | `fotos.remo.test` | club | 5 May | 4 May | … |

> **Source:** the signature and date checks, from §§4.1.2.5 and 6.1.3 of [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), which also asks you to look at whether the authority revoked the certificate: this class doesn’t practise that. The comparison of names, from §§2, 6.1.1, 6.2 and 6.3 of [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html). The chain the server sends, from §4.5.1 of [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html); trust anchors, from the [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/) manual. All of them are only linked. The certificate and the errors are output from this class’s lab, on Ubuntu 24.04; the table is our own.
