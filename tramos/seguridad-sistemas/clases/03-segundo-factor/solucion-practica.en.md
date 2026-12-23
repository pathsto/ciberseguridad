---
original: 11792105c334
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3 and cryptography 51.0.1. If yours says something else, yours is the one that counts: note it down and look for the cause.

## 1. A code

Second 59 falls in step 1 and second 60, in step 2.

**By hand:** the last byte is `ab`. Its second sign is `b`, which is worth 11. The four bytes start at position 11: `c1`, `39`, `7e` and `ea`. The calculation gives `94287082`, the RFC’s value for second 59 with SHA-1.

```python
    return segundos // PERIODO
```

All 18 match. `int(segundos / PERIODO)` is valid too. If you used just `/`, you get a number with decimals and the program stops with an error. If you used `round`, second 59 falls in step 2.

**What this doesn’t prove:** that the program is secure. It shows that it does the same calculation as the RFC at those six moments.

## 2. The readings

**RFC 6238.** It advises accepting at most one step of delay. Whoever sees the code before it’s used can use it for as long as the window lasts. After a code has been accepted, accepting it again is forbidden: `MUST NOT` is an obligation.

**OWASP.**

| Point | Where it’s looked at |
| --- | --- |
| Type `webauthn.get` | `decidir.py` |
| Challenge equal, unexpired and unused | That it’s equal, in `decidir.py`. That it hasn’t been used, in `atender`, which uses it up. That it hasn’t expired, in neither |
| Origin on the list | `decidir.py` |
| Hash of the RP ID | `decidir.py` |
| The passkey exists and belongs to that account | `atender`: it looks it up among those of the account that’s signing in |
| It’s active, its algorithm is allowed and the signature passes | The algorithm and the signature, in `decidir.py`. That it’s active, in `atender`, if it’s taken off the list when it’s revoked |
| Presence, and verification if required | `decidir.py` |
| The user identifier, if it comes | In neither |
| Extensions and embedded-page notices | In neither |

At least those three checks are missing: the expiry, the identifier and the extensions. Besides, the challenge has to be tied to the session of whoever asked for it. That’s why OWASP asks for a maintained library to be used.

## 3. Once only

As it comes, it fails in two cases: it accepts the same code again, because it doesn’t remember, and it rejects the previous step’s, because it doesn’t look at it.

When you add only the previous step, the marks **go up to four**. One gets fixed and three appear: now a used code goes on working in the next step as well. Widening the window without remembering makes the problem bigger.

```python
    for candidato in (paso, paso - 1):
        if candidato not in cuenta["usados"] and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["usados"].append(candidato)
            return True
    return False
```

There are others that are valid:

- **Recording the code instead of the step.** It rejects repeats. Over time the list grows and it may reject a new code that happens to match an old one: it’s best to delete the ones that have left the window.
- **Keeping only the last accepted step** and requiring a later one. It takes less space. It also rejects the previous code if the current one has already been used, even if nobody used it. The RFC doesn’t require that and doesn’t forbid it.

The program compares with `==` because it’s easier to read. A real site uses `hmac.compare_digest`, which takes the same time whether it matches or not: that way the response time gives nothing away.

**If you have a mark left:**

- «cuando ya es el del paso anterior» (when it’s already the previous step’s): you recorded the clock’s step, not the code’s.
- «después de equivocarse» (after a mistake): you record before comparing.
- «el primer código otra vez, después de aceptar el siguiente» (the first code again, after accepting the next one): you remember only the last one and check whether it’s different. Keep both, or require a later step.
- «un paso que todavía no empezó» (a step that hasn’t started yet): you accept `paso + 1`. It helps with phones that run fast, and here the task doesn’t ask for it.
- «empieza con cero» (starts with zero): you turned the code into a number and lost the zero.

**The questions.**

- A code works for 60 seconds at most: the 30 of its step and the 30 of the next one.
- If the panel restarts, `usados` is left empty and the same code gets in again while it’s still in the window. What’s been used has to be kept somewhere that survives the restart.
- A limit on failed attempts per account is needed.

**What this doesn’t prove:** that the code was sent by the account’s owner.

## 4. Ten responses

| Response | Accepted? | Which piece of data stops it |
| --- | --- | --- |
| A | Yes | |
| B | No | The origin: it’s the test page |
| C | No | The flags: they’re 1, verification is missing |
| D | No | The challenge: it’s from another sign-in |
| E | Yes | 29 is 1 + 4 + 8 + 16: the two that are required are there |
| F | No | The RP ID: it’s the whole centre’s |
| G | No | The signature: it was made with another key |
| H | No | The type: it’s a registration one |
| I | No | The algorithm: ES256 is no longer on the list |
| J | No | The flags: they’re 4, presence is missing |

The signature passes in **nine** and **two** are accepted. The signature passing says that those parts didn’t change and that that key signed them. The other seven are stopped by reading what they say.

J is unusual in practice: a device that checks the person usually reports presence too. The lab builds it by hand so that each case fails for a single reason.

## 5. The decision

At the start there are nine marks out of twelve.

```python
    if datos["challenge"] != esperado["desafio"]:
        return "desafio"
    if datos["origin"] not in esperado["origenes"]:
        return "origen"
    if datos["huella_rp_id"] != huella(esperado["rp_id"]):
        return "rpid"
    if not datos["banderas"] & PRESENCIA:
        return "presencia"
    if not datos["banderas"] & VERIFICACION:
        return "verificacion"
    if credencial["algoritmo"] not in esperado["algoritmos"]:
        return "algoritmo"
    if not firma_pasa(credencial, respuesta):
        return "firma"
```

In this order, 8, 5, 4, 3, 2, 1 and 0 are left. The origin removes three at once: the test page, a name that starts the same and goes on, and another port. The order can be different, even with the signature first: no response is accepted until it has passed every step.

**If you have a mark left:**

- «un origen que empieza igual y sigue» (an origin that starts the same and goes on): you used `startswith`. The full address is compared.
- «de una passkey que tiene copia» (from a passkey that has a copy): you compared the flags with 5. Each one is looked at separately.
- «con otro RP ID» (with another RP ID): you compared the name with the hash. `huella(…)` is missing.

**Without the origin step** three marks come back. In all three cases the signature is good: the browser wrote down the page’s true origin and the device signed it. The signature stops anyone changing it, it doesn’t choose which ones are allowed.

**The same response twice:** the second gives «sin desafío pendiente» (no pending challenge). `atender` takes the challenge out on the first attempt, whether it goes well or badly. It’s the equivalent of recording the used code.

## 6. The deception

Accepts, rejects, the browser refuses, it has no passkey, and `origen`.

The code that’s rejected is Nadia’s, not the other one: whoever gets there first wins. For her the sign is a correct code rejected as repeated, and it’s worth reporting.

The signature carries the **origin** of the page that asked for it. The code carries nothing of the kind. If the panel offers a code as an alternative, the fake page will ask for the code.

**What this doesn’t prove:** how a real browser behaves. `navegador` is a summary of the standard’s rule.

## 7. The map of the caves

**Verdict:**

1. **Unsupported.** Nothing shows that anyone has a copy of the passkey, and nothing rules it out. Nor is it needed to explain what happened: machine 1 got in with a code (A and F).
2. **Wrong.** It accepted the first and rejected the second as repeated (A). It did what it had to do.
3. **Correct.** Bruno typed on his computer the code he had on his phone, and the site rejected it because it had already been used (A and B). The only one that had been accepted is machine 1’s.
4. **Wrong.** The page was another address (C): `mapa-cuevas`, with a hyphen. A browser that follows the standard doesn’t give it a signature for `mapa.cuevas.example`, and if one arrived with that origin, the site rejects it (E).
5. **Wrong.** At 21:03:24 the code was still on Bruno’s screen (B), and the clocks agree (D). So it was the one for the step that started at 21:03:00. At 21:03:11 it was already the current one.

**The cause:** the site lets someone who has a passkey get in with a code, and a code can be passed from one page to another.

**Right now:** close machine 1’s session, which is still open. The map also has to be treated as already copied, and Bruno’s password changed if he typed it on the fake page.

**The change:** accounts with a passkey stop accepting codes. So as not to be locked out if the phone is lost, each person registers a second passkey on another device.

**How to check it:** Bruno signs in with his passkey, and it has to pass. With a correct, unused code from his account, it has to be rejected. Testing only the first doesn’t show that the door is closed.

**What can’t be known:** who is behind machine 1, how many more people received the email and what they did with the map.

The most tempting mistake is 5: shortening the window sounds like more security. The record that prevents it is the detail that the code was still on the screen.
