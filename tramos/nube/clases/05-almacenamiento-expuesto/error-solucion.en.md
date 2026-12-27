---
original: 5631564709fa
---
# Solution: the radio station's report

The wrong ones are **3**, **4** and **8**.

## The three wrong ones

**3. `entrevista.mp3` reaches anyone who has an account with the provider.** `AuthenticatedUsers` isn't the station's people: it is every person with an AWS account, and that account's block is off. **Written correctly:** “Anyone with an account with the provider reaches `entrevista.mp3`, whether or not they are from the station”. **What was needed:** asking *to whom* people have to identify themselves.

```sh
python3 evaluar.py mirar radio radio-ejemplo-notas
```

```text
anyone with an account: list
```

**4. Only one of the two is opened.** `telefonos.csv` is opened by its list, and today the block covers it. Nothing opens `2027-02.pdf`: with the block or without it, it is closed. **Written correctly:** “If they turn the block off, `telefonos.csv` is left open; `2027-02.pdf` stays closed”. **What was needed:** separating “it is covered” from “there is nothing to cover”.

```sh
python3 evaluar.py mirar radio radio-ejemplo-facturas --sin-bloqueo
```

```text
nobody outside: no rule opens it
```

**8. The link works.** A signed URL is a request with the permission of whoever signed it, and `role/edicion` can read that file. The block stops what is open to the public, and this file isn't. **Written correctly:** “A signed URL that is in force works for whoever has it, with the block on or off”. **What was needed:** remembering what the service looks at when a link is opened. Your program doesn't prove it, because it doesn't look at the block. Google's page supports it: signed URLs “are not affected by public access prevention”.

## The ones that hold

- **1:** `LoEmitido` matches, the tag is equal and the site's block is off.
- **2:** `Escuchar` matches. So does `SoloLibre`, because with no tag “different from `libre`” is met, and a `Deny` wins.
- **5:** with no tag, “equal to `emitido`” isn't met. The list doesn't open it either.
- **6** looks like 4. The list opens it and the archivo account's block covers it. It is true and it is bad news: it depends on a single defence.
- **7:** with `tipo` set to `libre`, `SoloLibre` stops matching and `Escuchar` remains. The same file changes state without anyone touching the policy.
- **9** looks like 8: both talk about a defence that seems to reach everything. The service has the key and decrypts for whoever the rules let through.

```sh
python3 evaluar.py mirar radio radio-ejemplo-oyentes
python3 evaluar.py mirar radio radio-ejemplo-oyentes --sin-bloqueo
```

```text
nobody outside: block
```

```text
anyone: list
```
