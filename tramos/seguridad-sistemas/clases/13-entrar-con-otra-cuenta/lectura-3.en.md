---
original: 7cfc5e06854d
---
# Which attempt and which type

To compare with your table from reading 2: the second isn’t accepted, because of `iss`. Neither is the third, because of the signature: whatever the fields say doesn’t count. The fourth is accepted.

## The nonce: is it the answer to this attempt?

A token can be properly signed, be for `botes` and still be valid, and not be the answer to what’s happening now. It may be the one from a sign-in ten minutes ago, copied and sent again.

To notice this, the application makes up a random value for each sign-in attempt, the **nonce**:

1. It keeps it in the browser’s session.
2. It sends it to the provider with the request.
3. The provider copies it, untouched, into the ID token.
4. The application compares the one in the token with the one it kept. If it’s missing or different, it rejects.

The value is set by the one asking. If the provider set it, the application would have nothing to compare it with.

## The type: what was it made for?

Often the audience is enough to separate the two tokens: the ID token is for the application and the access token is for the API. But here the bookings API is also called `botes`. Both carry `aud` equal to `botes` and the same issuer, and they’re signed with the same key.

The header tells them apart. An access token in JWT format, according to RFC 9068, has `typ` set to `at+jwt`. The ID token usually has `JWT`, or no `typ` at all: the field is optional.

One detail: those names aren’t case sensitive, and the standard also allows the long form, `application/at+jwt`. A program that looks for exactly `at+jwt` lets `at+JWT` through. It’s firmer to say what’s accepted (`JWT`, or nothing) and reject everything else.

## What the library does and what it doesn’t

**PyJWT** is a Python library that verifies tokens. It does what it’s asked, and says nothing about what it wasn’t asked:

| Check | Does PyJWT do it? |
| --- | --- |
| Signature, with the algorithm on the list | Yes |
| `iss` and `aud` | Yes, if it’s told which ones to expect |
| `exp` | Yes, **if the token has it**. Without `exp` it passes, unless it’s set as required |
| `nonce` | No. It doesn’t know what you sent |
| `typ` | It doesn’t compare it |

The library not raising an error means that **what it was asked** passed.

## After accepting

With everything in order, the application knows who signed in. Three things are left that the token doesn’t settle:

- **Which record to open.** What identifies a person is the pair `iss` and `sub`. The standard promises that the pair is never given to someone else. It promises nothing about the email or the name: they can change or pass to another person.
- **What they can do.** Nadia having signed in doesn’t say she can delete other people’s bookings. The application decides that.
- **What happened afterwards.** This check asks the provider nothing. If Nadia’s account is closed at 15:05, a token issued at 15:04 is still accepted in that attempt, as long as it hasn’t expired.

## To decide without help

Fictional case. A workshop that restores tower clocks uses an application, `campanario`, which checks signature, algorithm, issuer, audience and expiry. It doesn’t compare the nonce or the type. Its API for drawings is called `planos`, and access tokens are issued with that audience.

Someone proposes in the meeting: “let’s add only the type; the nonce adds nothing, because the token expires in five minutes”.

Before the check, write what stops an access token at `campanario` today, what’s left open during those five minutes and what you’d add first. The reading doesn’t solve it.

## To take away

- The ID token says who signed in. The access token allows something to be requested. One doesn’t replace the other.
- Accepting a token means checking who signed it, which organisation issued it, who it’s for, how long it’s valid, which attempt it answers and what type it is.
- What’s expected comes from the configuration and the session, not from the token.
- A library checks what it’s asked to. Your program compares the rest.

> **Source:** the nonce and what to do if it’s missing or doesn’t match, from §§2 and 3.1.3.7 of [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html); that only `iss` and `sub` together identify the person, from its §5.7. The `at+jwt` type and its long form, from §§2.1 and 4 of [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html). That `typ` is optional and not case sensitive, from §5.1 of [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html). That the rules for each kind of token have to exclude one another, from §3.12 of [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html). What PyJWT checks, from its [usage examples](https://pyjwt.readthedocs.io/en/stable/usage.html) and from this class’s lab. All of them are only linked. The cases are our own.
