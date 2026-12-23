---
original: 69b21fb5bf3f
---
# A reference solution

The letters and dates come from the run saved in the practice. In yours the order changes: compare by reason, not by letter.

## 1. Issuing and reading

The function `parte` uses no key: it only turns the base64url back. Whoever has the token reads everything it says. That’s why a secret doesn’t go in a field.

**What this doesn’t prove:** that what you read is true. `leer.py` checks nothing.

## 2. The readings

**OpenID Connect.**

- The issuer has to match **exactly** (*exactly match*). Starting the same way isn’t enough.
- It’s rejected if the application isn’t among the audiences, and also if there’s another one it doesn’t trust.
- The nonce has to be in the token if the application sent it in the request, and with the same value.
- The signature: if the token arrived directly from the provider, the issuer can be validated with the TLS connection instead.

**RFC 9700.**

- It’s checked by the service that receives the token (*resource server*, the API), on **every request**. If the token wasn’t for it, it has to refuse.
- If it leaks, limiting the permissions reduces the damage: it works for fewer things and in fewer places.

The sentence: the ID token is checked by **the application**, to know **who signed in**. The access token is checked by **the API**, to decide **whether to carry out that request**.

## 3. The messages

**M, O, S, Q, T, K, R, N, L, P.**

- **R** and **N** go directly between servers. So does **P**, if `botes` talks to the API from its server. What goes in an address passes through the browser and can stay in its history. The code also goes that way, but it works only once, and whoever exchanges it for tokens has to identify itself as `botes`.
- The provider decides that it’s Nadia, in **Q**. `botes` only finds out in **L**, when it checks the ID token. The browser having come back with a code (K) doesn’t yet tell it who she is.
- Without the saved nonce, `botes` can’t check that the token answers **this** attempt.

## 4 and 5. The eight tokens

| Token | Is it accepted? | What decides |
| --- | --- | --- |
| A | No | The type: `at+jwt` in the header. Everything else matches |
| B | No | `exp`: it expired the day before |
| C | No | `iss`: `/vela` isn’t `/remo`. The signature passes |
| D | **Yes** | Everything passes. It has `aud` in a list and no `typ` |
| E | No | `nonce`: it’s from another attempt |
| F | **Yes** | Everything passes |
| G | No | The signature: another key signed it |
| H | No | `aud`: it’s for `regatas` |

**The one that can’t be decided by reading** is the signature one. Going by what they say, D, F and G are fine. What’s missing is the public key and a program to do the calculation. It’s the reason reading a token isn’t enough.

**The valid one that looks different** is D. A list with a single audience is worth the same as a text, and `typ` is optional.

`comprobar.py` as handed out accepts six: it rejects the signature one and the expired one, which comes out as `otro: ExpiredSignatureError` because it doesn’t have its own `except` yet. One solution:

```python
    try:
        partes = jwt.decode_complete(
            token,
            clave_publica,
            algorithms=["ES384"],
            issuer=EMISOR,
            audience=CLIENTE,
            options={"require": ["exp"]},
        )
    except jwt.InvalidSignatureError:
        return "firma"
    except jwt.ExpiredSignatureError:
        return "vencido"
    except jwt.InvalidIssuerError:
        return "emisor"
    except jwt.InvalidAudienceError:
        return "destinatario"
    except jwt.InvalidTokenError as error:
        return "otro: " + type(error).__name__

    cabecera, campos = partes["header"], partes["payload"]
    if campos.get("nonce") != nonce_enviado:
        return "nonce"
    if cabecera.get("typ", "JWT").upper() != "JWT":
        return "tipo"
    return "acepta"
```

Of the 11 marks at the start, 8 are left with step 2, 5 with step 3, 3 with the nonce and none with the type. If you wrote the type before the nonce, the count in the middle is different. Comparing `iss` and `aud` by hand, or looking at the type first, is also fine: with a single reason per token, the order doesn’t change the result.

**If you still have a mark:**

- “uno sin vencimiento” (one with no expiry): `"require": ["exp"]` is missing. It’s the one that appears in point 8.
- “uno de acceso, con el tipo escrito at+JWT” or “application/at+jwt” (an access token with the type written that way): you looked for `at+jwt` and nothing else. Those names aren’t case sensitive and have a long form. Say what you accept, instead of what you reject.
- “uno válido, con el destinatario en una lista y sin tipo” (a valid one, with the audience in a list and no type): you required `typ` to be there, or `aud` to be a text.
- “uno sin nonce” (one with no nonce), with a `KeyError`: you used `campos["nonce"]`, which breaks if it’s missing. Use `campos.get("nonce")`.

**A token that passes and would be a problem.** There are several:

- The same valid token, used twice. It’s stopped by deleting the nonce from the session after using it.
- One with `aud` `["botes", "regatas"]`. PyJWT accepts it because `botes` is there. If `botes` doesn’t trust `regatas`, OpenID Connect says to reject it: the whole list has to be looked at.
- The token of a person whose account was closed a minute ago. In that same attempt, it passes until it expires. A short expiry makes that time shorter.

**What this doesn’t prove:** that the whole sign-in is secure. You tested the decision about a token, not how it arrived or how the session is kept.

## 6. The sound archive

1. **Wrong.** The token passed every check (A, E), and it didn’t claim to be Teo’s: its `sub` is `u-88`, and Teo’s is `u-31` (C).
2. **Correct.** The checks in A passed, and E shows the expected issuer and audience. The check answers whether the token is good, and it was.
3. **Wrong.** They’re two accounts: `u-31` and `u-88` (C, E), and Abril’s is the second (D). What they share is the email address.
4. **Wrong.** The access token only allowed reading, and the request was to delete (F). A token being valid isn’t enough: RFC 9700 asks to check also that it’s good for that action.
5. **Unsupported.** The evidence shows that record 12 was opened and that there was a request to delete. It doesn’t say what anyone was looking for. The application opened that record by itself.

**The cause:** `fonoteca` recognises the person by their email, and the email passed to someone else.

**The fix:** save the pair `iss` and `sub` in each record, and search by that pair. The email stays as something to display. Old records have to be given the `sub` recorded at their first sign-in, not that of whoever has that email today.

**How to test it:** a token with `sub` `u-31` and another email opens record 12. One with `sub` `u-88` and `locucion@radio.example` doesn’t: it creates or opens Abril’s.

**What can’t be known:** whether Abril got to listen to anything, who pressed “delete” and why, and whether the same happened with other addresses.

The most tempting mistake is 1: someone saw what wasn’t theirs, so the token must be fake. The evidence that prevents it is E, read field by field. Adding more checks to the token wouldn’t have changed anything.
