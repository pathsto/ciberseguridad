---
original: d6be9cdd9f82
---
# Who made it and who it’s for

## A token from the inside

The ID token is a **JWT** (*JSON Web Token*): three parts separated by dots.

```text
eyJhbGciOiJFUzM4NCIs… . eyJpc3MiOiJodHRwczov… . 6rRl4zCTfbnF…
       header                    fields              signature
```

The first two look encrypted and they aren’t. They’re text written in another alphabet, **base64url**, and anyone can turn them back without any key. Inside, it says this:

```text
header     alg    ES384
           typ    JWT
fields     iss    https://entrada.example/remo
           sub    r-2071
           aud    botes
           exp    2027-01-22 18:52 UTC
           nonce  4T3G0Ym8-IFn3cyc
```

The standard calls each field a *claim*. It’s a good name: the token **claims** something, and whether to believe it is still open.

## The signature

The provider signs the header and the fields with its **private key**, which only the provider has. The application verifies with the **public key**, which anyone can see. If someone changes one letter, the signature doesn’t pass. If someone builds an identical token and signs it with another key, it doesn’t pass either.

The public key and the expected issuer come from the application’s **configuration**. If they came from the token, whoever writes it would also choose what it’s verified with.

`ES384` is the algorithm: a signature with the P-384 curve. It’s the one we use **for now**, because Debian 13’s library for tokens doesn’t include a post-quantum signature. P-384 isn’t post-quantum, and it will have to be replaced. The application sets which algorithm it accepts: it doesn’t use whichever one the header says.

## The four fields that follow

A passing signature says which key signed it. This is still missing:

| Field | Question | What it stops |
| --- | --- | --- |
| `iss`, issuer | Was it issued by the organisation I expect? | A token from another organisation |
| `aud`, audience | Was it made for me? | A token another application received |
| `exp`, expiration | Is it still valid? | An old token |
| `sub`, subject | Who is it about? | It stops nothing: it’s the answer |

The **issuer** is needed even if the signature passes. One provider can serve several organisations and sign for all of them with the same key. It’s compared in full: `https://entrada.example/remo` is not `https://entrada.example/remo-juvenil`.

The **audience** can come as text, `"botes"`, or as a list, `["botes"]`. Both forms are fine. If the list also names an application that `botes` doesn’t trust, OpenID Connect says to reject it.

## A worked case

This token reaches `botes`. The signature passes with the provider’s key.

```text
iss  https://entrada.example/remo
sub  r-2071
aud  regatas
exp  in 20 minutes
```

1. **Who made it?** The provider: the signature passes and the issuer is the expected one.
2. **Is it still valid?** Yes.
3. **Who is it for?** For `regatas`, another of the federation’s applications. **It’s rejected.**

The token is authentic, and what it says about Nadia may be true. But Nadia signed in to `regatas`. If `botes` accepted it, whoever runs `regatas` would be holding a token that `botes` takes as good for each person who went through there.

## An exception you’ll read in the standard

OpenID Connect allows something surprising: if the application received the ID token **directly from the provider**, over a TLS connection, it can rely on that connection instead of verifying the signature. In this class we always verify it. That way the check doesn’t depend on how the token arrived.

## To complete

`botes` expects `https://entrada.example/remo`. It’s 15:00. The first row is solved. Complete the others:

| Signature | `iss` ends in | `aud` | `exp` | Is it accepted? Which field decides? |
| --- | --- | --- | --- | --- |
| Passes | `/remo` | `botes` | 14:20 | No: `exp`. It expired 40 minutes ago |
| Passes | `/vela` | `botes` | 15:30 | … |
| Doesn’t pass | `/remo` | `botes` | 15:30 | … |
| Passes | `/remo` | `["botes"]` | 15:10 | … |

> **Source:** the list of checks, the rule about other audiences and the exception for the direct connection, from §3.1.3.7 of [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html). That `aud` can be a text or a list and that from the moment of `exp` the token isn’t accepted, from §§4.1.3 and 4.1.4 of [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html). That the key has to belong to the issuer, from §3.8 of [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html). The three are only linked. That the move to post-quantum cryptography has to be sped up, from [NIST’s statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) of 3 December 2026, public domain in the United States; choosing P-384 in the meantime is this stage’s decision. The case and the examples are our own.
