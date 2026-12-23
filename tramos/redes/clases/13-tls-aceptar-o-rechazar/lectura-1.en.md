---
original: 65ddf68cd268
---
# What TLS protects and what stays in view

## The tablet on the dock

Fictional case. At a rowing club, a tablet on the dock shows which boat is free. It asks `https://reservas.remo.test`. It shares the wifi network with everyone waiting their turn.

Three reminders, because the class rests on them:

- **DNS** translates a name into an IP address.
- **TCP** opens a connection between two programs and delivers the bytes in order.
- **HTTP** is the form of the request and of the response. With `http://`, those messages travel over the TCP connection just as they’re written: whoever can copy the packets reads them.

**TLS** (*Transport Layer Security*) goes in the middle, between TCP and HTTP. With `https://` this is what happens, in order: the TCP connection opens, the two programs do the TLS **handshake** and only then does the HTTP request travel. TLS gives three things:

- **Nobody on the path reads** the content.
- **Nobody on the path changes it** without it being noticed.
- **The client knows who it’s talking to**, if it checks the server’s certificate.

The first two depend on the third. Encrypting for the wrong person is no use at all.

## What can still be seen

TLS goes inside TCP, and TCP inside IP. The outer headers aren’t encrypted: without them, the routers wouldn’t know where to send the packet.

| Whoever copies the packets on the wifi | Can they see it? |
| --- | --- |
| The two IP addresses and the ports | Yes |
| When there’s an exchange and how many bytes go each way | Yes |
| The requested name, `reservas.remo.test` | Yes, unless ECH is used |
| The path, `/reservas`, and the HTTP headers | No |
| The response | No |

Why can the name be seen? A single server can serve several sites, each with its own certificate. The client says which one it wants in its first message, in a field called **SNI** (*Server Name Indication*). At that point there are no keys to encrypt with yet.

**ECH** (*Encrypted Client Hello*) is a recent extension that encrypts that name as well. Both sides have to use it. It doesn’t hide the destination address, and the name may be seen elsewhere, such as in an unencrypted DNS query.

Sizes tell something too. If a site has few pages and each one weighs a different amount, the size may be enough to guess which one was opened.

## The TLS 1.3 handshake

These records are real: they were noted down by a program placed between a client and a server of our own, without decrypting anything. A **record** is the unit in which TLS sends its bytes.

```text
cliente  -> servidor    512 bytes  handshake, a la vista: ClientHello
servidor -> cliente     122 bytes  handshake, a la vista: ServerHello
servidor -> cliente       1 bytes  ChangeCipherSpec
servidor -> cliente      23 bytes  datos cifrados
servidor -> cliente     495 bytes  datos cifrados
servidor -> cliente      96 bytes  datos cifrados
servidor -> cliente      69 bytes  datos cifrados
```

The program writes in Spanish: `cliente` is client, `servidor` is server, `a la vista` is in view and `datos cifrados` is encrypted data.

1. **ClientHello**: the client offers versions and algorithms, sends its part for agreeing on a key and says the name it’s looking for.
2. **ServerHello**: the server chooses and sends its part. With both parts, each side works out the same keys. Whoever is only watching can’t work them out.
3. **From there on, everything in the handshake is encrypted**, including the certificate. `ChangeCipherSpec` carries no information: it’s kept so that some devices on the path, which expect to see TLS 1.2, don’t cut the connection.

Up to version 1.2, the certificate travelled in view. In the practice you’ll compare the two.

## What a certificate ties together

A **certificate** is a signed document that ties four things together:

- one or more **names**: who it’s valid for;
- a **public key**;
- two **dates**: from when and until when;
- the **signature** of an **authority** (*certificate authority*, CA), which vouches for that tie.

The public key has a partner, the **private key**, which the server keeps and never sends. What’s signed with the private one is checked with the public one.

The certificate is shown to anyone who connects, so anyone can copy it. That’s why showing it isn’t enough: in the next message, `CertificateVerify`, the server **signs the handshake with its private key**. Whoever copied the certificate can’t make that signature.

A certificate doesn’t say that the site is honest or that its data is true. It says that this key is the one for that name.

> **Source:** the order of the handshake, which messages are encrypted and what each one is for, from §2 of [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html); `CertificateVerify`, from its §4.5.2; `ChangeCipherSpec`, from its appendix E.4, and what sizes tell, from F.3. SNI, from §3 of [RFC 6066](https://www.rfc-editor.org/rfc/rfc6066.html). That the name stays in view, and what changes with ECH and what doesn’t, from §1 of [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html). What a certificate ties together, from §§4.1.2.5 and 6 of [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). All of them are only linked. The case is our own; the records are output from this class’s lab, trimmed.
