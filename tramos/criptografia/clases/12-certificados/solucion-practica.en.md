---
original: 02f3e9d69a8d
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with OpenSSL 3.0.13. It was also run on macOS, with OpenSSL 3.6.4 and 4.1.1, and gave the same errors. If yours says something else, yours counts: note it down and look for the cause.

## 1. The chain

`subject` is `reloj-07`, `issuer` is `norte`, and it says `CA:FALSE` and `Digital Signature`. Verification gives `OK`: from the clock to `norte`, and from `norte` to the root.

**What this doesn't demonstrate:** that anyone has looked at whether the certificate still stands. Nor that whoever shows it has its private key.

## 2. The readings (optional)

**§4.2.1.9.**

- It can't. If the field is missing, or it's there and doesn't say it's an authority, that key must not be used to check certificates.
- It doesn't count. The note in parentheses says the last certificate isn't an intermediate and isn't included in the limit. It adds that it's usually an end entity's, though it can also be an authority's.

**§3.3.**

- A change of name and a change in the relationship between the holder and the authority, for example someone who stops working at the organization.
- The serial number.
- Because it's signed: whoever hands it out can't change it without it showing.
- Up to a week: until the next list is due. Whoever verifies can take longer if they don't look for it.

## 3. Three doubtful chains

| Case | Does it pass? | Why |
| --- | --- | --- |
| 1 `reloj-07`, without `norte` | No, error 20 | The chain is cut: nobody gave the desk the signer's certificate |
| 2 `reloj-99`, signed by `reloj-07` | No, errors 79, 25 and 32 | The signatures are fine; `reloj-07` wasn't allowed to sign certificates |
| 3 `reloj-08`, with an intermediate's limits | **Yes** | It's the last in the chain, and `norte`'s `pathlen:0` doesn't count it |
| 4 `reloj-98`, signed by `reloj-08` | No, error 25 | Now `reloj-08` is in the middle, and `norte` allows no authority below it |

`emitir.sh` asks nothing: it signed all three without complaint.

**The three errors in case 2**, with their line in `limites.cnf`:

- **79, `invalid CA certificate`**, at `reloj-07`: `CA:FALSE`.
- **25, `path length constraint exceeded`**, at `norte`: `pathlen:0`, because a certificate was left between `norte` and the final one.
- **32, `key usage does not include certificate signing`**, at `reloj-07`: `keyUsage` says `digitalSignature` and not `keyCertSign`.

In case 4, `reloj-08` has an authority's permissions, so 79 and 32 disappear. What stopped it was the limit the root had put on `norte`. That's the reason for having it: it doesn't prevent the mistake, it prevents it from spreading.

**Case 1 and a stranger** can give the same error 20: no certificate was found for the signer. Before saying the clock is fake, I'd ask for the intermediate certificates and try again.

**What this doesn't demonstrate:** that `reloj-99` is part of a deception. The error says which limit wasn't met.

## 4. The theft

The list doesn't name the clock: it has its certificate's serial number, the same one from part 1.

| Desk | Does it pass? | What it's missing |
| --- | --- | --- |
| 1 Doesn't ask, no list | **Yes** | Asking for the lists to be looked at, and having one |
| 2 Asks, with Monday's | **Yes** | A newer list. The one it has is genuine and current |
| 3 Asks, with the new one | No, error 23 | Nothing |
| 4 Asks, no list | No, error 3 | The list. The rejection says nothing about the clock |
| 5 Doesn't ask, with the new one | **Yes** | Asking: giving it the list isn't enough |

The stolen clock gets in at 1, 2 and 5.

**Eight days later,** `reloj-08` gives error 12, `CRL has expired`, even though nobody revoked it. Whoever requires a current list depends on the authority publishing on time.

**The word OK.** The output says `OK` and the code is 2. OpenSSL took `-crl_check` and what follows as certificate names, couldn't open them and verified the clock without looking at the list. A program that looks for `OK` accepts a stolen clock. One that looks at the code rejects it. The options go before the certificate, and you look at the code.

**The new certificate** passes: its serial number isn't on the list, and its key is a different one, which the thief doesn't have.

**What this doesn't demonstrate:** that each desk receives the list. Here you gave it to them.

## 5. The program (optional)

As delivered, it fails on five: the revoked one, `norte`'s missing list, the expired one, the revoked intermediate and the root's missing list.

With point 3, **two** marks are left:

```sh
if openssl verify \
    -trusted "$carpeta/raiz.crt" \
    -untrusted "$carpeta/cadena.pem" \
    -crl_check \
    -CRLfile "$carpeta/norte.crl" \
    "$certificado"
```

With point 4, none:

```sh
if openssl verify \
    -trusted "$carpeta/raiz.crt" \
    -untrusted "$carpeta/cadena.pem" \
    -crl_check_all \
    -CRLfile "$carpeta/norte.crl" \
    -CRLfile "$carpeta/raiz.crl" \
    "$certificado"
```

Verifying in two commands, first the intermediate and then the clock, also works, if both are required to pass.

**If you have a mark left:**

- “un reloj en regla” (a clock in good standing), with error 3: you ask to look at the whole chain and gave only one list.
- “un reloj en regla, cuando la raíz revocó a norte” (when the root revoked norte): you left `-crl_check`, which only looks at the end.
- “falta la lista…” (the list is missing): your program carries on if the file isn't there. It has to reject.
- The two that should be accepted, with messages about files that can't be found: the options ended up after `"$certificado"`, or a backslash `\` is missing.

**A case that passes and would be a problem.** There are several: a clock stolen yesterday, if the list is from before yesterday; a stolen clock nobody reported; `reloj-07`'s certificate shown by someone else, who copied it. The first two shrink with more frequent lists and an easy way to report. The third is stopped by the sheet's signature: the program has to check it with that certificate's key.

## 6. The rain gauges

**Verdict:**

1. **Wrong.** It does look at them: in the test it rejected `pluvio-31` because of the list from the 11th (E), and `costa`'s because of theirs (F).
2. **Wrong.** It was published on Wednesday 11 at 10:00 (C), and the measurement was accepted on Thursday 12 (D).
3. **Correct.** It downloaded the one from Monday 9, only looks for another when it expires, and that one was good until the 16th (A, B). Besides, with the one from the 11th it rejects it (E).
4. **Unsupported.** The key was in plain view (C), and someone else may have used it. It may also have been the device itself, broken or blocked. The signature passes in both cases.
5. **Wrong.** The only error is that the list has expired (F). If the program knew of a revocation, it would also show `certificate revoked`.

**The cause:** the program kept a genuine, current list from before the revocation.

**The fix:**

- **In the program:** look for the list every day, instead of waiting for it to expire.
- **At `sierra`:** publish lists that last less, for example one day. That way an old list can't be used for a week. The price is that a delay at `sierra` stops the zone sooner.

**`pluvio-31`** needs a new key pair and a new certificate. Another certificate for the same key doesn't work: the copy from the folder would get back in. **`costa`** has to publish a new list. Removing `-crl_check` would let the devices through and stop looking at revocations in both zones.

**Revoke `sierra`?** It's not called for. A device's key was exposed, not `sierra`'s, and a device's key can't sign certificates that pass. Every device in the zone would fall. Besides, with `-crl_check` the program wouldn't even find out.

**How to check it:** revoke a test device, publish, wait a day without touching anything and see that the program rejects it. At the same moment, `pluvio-30` has to pass.

**What can't be known:** who sent the 300 mm, whether anyone else copied the key and whether there were other false measurements with believable values between Tuesday and Friday.

The most tempting error is 1: something revoked was accepted, so it looks as if the program doesn't look. The record that avoids it is E, and the one that explains what happened is B.
