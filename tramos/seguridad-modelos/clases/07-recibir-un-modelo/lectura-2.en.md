---
original: a09512899e9d
---
# Is it the file that was published?

## One hash per file

The clock club (fictional case) gets the model in safetensors. Now the question is a different one: is it the one its author published, or did it change along the way?

A **hash** is a summary of a file, with a fixed length. With **SHA-256** it is 64 digits, from 0 to 9 and from `a` to `f`. The same content always gives the same hash, and changing a single number gives another.

A model is rarely a single file. That is why you make a **manifest**: a list with the hash of each file in the folder. The one the author published, with shortened and invented hashes, is this:

```text
4b1e…  modelo.safetensors
c07a…  sonidos.txt
```

`sonidos.txt` (sounds) says what each answer means. If someone swaps its lines, the model answers the other way round without a single weight changing. That is why it is on the list.

## What is compared

Whoever receives the folder computes the hashes again and compares two lists: what is **listed** in the manifest and what is **found** in the folder. There are three possible differences:

| Difference | How it shows |
| --- | --- |
| **Changed** | The name is in both and the hash is different |
| **Missing** | It is in the manifest and not in the folder |
| **Extra** | It is in the folder and not in the manifest |

The last one often gets away. A program that goes through only the manifest checks that everything listed is there, and never finds out about an extra file. You have to go through the folder as well.

## The manifest comes in the same folder

Suppose everything matches. What has been proven? That the folder matches **the manifest that came inside it**.

A download that is cut off damages a file and does not bother to redo the list: that case is detected. But whoever can change the weights in that folder can also compute the new hash and write it down. Then everything matches again.

The way out is to get **a hash through another route**: one that whoever changed the folder cannot change. The manifest's own is enough, because the others are inside it. The author shows it on her page:

```text
hash of MANIFIESTO.txt, version 3.2: 91d0…
```

Now there are two comparisons, and both are needed:

1. the hash of the manifest that arrived, against the one on the page;
2. the files in the folder, against that manifest.

And if someone was able to change the page too, this control does not see it. It says “it is what the page shows”, no more and no less.

## One to complete

The club receives this folder, with the manifest above:

```text
4b1e…  modelo.safetensors
c07a…  sonidos.txt
e552…  leer.py
```

The hash of `MANIFIESTO.txt` is 91d0…, as on the page. Complete on paper:

> Against the manifest, the folder has an extra …?. A program that goes through only the manifest would say …?. The hash on the page says that …? is the published one, and says nothing about …?.

Keep your answer: you will compare it in the check.

> **Sources:** gathering a model's files in a list with the hash of each one is in “OMS Signature Format” in the [OpenSSF Model Signing specification](https://github.com/ossf/model-signing-spec), by the OpenSSF. Link only; told in our own words. The class manifest is simpler and does not follow that format. The case and the hashes are invented.
