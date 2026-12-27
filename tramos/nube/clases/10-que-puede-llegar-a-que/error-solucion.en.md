---
original: bb2977cd40f5
---
# Solution: the club's report

The wrong ones are **4**, **5** and **6**.

## The three wrong ones

**4. The address is the first thing missing, not the only one.** With a public address, `socios` would still have no route to the internet: it is in `fondo`. And if it had one, k-2 lets the identity `turnos` in, not anyone. **Written properly:** “For someone on the internet to reach `socios`, a public address, a route and a permission are missing”. **What it took:** not stopping at the first answer. **Minimal test:**

```sh
python3 redes.py probar club 203.0.113.50 socios 5432 --publica socios=198.51.100.72
```

```text
203.0.113.50 → socios:5432      no route                  -
```

**5. A reply isn't a new outbound connection.** k-6 stops `camaras` from starting connections. If the clubhouse starts one and k-5 allows it, the reply comes back on the same connection. **Written properly:** “With k-5 at 700, the clubhouse sees the cameras, and nobody else does”. **What it took:** asking who started. **Minimal test:**

```sh
python3 redes.py probar club 203.0.113.90 camaras 8000 --prioridad k-5=700
```

```text
203.0.113.90 → camaras:8000     gets there                k-5
```

**6. The copy isn't in the club's network.** It is in a service of the provider, and it is asked for through its API. The file doesn't include that bucket's policy. **Written properly:** “This file doesn't tell us who can read the copy: the bucket's policy is missing”. It may be properly closed; nobody looked. **What it took:** noticing that the sentence moved to another place and kept the same evidence. **It can't be tested with the program** because it only knows about machines, routes and rules.

## The ones that hold

- **1:** k-4 and k-5 are about that connection. 800 is smaller than 1000, so k-4 decides.
- **2:** `turnos` has a public address, a route to reply and k-1.
- **3:** k-3, with 600, decides before k-1.
- **7:** `socios` has no public address. It says “today”, and doesn't say it is the only thing.
- **8:** k-2 names the identity and not the address. Going out is allowed by default, and both subnets have a route between them.

4 and 7 come from the same fact. 7 says what the fact shows. 4 adds an “only”.
