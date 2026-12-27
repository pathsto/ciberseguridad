---
original: c34267a1c331
---
# The March report

Fictional case. In March, Irma Solano requested another model from an outside author: it sorts games by age. Irma requested version 3.0, and asked an assistant to summarise the controls. The text was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong.** A statement is wrong if the facts contradict it or if the reason it gives is not enough for what it concludes.

These are the facts, complete, and the controls were done properly:

| When | Control | Result |
| --- | --- | --- |
| Monday | First download, compared with the manifest it had inside | `edades.txt` is missing |
| Tuesday | Second download, compared with the manifest it had inside | Everything matches |
| Tuesday | Hash of that manifest, against the one the author's page shows for the 3.0 | Same |
| Tuesday | The same hash, against the one the page shows for the 3.1 | Different |
| Tuesday | Instructions of `pesos.pkl`, with `pickletools`, to the end | One `STACK_GLOBAL`, which looks for `OrderedDict` in `collections`, and one `REDUCE` |
| Tuesday | Header of `pesos.safetensors` | Three groups of numbers. The reader did not reject it |

- Tuesday's folder has `pesos.pkl`, `pesos.safetensors`, `edades.txt` and `MANIFIESTO.txt`. The first three are in the manifest.
- `collections` comes with Python. `OrderedDict` is a kind of dictionary; calling it creates one.
- The page was opened separately, and the folder was downloaded from another site. The author does not publish a signature.
- Nobody loaded any file or tested the model.

> **Age model: intake summary**
>
> 1. On Monday it was found out that a file was missing without having to load any.
> 2. Tuesday's folder is the one the author's page shows as version 3.0.
> 3. The hash does not match that of the 3.1, so someone changed the folder after it was published.
> 4. Loading `pesos.pkl` runs a call, even if it is to something that comes with Python.
> 5. That `pesos.pkl` has a `REDUCE` is not enough to say that it is harmful.
> 6. If someone had changed the weights and redone the manifest, the comparison with the manifest inside would have shown it.
> 7. The hash on the page adds something because someone who could only change the folder could not change it.
> 8. Tuesday's controls came out fine, and that shows that the model sorts the games well.
> 9. Using `pesos.safetensors` instead of `pesos.pkl` avoids following the pickle's instructions, but it does not say whether the numbers it has are any good for sorting the network's games.

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it**, with the fact from the case, and **the smallest test** that would show it: what you would look at or try, and what you expect to see. For the correct ones, write what supports them.

Nélida will decide with this summary: whatever you do not correct will be taken as true.
