---
original: 83078a333de0
---
# Eight tokens for one application

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account with any provider.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python:** on Debian 13 or another Linux, macOS or Windows. You do everything.
- **Without installing anything:** you read the same programs, write the same decisions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your decision. Everything happens on your computer: no program connects to anyone. The only connection is the one that installs the libraries.

The programs and their output are in Spanish. These are the words your function returns: `acepta` is “accept”, `firma` is “signature”, `vencido` is “expired”, `emisor` is “issuer”, `destinatario` is “audience” and `tipo` is “type”. `REVISAR` means “review this one” and `bien` means “fine”.

## 1. Install and issue (25 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder with `cd`, a space and the path to `tramos/seguridad-sistemas/labs/13-ocho-tokens`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `proveedor.py` has to be there.
3. Install two libraries: **PyJWT**, which builds and verifies tokens, and **cryptography**, which does the signatures.

   On **Debian 13**, with the system’s packages. `apt install` installs programs and `sudo` gives it administrator permission to do so:

   ```sh
   sudo apt install python3-jwt python3-cryptography
   ```

   Where the class says `python`, type `python3`.

   On **another Linux or macOS**, in a **virtual environment**: a folder with its own Python, so as not to touch the rest of the computer. The first command creates it, the second activates it and the third installs. One per line:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
   ```

   `--only-binary=:all:` asks for a ready-made version, so nothing has to be compiled. On **Windows**, the commands are in the lab’s README.

   If something fails, look at “If something fails” in that README. If you can’t get it working in 15 minutes, switch to the route without installing: you learn the same.
4. Run `python proveedor.py`. It acts as the provider: it creates a P-384 key, issues eight tokens and shuffles them. It doesn’t save which is which. Leave `check.py` and `probar.sh` unopened: they show more than you want to see now.
5. Look inside one with `python leer.py A`. Open `leer.py` and find the function `parte`. Does it use any key? What does that tell you about putting a secret in a token?

The tokens are valid for 30 days, so you can stop whenever you like.

**To pick up later:** don’t run `proveedor.py` again; the tokens stay in `trabajo/`. If you use a virtual environment, in each new terminal repeat the `cd` and the command that activates it.

## 2. Two readings in English (25 min)

1. Open [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html), search for “3.1.3.7” and read that section. It calls the provider *OP*, and the application, *Client* or *RP*. Answer:
   - Which word does it use to say how the issuer has to match? Is it enough for it to start the same way?
   - Which two situations with `aud` force a rejection?
   - When does the nonce have to be in the token?
   - Which check can be replaced by the TLS connection, and in what case?
2. Open [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) and read §2.3, “Access Token Privilege Restriction”. Answer:
   - Who checks the audience of an access token, and how often?
   - The first paragraph talks about limiting permissions. What happens if the token leaks?
3. With both readings, complete: “The ID token is checked by… to know…. The access token is checked by… to decide…”.

**To pick up later:** save your answers.

## 3. The messages, in order (20 min)

On paper. Nadia signs in to `botes`. These are the ten steps, out of order:

| | Step |
| --- | --- |
| K | The browser hands the code to `botes` |
| L | `botes` checks the ID token and opens the session |
| M | Nadia clicks “Sign in with your federation account” |
| N | The provider answers `botes` with an ID token and an access token |
| O | `botes` makes up a nonce, keeps it in the browser’s session and answers with a redirect to the provider |
| P | With the session already open, `botes` asks the API for the bookings with the access token |
| Q | Nadia shows the provider that it’s her, with her password or her passkey |
| R | `botes` sends the code to the provider, directly, and identifies itself as `botes` |
| S | The browser opens the provider’s page, and takes it the name `botes` and the nonce |
| T | The provider answers with a redirect back to `botes`, with a code that works only once |

1. Put them in order and draw four columns: the person with her browser, `botes`, the provider and the API. Draw one arrow for each step that goes from one column to another.
2. Mark the ones that go directly between servers. Why is it better for the tokens to travel that way and not in the browser’s address?
3. In which step is it decided that it’s Nadia? In which one does `botes` find out?
4. If `botes` forgot the nonce after the second step, which check couldn’t it do?

**To pick up later:** save the drawing.

## 4. Decide before running (30 min)

1. Run `python leer.py`. At the top is what `botes` already knows; below, what each token **says**. It checks nothing.
2. **The decision.** Two are valid and six have to be rejected, each for a single reason: expired, from another issuer, for another application, with the nonce of another attempt, an access token, and one signed with another key. Copy the table and complete it:

   | Token | Is it accepted? | Field that decides | Are you sure? |
   | --- | --- | --- | --- |
   | A | | | |
   | … | | | |
   | H | | | |

3. One of the eight **can’t be decided by reading**. Which ones could it be? What do you need in order to know?
4. One of the valid ones looks different from the other. Which two things change in its form, and why aren’t they a reason to reject it?

The access token also carries the nonce. We put it there so that it fails for a single reason: don’t expect to find it in a real one.

Without installing: use **outputs A**.

**To pick up later:** save the table. Don’t correct it later: you’re going to compare it.

## 5. Write the check (45 min)

`comprobar.py` has been started. The function `decidir` already verifies the signature with the ES384 algorithm.

1. Read it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `jwt.decode_complete(…)` | Verifies the token and returns its parts. If something doesn’t pass, it returns nothing: it raises an **exception** |
   | `algorithms=["ES384"]` | The list of algorithms the application accepts |
   | `try:` … `except X:` | Tries the first part; if exception `X` appears, it does the second instead of stopping the program |
   | `jwt.InvalidTokenError` | The general exception: any reason that doesn’t have its own `except` further up |

2. Predict how many of your eight tokens this version accepts. Run `python comprobar.py` and compare. Which one is now identified that you couldn’t decide before?
3. Run `python check.py`. It sends your function fifteen new tokens and marks with `REVISAR` the ones it answers wrongly.
4. **Step 2.** Replace the line `options={"verify_aud": False},` with these three, and fill in the dots with the names the program already imports:

   ```python
               issuer=…,
               audience=…,
               options={"require": ["exp"]},
   ```

   Predict which marks go away and run `python check.py`.
5. **Step 3.** Add the three missing `except` blocks, below the first and before the general one. The exceptions are `jwt.ExpiredSignatureError`, `jwt.InvalidIssuerError` and `jwt.InvalidAudienceError`. Each one returns its reason: `"vencido"`, `"emisor"` or `"destinatario"`, written exactly like that.
6. **Step 4.** Write the two comparisons PyJWT doesn’t do. `campos.get("nonce")` gives the token’s nonce, or `None` if there isn’t one. `cabecera.get("typ")` does the same with the type. `texto.upper()` turns text into capitals; with `None` it breaks, so check first whether there’s a type. Return `"nonce"` or `"tipo"`. Predict and run after each one.
7. When it says “Todo coincide” (everything matches), run `python comprobar.py` and compare with your table from part 4. For each difference, write down what you had looked at and what you should have looked at.
8. **One more test.** Change `{"require": ["exp"]}` to `{}`. Predict which mark appears, run `python check.py`, and put it back as it was.
9. Write down **a token your function accepts that would still be a problem**. What data or what control would be needed to stop it?

`bash check.sh` does the same as `python3 check.py`. In a real application, the whole sign-in is done with a maintained OpenID Connect library: this function is for knowing what it has to check.

Without installing: read `comprobar.py` and **outputs B**. Write the steps on paper, follow the eight tokens with your finger and say what your version returns for each one. Points 8 and 9 are answered the same way.

**To pick up later:** save your `comprobar.py` and the comparison. When you finish the class, delete the `trabajo` folder.

## 6. The sound archive’s record (30 min)

On paper and with **no help**. Fictional case.

A sound archive keeps radio recordings. Its application, `fonoteca`, lets people sign in with accounts from a provider, `https://cuentas.example/radio`. Its API, `grabaciones`, delivers the audio. All dates are in 2026.

| | Evidence |
| --- | --- |
| A | Since January, `fonoteca` has checked signature, algorithm, issuer, audience, expiry, nonce and type. On 9 October it was tested with a bad token of each kind, and it rejected them all |
| B | When it accepts a token, it looks for the person’s record by the `email` field |
| C | Record 12 was created in March, with Teo’s first sign-in: `sub` `u-31`, `email` `locucion@radio.example`. It has private recordings |
| D | Teo left the radio station in August. In September, the provider gave the address `locucion@radio.example` to Abril, who has her own account, `u-88` |
| E | On 14 October at 10:02 a token was accepted: `iss` correct, `aud` `fonoteca`, `sub` `u-88`, `email` `locucion@radio.example`. Record 12 was opened |
| F | At 10:05, the API received a request to delete a recording from that record, with a valid access token, for `grabaciones`, which only allowed reading. It rejected it |

This is the report going around:

1. “Someone forged a token to pass as Teo.”
2. “The token check answered correctly: it was authentic, still valid and for `fonoteca`.”
3. “Abril signed in with the account Teo had at the provider.”
4. “The API was wrong to reject the deletion: the token was valid.”
5. “Abril was looking for Teo’s private recordings.”

Hand in:

- a verdict on each point and with which evidence: **correct** if the evidence shows it, **wrong** if some of it contradicts it, **unsupported** if none of it shows or contradicts it;
- the cause, in one sentence;
- one change in `fonoteca` so that it doesn’t happen again;
- how you’d test the fix, with one case that has to open record 12 and another that mustn’t;
- what you can’t know from this evidence.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

It comes from a real run of this lab, done on 23 December 2026 on macOS, with Python 3.12.8, PyJWT 2.14.0 and cryptography 50.0.1. In yours, the order, the nonce and the dates change.

**Outputs A.** What `leer.py` showed, turned into a table. `botes` expects the issuer `https://entrada.example/remo`, is called `botes` and sent the nonce `4T3G0Ym8-IFn3cyc`. It’s 18:52 UTC on 23 December 2026. All eight have `alg` `ES384`, `kid` `entrada-1` (the key’s name) and `sub` `r-2071`; every `iss` starts with `https://entrada.example`.

| | `typ` | `iss` ends in | `aud` | `exp` (UTC) | `nonce` |
| --- | --- | --- | --- | --- | --- |
| A | `at+jwt` | `/remo` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| B | `JWT` | `/remo` | `"botes"` | 2026-12-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| C | `JWT` | `/vela` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| D | not present | `/remo` | `["botes"]` | 2027-01-21 18:52 | `4T3G0Ym8-IFn3cyc` |
| E | `JWT` | `/remo` | `"botes"` | 2027-01-22 18:52 | `ZnJBZPttsuXl6V0O` |
| F | `JWT` | `/remo` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| G | `JWT` | `/remo` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| H | `JWT` | `/remo` | `"regatas"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |

A has three more fields: `client_id` `"botes"`, `scope` `"reservas:leer"` and `jti` `"70a29d9fd54c"`.

**Outputs B.** `comprobar.py` as handed out, with those eight tokens:

```text
A acepta
B otro: ExpiredSignatureError
C acepta
D acepta
E acepta
F acepta
G firma
H acepta
```

`check.py`, with that same version. The lines are, in order: a valid one; a valid one with the audience in a list and no type; one that expired yesterday; one for another application; one from another issuer signed with the same key; one signed with another key; one with the nonce of another attempt; an access token; two more access tokens with the type written another way; one with no expiry; one with no nonce; one with no audience; one with no issuer; and one with no signature:

```text
bien     uno válido
bien     uno válido, con el destinatario en una lista y sin tipo
REVISAR  uno vencido ayer. Tu programa devolvió: otro: ExpiredSignatureError
REVISAR  uno para otra aplicación. Tu programa devolvió: acepta
REVISAR  uno de otro emisor, firmado con la misma clave. Tu programa devolvió: acepta
bien     uno firmado con otra clave
REVISAR  uno con el nonce de otro intento. Tu programa devolvió: acepta
REVISAR  uno de acceso. Tu programa devolvió: acepta
REVISAR  uno de acceso, con el tipo escrito at+JWT. Tu programa devolvió: acepta
REVISAR  uno de acceso, con el tipo escrito application/at+jwt. Tu programa devolvió: acepta
REVISAR  uno sin vencimiento. Tu programa devolvió: acepta
REVISAR  uno sin nonce. Tu programa devolvió: acepta
REVISAR  uno sin destinatario. Tu programa devolvió: acepta
REVISAR  uno sin emisor. Tu programa devolvió: acepta
bien     uno sin firma, con el algoritmo none
Casos para revisar: 11 de 15
```

> **Source:** the two readings in part 2 are §3.1.3.7 of [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) and §2.3 of [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html). The steps in part 3 follow §3.1.1 of OpenID Connect Core and §4.1 of [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html), which says the code is used only once. PyJWT’s options and exceptions, from its [usage examples](https://pyjwt.readthedocs.io/en/stable/usage.html). All of them are only linked. The lab and the cases are our own.
