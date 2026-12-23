---
original: c844de3336d1
---
# Solution: the guide for adding another application

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. Reading a token doesn’t say who made it.** The fields are written by whoever builds the token, and they can put in any issuer and audience they like. **Evidence and smallest test:** `python leer.py` shows three tokens with everything as expected, and `python comprobar.py` rejects one of the three because of the signature. **What was needed:** verifying the signature with the public key `remos` already has configured.

**5. PyJWT looks at the expiry only if the token has one.** RFC 7519 says `exp` is optional, and the library doesn’t warn that it’s missing. **Evidence and smallest test:** remove `"require": ["exp"]` from `comprobar.py` and run `python check.py`: `REVISAR  uno sin vencimiento` appears, with everything else in place. **What was needed:** setting `exp` as required. OpenID Connect demands it in an ID token.

**8. An access token allows something to be requested; it doesn’t tell the application who signed in.** The signature and the audience matching doesn’t change what it was made for. **Evidence and smallest test:** `python check.py`, with a version that doesn’t look at the type, flags `uno de acceso`. With the type compared, it’s rejected. **What was needed:** looking at `typ` in the header, because here the API has the same name as the application and the audience doesn’t separate them.

## The correct ones that look like them

- **1** is correct: the public key is for verifying, not for signing. If it came from the token, whoever wrote the token would choose it.
- **3** is correct: in the lab, the `/vela` token is signed with the usual key, and the only thing that stops it is `iss`.
- **4** is correct: the application can only compare with something it already had.
- **6** is correct: it’s one of the lab’s two valid tokens. A list that names someone else is another matter.
- **7** is correct: the nonce is the one from that attempt and the token hasn’t expired. The function asks the provider nothing.
- **9** is correct and looks like 8: both talk about permissions. Knowing who signed in is one question; what they can do is another.

The wrong ones aren’t the longest on the list: the longest, 7, is correct.
