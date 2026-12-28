---
original: 3d15d1b434aa
---
# The tannery's report

Fictional case. A tannery takes orders with a program that runs in a container. It asked an assistant for a report on its image, `pedidos:3`, which it has already handed to two workshops. The report was written for this class: it is tidy and sounds confident. **Three of the nine statements are wrong.**

The image has four layers. The keys are invented; in the case, they are the ones the tannery uses.

| Layer | Files |
| --- | --- |
| 1 | `etc/version-base`, `srv/pedidos/leeme.txt`, `srv/pedidos/muestras/cuero-a.txt`, `srv/pedidos/muestras-viejas.txt` |
| 2 | `srv/pedidos/app.py`, `srv/pedidos/banco.conf` (with the bank key written in it), `srv/pedidos/muestras/cuero-b.txt` |
| 3 | `srv/pedidos/.wh.muestras`, `srv/pedidos/app.py`, `srv/pedidos/banco.conf` (without the key: it says which file to look for it in) |
| 4 | `srv/pedidos/.wh.leeme.txt`, `srv/pedidos/muestras/cuero-c.txt` |

(`muestras` is samples, `muestras-viejas` is old samples, `cuero` is leather, `banco` is bank and `leeme` is readme.)

In the config there are two variables: `PUERTO=9000` and `CLAVE_ENVIOS`, with the key of the shipping service. The calculated digests all match the written ones.

> **Report**
>
> 1. From the folder `muestras/`, only `cuero-c.txt` is visible at the end.
> 2. The file `muestras-viejas.txt` is visible at the end, even though layer 3 deletes `muestras`.
> 3. I searched for the shipping key in the files of the four layers and it doesn't turn up: the image doesn't carry it.
> 4. A container launched from this image shows a `banco.conf` that doesn't have the bank key.
> 5. `leeme.txt` isn't visible at the end, and whoever has the image can read what it said.
> 6. To take the bank key out of the image, it is enough to add a layer that deletes `banco.conf`.
> 7. The layers we reviewed are the ones the manifest names, because the digests match.
> 8. If the workshops ask for `pedidos:3`, they will always get this same image, because the tag has a version number.
> 9. As the image has already been handed over, rebuilding it without keys isn't enough: the ones it carries have to be revoked.

For each statement you mark, write **the piece of data that refutes it**, **why**, and **how you would write it properly**. For the others, what supports them.

Decide on paper first. Then look for **the minimal test** of each error. The image is in the lab, in `trabajo/curtiembre` (tannery), and your program can open it. These commands show its pieces:

```sh
python3 imagen.py ver curtiembre
python3 imagen.py config curtiembre
python3 imagen.py digests curtiembre
```

One of the three is about something that may happen later on: that one is tested with a rule from the class, not with the image.
