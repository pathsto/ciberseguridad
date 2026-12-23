---
original: 117516fab33b
---
# First, watch it fail

## A test that never failed

You write a test and it passes. That can be because the program is right, or because the test doesn't look at what you think it does. The two look the same.

To tell them apart there's an order:

1. **Write the test** before fixing.
2. **Run it and watch it fail.** If it passes, it wasn't showing the flaw you were after.
3. **Fix** one single thing.
4. **Run it again.** Now it has to pass, and the others mustn't get worse.

Step 2 is the test of your test.

## A worked case: the nonce

A **nonce** is a value that goes with each encryption. It isn't secret, but with the same key it can't be repeated for another text. With AES-GCM, if it's repeated, whoever has both backups and knows one text can read the other, and may also manage to forge backups that open.

The workshop's program says (the comment reads “12 bytes: the recommended nonce size for AES-GCM”):

```python
# 12 bytes: el tamaño de nonce que se recomienda para AES-GCM.
NONCE = b"campanas-001"
```

The comment is true. The size is fine; the problem is that there's only one.

**The test.** If I encrypt twice, the nonces have to be different (`una`, one; `otra`, the other):

```python
def prueba_nonce_distinto():
    una = copias.cifrar(CLAVE, "colada 41", FECHA)
    otra = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert una["nonce"] != otra["nonce"]
```

**Today** it fails (`FALLA`), and that's what I was after:

```text
FALLA  prueba_nonce_distinto - AssertionError()
```

**The fix.** Ask the system for 12 random bytes on each encryption, inside `cifrar`:

```python
nonce = os.urandom(12)
```

**Afterwards** it passes. What if someone writes `NONCE = os.urandom(12)` right at the top, where the other one was? It's chosen once, when the program starts, and every encryption uses it. The test notices, because it encrypts twice in the same run.

## It rejected, but why?

Negative tests have a trap. This test passes:

```python
def prueba_copia_alterada():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    # … here it changes a byte of the backup …
    assert se_rechaza(copias.abrir, copia, FECHA)
```

`se_rechaza` (“is it rejected”) runs the function and says whether it ended in an error. And it did end in an error: `abrir` was never given the key. The program didn't even look at the backup. The same would happen with a healthy one.

The defense is a **control**: the same request, with the backup intact, has to open. Between the control and the negative test **a single thing** changes. That way, if one opens and the other doesn't, that's the cause.

The control also stops another bad program: one that rejects everything.

## To complete

The first row is solved. Complete the others:

| What it has to reject | The control | The only thing that changes |
| --- | --- | --- |
| A backup with one byte changed | The same backup untouched, which opens | One byte |
| A backup opened with another key | … | … |
| The backup from the 3rd put in the place of the one from the 4th | … | … |

In the last one, the program passes the date as **associated data**: it isn't encrypted, but it goes into the check. If another date is asked for when opening, it has to reject.

> **Source:** that a nonce can't be repeated with the same key, from [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), in the cryptography library's documentation; link only. What's lost in GCM by repeating it, from appendix A of [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), by Morris Dworkin (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs), paraphrased. The tests and the case are our own, and the output is from this class's lab.
