---
original: f7f403dfae61
---
# Solution: the closing report

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. Deleting the file did not delete the earlier versions.** The key could be read in `repo` and in `copia`, and the service accepted it. It was also the one that allowed most: downloading the full copy of the database. **Evidence:** in part 1, `git log -S"tlr_"` showed the commit that added `respaldo.env`, and in part 4 the service said «Aceptada» (accepted) before it was revoked. **Smallest test:** `git show` with the number of the commit that deleted the file. The whole key is there. **What it took to notice:** separating “it is not in today’s files” from “it cannot be read”.

**6. Not finding any says that no line has the shape the rule looks for.** **Evidence:** in part 3, the same detector missed secrets in the sample: a key split in two and one written in base64. **Smallest test:** write in a test file that Git tracks `clave = "tlr_" + "…"`, with the 32 characters in the second text. The detector does not flag it. If your rule finds that one, try line 10 or the sentence about the router. **What it took:** asking what shapes it knows. Perhaps there really are none left; this result does not prove it.

**8. The log is not a response.** The round of requests reads what the application answers to someone. What it writes to a file goes another way. **Evidence:** the request for a part answered with a page without the key, and at the same time wrote it in the log. **Smallest test:** put `clave=%s` back in the log line and run all the tests. The one that goes through the responses passes, and `test_el_registro_no_trae_la_clave` fails. **What it took:** looking at what each test reads. The log is looked after, but by the other test.

## The correct ones that look like them

- **1** is correct: it is the cost of revoking before replacing.
- **3** is correct. Part 6 shows it with the same command in both folders. There are three and not four because `repuestos` never got into Git.
- **4** is correct, and looks like 2 in reverse: not being in Git does not mean that nobody could have seen it either.
- **5** is about something in plain sight that opens nothing. `servicio.py probar` says it did not issue it.
- **7** is correct: `.gitignore` deals with what Git does not track yet. `git log --all -- claves.env` shows no commit.
- **9** is correct. It is supported by the test that goes through the responses, which includes `turnos.js`, and by `pedir_rol` in the new route.
