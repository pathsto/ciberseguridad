---
original: 1624589c263a
---
# Fixing the cause

## Why turning the check off fixes nothing

Many programs have an option to carry on even if the certificate isn’t valid. It’s sometimes recommended with a soothing sentence: “the connection is still encrypted anyway.”

It’s true that it’s still encrypted. The question is **with whom**. The keys are agreed on with whoever is at the other end, whoever that may be. Someone sitting on the path can answer in the server’s place, with a certificate they made themselves. The client that doesn’t check accepts it, encrypts the request for that person and sends it to them.

Besides:

- **It doesn’t change the server.** The certificate is still wrong for every other client.
- **It covers up whatever comes next.** If next month the failure is a different one, nobody finds out.
- **It stays.** What was turned off “for a while” gives no error to remind anyone.

That’s why in this class it’s never turned off, not even for a test. A rejection isn’t the problem: it’s the client telling you that there is one.

## From the failure to the cause

| What this class’s client says | Possible causes | The fix |
| --- | --- | --- |
| `Hostname mismatch` | Another name was asked for, one is missing from the certificate, or another server answered | Ask for the right name, or issue a certificate that includes it |
| `certificate has expired` | Nobody renewed it, or the server is still using the old one | Renew it **and** make the server load it |
| `certificate is not yet valid` | The client’s clock is slow, or the certificate starts later on | Look at the clock first |
| `unable to get local issuer certificate` | The authority isn’t on the client’s list, or the middle certificate is missing | Complete the chain, use a known authority, or add that authority after checking whose it is |

The wording changes with the program and the version. `curl` exits with 60 for all three failures in the practice, and the reason is in the text.

Notice that in all four cases the TCP connection opened. The server is on, the route works and the port accepts connections. And there’s no HTTP code, because the request wasn’t sent.

## Renewing isn’t loading

There are servers that read the certificate only once, when they start. If you replace the file, the program keeps presenting the one it has in memory. The disk is fine and the clients keep rejecting.

You have to restart the server or ask it to reread its configuration. And you check it **from a client**, not by looking at the file.

## Adding an authority is a big decision

If the authority is unknown, adding it to the list makes the error disappear. But the client doesn’t start trusting that server: it starts trusting **everything that authority signs, for any name**.

Sometimes it’s the right thing, for example with an organisation’s own authority. First you have to know whose it is, and find that out by another route. Having it sent by the very server that’s in doubt proves nothing.

## To decide without help

Fictional case. In a library, three machines visit `catalogo.biblio.test`:

- The one at the entrance accepts it.
- The one in the storeroom says `certificate is not yet valid`.
- The one in the reading room, installed yesterday, says `unable to get local issuer certificate`.

Before the check questions, write down what you’d look at first on each one and whether you’d touch the server. The reading doesn’t solve it.

## To take with you

- TLS hides the content. The addresses, the sizes, the times and, without ECH, the requested name stay in view.
- The client accepts only if all three pass: authority, date and name. The error may name one and keep quiet about another.
- The decision also depends on the client: on its list, its clock and the name it asked for.
- Turning the check off leaves the channel encrypted and doesn’t say with whom. Fix the cause and check it from a client.

> **Source:** that with the check turned off a client accepts almost any certificate, from the documentation of Python’s [ssl](https://docs.python.org/3/library/ssl.html) module (`CERT_NONE` and “Verifying certificates”); that it’s best avoided and how to indicate an authority of your own, from curl’s [SSL CA Certificates](https://curl.se/docs/sslcerts.html). That the handshake signature is what proves who the server is, and that adding a trust anchor calls for great care, from §4.5.2 and appendix C.2 of [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html). All of it is only linked. The causes in the table and the case are our own; the wording of the errors comes from this class’s lab.
