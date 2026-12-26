---
original: c304cf6f88af
---
# A chain of your own, and how it's cut

The essential part of the practice is parts 1, 3, 4 and 6, and adds up to 145 minutes. Parts 2 and 5 are **optional** and add 50. You can do the rest of the class in full without them. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab's README and the linked pages. It's for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence demonstrates and something it doesn't.

**Choose a route** and note it down:

- **With OpenSSL:** on Linux or macOS, with OpenSSL 3.0 or later. Part 1 shows how to check. You do everything.
- **With saved output:** on Windows, or if your OpenSSL is a different one. You read the same files, write the same predictions and use the output at the end. Next to each result write “read”, not “ran”.

Don't open the saved output before writing your prediction. It's all files on your computer: nothing opens a connection, and the authorities are for testing. Don't add them to your system or your browser.

The lab's names and messages are in Spanish. These are the ones you'll see:

| In the lab | Means |
| --- | --- |
| `raiz`, `norte`, `reloj`, `lista` | root, north, clock, list |
| `norte firmó a reloj-07, con los límites de [reloj]` | norte signed reloj-07, with the limits of [reloj] |
| `norte anotó que revocó … Todavía no publicó la lista.` | norte noted that it revoked … It hasn't published the list yet. |
| `norte publicó norte.crl` | norte published norte.crl |
| `ACEPTA`, `RECHAZA` | accepts, rejects |
| `bien`, `REVISAR` | fine, look at this one again |
| `Tu programa dijo` | your program said |
| `Casos para revisar: 5 de 9` | cases to look at again: 5 of 9 |
| `Todo coincide` | everything matches |

## 1. Create the chain (40 min)

The **terminal** is a window where you type a command, press Enter and read the answer. On macOS and Linux it's called Terminal.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the lab folder. `cd` changes folder. Type `cd`, a space and the path to `tramos/criptografia/labs/12-certificados`, or drag the folder onto the window so it types it for you. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `limites.cnf` has to be there.
3. See which program answers to the name `openssl`:

   ```sh
   openssl version
   ```

   It has to say `OpenSSL 3` or a higher number. macOS comes with another program of the same name, and there it says `LibreSSL`: it doesn't work for this practice. If that's your case, look at “If something fails” in the README. If you can't sort it out in 15 minutes, switch to the saved output: you learn the same.
4. Open `limites.cnf` with a text editor. These are the limits each authority writes when it signs. The lines in square brackets are headings. Find what `[intermedia]` and `[reloj]` say in `basicConstraints` and in `keyUsage`: `keyCertSign` is signing certificates, `cRLSign` is signing revocation lists and `digitalSignature`, signing data.
5. Create the chain. `bash` runs the commands written in a file, a **script**:

   ```sh
   bash crear.sh
   ```

   It creates the folder `trabajo`, with a certificate (`.crt`) and a private key (`.key`) for `raiz`, `norte` and `reloj-07`.
6. **The prediction.** Before looking at the clock's certificate, write which name it will show in `subject` (who it's for), which in `issuer` (who signed it) and what it will say about whether it's an authority. Then run:

   ```sh
   openssl x509 -in trabajo/reloj-07.crt -noout -subject -issuer -serial -ext basicConstraints,keyUsage
   ```

   `x509` is the name of the certificate format. `CN` (common name) is the field that holds the name. `-noout` asks it not to repeat the whole file.
7. Verify the chain, as the desk would. It's a single command, and the backslash `\` says it continues on the line below:

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-07.crt
   ```

   `-trusted` says who the desk trusts beforehand. `-untrusted` gives it certificates that came from outside: it uses them to build the chain, without trusting them. The certificate being checked goes last.

With saved output: **output A**.

**To pick up again:** save your predictions and the output. Each time you open a new terminal, repeat the `cd`. Don't delete `trabajo`: you'll use it until part 4.

## 2. Optional: two readings in English (25 min)

**This part is optional.** If you skip it, you don't read in the standard who may sign or how revocation works. The readings already explain it, and part 3 gives the only sentence from the standard that it uses: go to that part.

Open [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), the document that defines this kind of certificate on the internet. It's long: read only these two sections, which you can find by number.

1. **§4.2.1.9, Basic Constraints**, the first three paragraphs. *Certification path* is the chain; *end entity*, the final certificate; *self-issued*, one where the signer and the holder are the same. Answer:
   - If a certificate says nothing about whether it's an authority, can its key be used to check others?
   - Does the last certificate in the chain count towards `pathLenConstraint`? Find the sentence that says so: it's the one part 3 uses.
2. **§3.3, Revocation**, the first four paragraphs, up to “frequency that CRLs are issued”. A page break splits the fourth. Answer:
   - Besides an exposed key, which other two reasons for revoking does it name?
   - Which piece of data from the certificate is looked up in the list?
   - Why can the list be handed out by servers nobody trusts?
   - A theft is reported now and the list is published once a week. How long can it take whoever verifies to find out?

**To pick up again:** save your answers.

## 3. Three doubtful chains (35 min)

1. `emitir.sh` signs a certificate. It takes three things: who signs, the new name and which limits to give it. Open it and look for whether it asks anywhere if the signer has permission.
2. Create the cases. A clock signs another, and `norte` makes a mistake: it gives a clock an intermediate's limits. Then that clock signs another:

   ```sh
   bash emitir.sh reloj-07 reloj-99 reloj
   bash emitir.sh norte reloj-08 intermedia
   bash emitir.sh reloj-08 reloj-98 reloj
   ```

3. **The prediction.** Copy the table and complete it before verifying anything. In all of them, the desk trusts only the root:

   | Case | Being verified | It brought the certificates of | Does it pass? Why? |
   | --- | --- | --- | --- |
   | 1 | `reloj-07` | nobody | |
   | 2 | `reloj-99` | `norte` and `reloj-07` | |
   | 3 | `reloj-08` | `norte` | |
   | 4 | `reloj-98` | `norte` and `reloj-08` | |

4. Verify them one at a time and compare:

   ```sh
   openssl verify -trusted trabajo/raiz.crt trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -untrusted trabajo/reloj-07.crt trabajo/reloj-99.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-08.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -untrusted trabajo/reloj-08.crt trabajo/reloj-98.crt
   ```

5. Read the errors. Each one has a number, a depth (`depth`: 0 is the certificate you're verifying, 1 whoever signed it, 2 whoever signed that one) and, on the line above, the name of the one with the problem. `openssl verify` tries to show every one it finds, not just the first.
   - In case 2 there are three errors. Which line of `limites.cnf` explains each one?
   - In case 4 only one is left. Which limit kept working even though `norte` made a mistake?
   - Why does case 3 give what it gives? Use this sentence about `pathLenConstraint` from §4.2.1.9 of [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html#section-4.2.1.9): “*The last certificate in the certification path is not an intermediate certificate, and is not included in this limit*”.
6. Can you tell case 1 apart from a clock signed by a stranger by the error? What would you do before saying a clock is fake?

With saved output: **output B**.

**To pick up again:** save the table with your predictions and what each case gave.

## 4. Tuesday's theft (40 min)

1. It's Monday. `norte` publishes its list, with nothing on it yet:

   ```sh
   bash publicar.sh norte norte-lunes.crl
   ```

2. On Tuesday `reloj-07` is stolen. `norte` notes it down as revoked. This step doesn't publish anything yet:

   ```sh
   bash revocar.sh norte reloj-07 keyCompromise
   ```

3. `norte` publishes another list. Look at both. `-text` asks for a readable version; the block of letters and numbers at the end is the signature:

   ```sh
   bash publicar.sh norte norte.crl
   openssl crl -in trabajo/norte-lunes.crl -noout -text
   openssl crl -in trabajo/norte.crl -noout -text
   ```

   Compare the serial number with the one you saw in part 1. Does the list name the clock?
4. **The prediction.** Five desks receive `reloj-07`'s certificate on Wednesday. Complete before running:

   | Desk | Does it ask to look at lists? | List it has | Does it pass? Why? |
   | --- | --- | --- | --- |
   | 1 | No | None | |
   | 2 | Yes | Monday's, current | |
   | 3 | Yes | The new one | |
   | 4 | Yes | None | |
   | 5 | No | The new one | |

5. Run all five and compare:

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte-lunes.crl trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte.crl trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check trabajo/reloj-07.crt
   ```

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -CRLfile trabajo/norte.crl trabajo/reloj-07.crt
   ```

   At which ones is a stolen clock accepted? What is each of those desks missing?
6. **Eight days later.** `norte` hasn't published anything else. `reloj-08` isn't revoked. `-attime` tells OpenSSL to pretend it's another moment, counted in seconds; the sum between `$((` and `))` adds eight days to the current time. Predict and run:

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte.crl \
       -attime $(( $(date +%s) + 8 * 86400 )) trabajo/reloj-08.crt
   ```

7. **The word OK.** This command has the options **after** the certificate. Run it, and right away `echo $?`, which shows the **exit code** of the last command: 0 if it went well, another number if not.

   ```sh
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       trabajo/reloj-07.crt -crl_check -CRLfile trabajo/norte.crl
   echo $?
   ```

   What would happen with a program that looks for the word `OK` in the output? And with one that looks at the code?
8. The loft recovers the device. `norte` signs it a certificate for a new key pair. Predict whether it passes with the list that rejects the other one, and run:

   ```sh
   bash emitir.sh norte reloj-07b reloj
   openssl verify -trusted trabajo/raiz.crt -untrusted trabajo/norte.crt \
       -crl_check -CRLfile trabajo/norte.crl trabajo/reloj-07b.crt
   ```

With saved output: **output C**.

**To pick up again:** save the table and your answers. Once you finish this part you can delete the `trabajo` folder.

## 5. Optional: the desk's program (25 min)

**This part is optional.** If you skip it, you don't write the program that decides on its own. You already tested by hand in part 4 what it has to look at, and what's missing, a revoked intermediate, is in the third reading: go to part 6.

`aceptar.sh` decides whether the desk accepts a certificate. It's been started: it builds the chain up to the root and doesn't look at any list. `if` runs the command and looks at its exit code: if it's 0, it goes through `then`; if not, through `else`.

1. Open it and read what's in the folder it receives. `$carpeta` (folder) and `$certificado` (certificate) are the two things passed to it. The comments say that `raiz.crt` is the only authority the desk trusts, `cadena.pem` is what the clock brought to reach the root, and `norte.crl` and `raiz.crl` are the desk's copies of each authority's list.
2. Run the checker, which presents nine new cases to your program. It marks with `REVISAR` the ones it answers wrongly:

   ```sh
   bash check.sh
   ```

   Explain why it fails on each. In order, the cases are: a clock in good standing; one `norte` revoked; the same one before it was revoked; a clock signed by another clock; a clock from another organization that brings its own root; `norte`'s list is missing; `norte`'s list has expired; a clock in good standing when the root has revoked `norte`; the root's list is missing.
3. Add what's missing for it to look at **`norte`'s list**. It goes before `"$certificado"`, and each line you add ends with a space and a backslash `\`. The list's path is `"$carpeta/norte.crl"`, with quotes. Predict how many marks will be left and run `bash check.sh`.
4. Some cases remain where the problem isn't in the clock. Using reading 3, change the option that looks at lists and add the missing list. Run it again.
5. When it says `Todo coincide`, write **a case your program accepts that would still be a problem**. What would it take to stop it?

With saved output: read `aceptar.sh` and **output D**. Write your version on paper, trace the marked cases with your finger and say what it answers for each. Point 5 is answered the same way.

**To pick up again:** save your `aceptar.sh` and your answer. If you didn't delete it earlier, delete the `trabajo` folder: it has the test keys.

## 6. The rain gauges (30 min)

On paper and with **no help**. Fictional case.

A network of schools measures rainfall with gauges that sign each measurement. A program receives the measurements and builds a map. The network's root signed two intermediates, `sierra` and `costa`, and each signs the devices in its zone. All dates are in November 2026.

| | Record |
| --- | --- |
| A | The map program trusts only the root and verifies with `-crl_check`. It looks for a new list when the one it has expires |
| B | On Monday 9 at 8:00, the program downloaded `sierra`'s list. It says the next one is on Monday 16 |
| C | On Wednesday 11, `sierra`'s technician found that `pluvio-31`'s private key had been in a public folder since Tuesday. They revoked it, and at 10:00 published a new list that names it |
| D | On Thursday 12, the program accepted a 300 mm measurement with `pluvio-31`'s certificate. The signature passes. The neighbors measured 4 mm |
| E | On Friday 13, in a test, the program used the list from the 11th: it rejected `pluvio-31` and accepted `pluvio-30` |
| F | Since Monday 2, the program has rejected every `costa` device, with a single error: `CRL has expired`. `costa` hasn't published a list since October |

This is the report going around:

1. “The program doesn't look at the lists.”
2. “`sierra`'s technician published the revocation late: the measurement had already been accepted.”
3. “On Thursday, the program was still using a list from before the revocation.”
4. “The 300 mm measurement was sent by someone who found the key in the folder.”
5. “The program rejects `costa`'s devices because they're revoked.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if any of them contradicts it, **unsupported** if none shows it or contradicts it;
- the cause of the 300 mm being accepted, in one sentence;
- one change in the program and another in what `sierra` does, so the notice arrives sooner;
- what `pluvio-31` needs to measure again, and what has to be done with `costa`;
- someone proposes that the root revoke `sierra`: decide whether it's called for and why;
- what you'd check to know the fix works, with one case that has to pass and one that doesn't;
- what you can't know from these records.

**To pick up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on December 23, 2026 on Ubuntu 24.04, with OpenSSL 3.0.13. Depending on the version, the name may appear as `CN=norte`, without spaces.

**Output A.** The clock's certificate and its verification, from part 1:

```text
subject=CN = reloj-07
issuer=CN = norte
serial=0886493B2C4B56AE0622B5C985CA7F468AE267C6
X509v3 Basic Constraints: critical
    CA:FALSE
X509v3 Key Usage: critical
    Digital Signature

trabajo/reloj-07.crt: OK
```

**Output B.** Cases 1 to 4 from part 3, in order and separated by a blank line:

```text
CN = reloj-07
error 20 at 0 depth lookup: unable to get local issuer certificate
error trabajo/reloj-07.crt: verification failed

CN = reloj-07
error 79 at 1 depth lookup: invalid CA certificate
CN = norte
error 25 at 2 depth lookup: path length constraint exceeded
CN = reloj-07
error 32 at 1 depth lookup: key usage does not include certificate signing
error trabajo/reloj-99.crt: verification failed

trabajo/reloj-08.crt: OK

CN = norte
error 25 at 2 depth lookup: path length constraint exceeded
error trabajo/reloj-98.crt: verification failed
```

**Output C.** The new list, without the signature at the end. Monday's is the same, and where this one names the serial number, it says `No Revoked Certificates.`:

```text
Certificate Revocation List (CRL):
        Version 2 (0x1)
        Signature Algorithm: ecdsa-with-SHA384
        Issuer: CN = norte
        Last Update: Dec 23 18:21:41 2026 GMT
        Next Update: Dec 30 18:21:41 2026 GMT
        CRL extensions:
            X509v3 Authority Key Identifier:
                EF:28:92:CD:09:CC:EA:FF:9F:0D:C2:B6:50:16:0B:1B:71:B7:44:BB
Revoked Certificates:
    Serial Number: 0886493B2C4B56AE0622B5C985CA7F468AE267C6
        Revocation Date: Dec 23 18:21:41 2026 GMT
        CRL entry extensions:
            X509v3 CRL Reason Code:
                Key Compromise
```

Desks 1 to 5, in order and separated by a blank line:

```text
trabajo/reloj-07.crt: OK

trabajo/reloj-07.crt: OK

CN = reloj-07
error 23 at 0 depth lookup: certificate revoked
error trabajo/reloj-07.crt: verification failed

CN = reloj-07
error 3 at 0 depth lookup: unable to get certificate CRL
error trabajo/reloj-07.crt: verification failed

trabajo/reloj-07.crt: OK
```

Eight days later:

```text
CN = reloj-08
error 12 at 0 depth lookup: CRL has expired
error trabajo/reloj-08.crt: verification failed
```

The options after the certificate, without OpenSSL's internal lines. The 2 at the end is what `echo $?` shows:

```text
Could not open file or uri for loading certificate file from -crl_check
Unable to load certificate file
Could not open file or uri for loading certificate file from -CRLfile
Unable to load certificate file
Could not read certificate file from trabajo/norte.crl
Unable to load certificate file
trabajo/reloj-07.crt: OK
2
```

The new certificate:

```text
trabajo/reloj-07b.crt: OK
```

**Output D.** `check.sh`, with `aceptar.sh` as delivered:

```text
bien     un reloj en regla
REVISAR  un reloj que norte revocó. Tu programa dijo: ACEPTA
bien     el mismo reloj, antes de que lo revocaran
bien     un reloj firmado por otro reloj
bien     un reloj de otra organización que trae su propia raíz
REVISAR  falta la lista de norte. Tu programa dijo: ACEPTA
REVISAR  la lista de norte está vencida. Tu programa dijo: ACEPTA
REVISAR  un reloj en regla, cuando la raíz revocó a norte. Tu programa dijo: ACEPTA
REVISAR  falta la lista de la raíz. Tu programa dijo: ACEPTA
Casos para revisar: 5 de 9
```

> **Source:** both optional readings in part 2 are from [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html), by D. Cooper and colleagues. The `verify` options, from [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/) and [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). They're only linked. The lab and the cases are our own.
