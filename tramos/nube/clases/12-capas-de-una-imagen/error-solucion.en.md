---
original: a9a55408c188
---
# Solution: the tannery's report

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The image does carry the shipping key.** It is in the config, in `CLAVE_ENVIOS`. The search in the layers is well done, and the other half is missing. **Properly written:** “The shipping key isn't in the layers' files; it is in the config, and anyone who has the image can read it”. **What it took:** remembering that an image isn't only its layers. **Minimal test:** `python3 imagen.py buscar curtiembre inventada-envios-P5Z2JB`:

```text
in the config: config.Env[1]
in the config: history[4].created_by
```

**6. Another layer takes nothing out.** The bank key is in layer 2. A layer that deletes `banco.conf` adds a marker on top, and layer 2 stays the same. It would also leave the program without its configuration. **Properly written:** “The image has to be built again without ever copying the `banco.conf` that has the key”. **What it took:** separating what is visible from what is there. **Minimal test:** layer 3 already replaced that file, and with `python3 imagen.py buscar curtiembre inventada-banco-H3N6WD` the key still turns up:

```text
in layer 2: srv/pedidos/banco.conf
```

**8. A tag can be moved, whether or not it has a number.** Whoever publishes can make `pedidos:3` lead to another image; in fact, if the tannery corrects this one and keeps the name, that is what will happen. **Properly written:** “To always get this same image, it has to be requested by its digest”. **What it took:** telling a name someone chooses from one that comes out of the content. **Minimal test:** the table in reading 2, and what you saw in part 5: `calafate` and `corregida` have the same tag and a different manifest.

## The ones that hold

- **1:** layer 3's marker covers `cuero-a.txt` and `cuero-b.txt`. `cuero-c.txt` arrives later, in layer 4.
- **2:** the marker names `muestras`, and `muestras-viejas.txt` is another name.
- **4:** the one from layer 3 is visible. It is true, and it doesn't contradict what fails in 6.
- **5:** layer 4 covers it and layer 1 keeps it. It wasn't a key, but it names a person: deleting doesn't take personal data out either.
- **7:** it says exactly what the calculation shows. It doesn't say that the manifest is the one that was published, or that the content is right.
- **9:** the two workshops already have the bank key and the shipping one. A new image doesn't take them away.

3 and 6 fail for the same reason: they look at one part of the image and talk about the whole image.
