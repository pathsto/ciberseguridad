---
original: 6842b8a71a9c
---
# A stack of tar files (8 min)

An **image** is the package a container comes from: the files the program will see and the data to start it. It looks like a disk. Inside, it is ordinary files, and they can be opened without starting anything.

## The pieces

The open format for images is called OCI, after the Open Container Initiative. Kept in a folder, an image has this:

| Piece | What it is |
| --- | --- |
| `index.json` | The index. It carries a tag, such as `web:5`, and says which one is the manifest |
| **Manifest** | A JSON file that names the config and the layers, in order |
| **Config** | Another JSON file: which program starts, with which variables, and the history of how it was built |
| **Layers** | Tar files. A tar puts many files together in one, without changing them |

There is also a small file, `oci-layout`, with the version of the format.

Each layer keeps **only the difference** from the ones below: what was added, what changed and what was deleted. To know what the program sees, they are applied in order, starting from the first.

## How you delete in a stack

A layer can't change another one: the one below is already closed. To delete, it leaves a marker, called a **whiteout**. It is an empty file with a special name:

| Marker | What it covers in the layers below |
| --- | --- |
| `.wh.` and a name, such as `.wh.a.txt` | That file in that folder. If the name is a folder's, everything inside it |
| `.wh..wh..opq`, the opaque marker | Everything there was in the folder where it is |

Three more rules:

- A marker acts on the layers **below**. It doesn't touch what its own layer brings, even if that comes earlier in the tar.
- The marker isn't visible at the end either.
- If a layer brings a file that already existed, the new one **replaces** the previous one in what is visible.

In all three cases, the file below is still whole in its tar.

## A worked case

**Fictional case.** A watchmaker's shop has an image with three layers:

| Layer 1 | Layer 2 | Layer 3 |
| --- | --- | --- |
| `app/precios.txt` | `app/precios.txt` | `app/.wh.fotos` |
| `app/fotos/a.png` | `app/proveedor.clave` | `app/.wh.proveedor.clave` |
| `app/fotos-viejas/b.png` | | `app/fotos/c.png` |

(`precios` is prices, `fotos` is photos, `fotos-viejas` is old photos and `proveedor.clave` is a supplier's key.)

1. **`precios.txt`:** the one from layer 2 is visible. The one from layer 1 was left underneath.
2. **`fotos/`:** the marker covers `a.png`. `c.png` comes in the same layer as the marker, so it is visible.
3. **`fotos-viejas/b.png`:** it is visible. The marker says `fotos`, not “whatever starts with fotos”.
4. **`proveedor.clave`:** it isn't visible. Whoever starts the container doesn't find it.

At the end three files are visible. Now the other question: **who can read `proveedor.clave`?** Anyone who has the image. They open the tar of layer 2 and there it is, whole. “It isn't visible” and “it isn't there” are two different things.

Before the check, cover the tables and say what each marker does, and what it doesn't touch.

> **Sources:** the pieces, the markers and their rules, adapted from [Image Layer Filesystem Changeset](https://github.com/opencontainers/image-spec/blob/v1.1.1/layer.md), [Image Manifest](https://github.com/opencontainers/image-spec/blob/v1.1.1/manifest.md), [Image Configuration](https://github.com/opencontainers/image-spec/blob/v1.1.1/config.md) and [Image Layout](https://github.com/opencontainers/image-spec/blob/v1.1.1/image-layout.md), by the Open Container Initiative, version 1.1.1, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: translation, summary and our own examples. That anyone with access to the image can read what was put into it is in §3.1.4 of NIST's [SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), in the public domain in the United States. The watchmaker's shop is invented.
