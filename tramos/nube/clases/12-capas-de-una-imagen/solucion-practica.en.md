---
original: 73166b46e177
---
# Solution: opening, finding and rebuilding

Your words and your program can be different. What you compare is which layer each file comes from, where the key is and what can be claimed with each digest. The output is from this lab, with the program below.

## 1. The two pages

1. **Layers.** If the path already existed and the two aren't both folders, the previous one is removed and it is created again with what the layer brings. A marker acts only on the layers below: “Whiteout files MUST only apply to resources in lower/parent layers”. The opaque marker is applied first, wherever it is in the tar.
2. **Digests.** The digest has to arrive through a secure channel: “If the _digest_ can be communicated in a secure manner”. Before calculating it, it is worth checking the size.

## 2. Opening the image

The second layer brings two folders and three files: `catalogo.clave`, `config.ini` and `servidor.py`. All four:

```text
layer 1
    etc/version-base
    srv/app/config.ini
    srv/app/ejemplos/dos.txt
    srv/app/ejemplos/uno.txt
    srv/app/ejemplos-es.txt
    srv/app/leeme.txt
    usr/bin/bajar-catalogo
layer 2
    srv/app/catalogo.clave
    srv/app/config.ini
    srv/app/servidor.py
layer 3
    srv/app/.wh.catalogo.clave
    srv/app/.wh.ejemplos
    srv/app/.wh.leeme.txt
    srv/app/indice.json
layer 4
    srv/app/leeme.txt
```

At the end seven files are visible:

```text
layer 1   etc/version-base
layer 2   srv/app/config.ini
layer 1   srv/app/ejemplos-es.txt
layer 3   srv/app/indice.json
layer 4   srv/app/leeme.txt
layer 2   srv/app/servidor.py
layer 1   usr/bin/bajar-catalogo
```

**Where most mistakes happen:**

- **`ejemplos-es.txt` is visible.** The marker `.wh.ejemplos` names the folder `ejemplos` (examples), and not whatever starts the same.
- **`leeme.txt` is visible, and comes from layer 4.** Layer 3 deleted the base's and layer 4 brought another one.
- **`config.ini` comes from layer 2.** The one from layer 1 was left underneath.

**What Nahuel said.** Nahuel is right that a container launched from this image doesn't show the key. Nahuel is wrong that the image doesn't carry it: the key is whole in layer 2, and anyone who has the image can read it.

## 3. The program

Gap 1:

```python
    return "sha256:" + hashlib.sha256(datos).hexdigest()
```

Gap 2:

```python
    borrado = carpeta + nombre[len(MARCA):]
    for ruta in list(vista):
        if nombre == OPACA:
            sale = ruta.startswith(carpeta)
        else:
            sale = ruta == borrado or ruta.startswith(borrado + "/")
        if sale:
            del vista[ruta]
```

Gap 3:

```python
        for ruta in capa:
            if es_marca(ruta):
                tapar(vista, ruta)
        for ruta in capa:
            if not es_marca(ruta):
                vista[ruta] = numero
```

Gap 4:

```python
        for ruta, contenido in capa.items():
            if texto in contenido:
                hallados.append((numero, ruta))
```

```text
Your program (gaps 1 to 4)
fine   the 25 cases give what they should
```

**The most common mistakes.** In 2, comparing only the beginning of the name, or deleting the file and forgetting what is inside a folder. In 3, doing everything in a single pass: if the marker comes later in the tar, it deletes what its own layer brought. In 4, searching in what is visible at the end: the key doesn't turn up there.

```text
in layer 2: srv/app/catalogo.clave
```

**Without the slash**, `srv/app/ejemplos-es.txt` disappears.

## 4. One letter

In `calafate`, the six pieces give the same. In `alterada`, one doesn't:

```text
layer 3         says sha256:b5cc4fec4e9d…  gives sha256:aa58b9ad7d99…  DIFFERENT
```

In `rehecha` they all give the same. The digests were written again, and each piece matches the one that names it.

```text
index.json: catalogo-web:2027-05
  manifest        sha256:b21a830bd7f06468a9ea250c7edc6bf7737cb8d9f4a1159c77647bb141de6580  1027 bytes
    config          sha256:768dd3b1b2ce2da300a429ca385c18d730c7fe17ecddebf1240ab7afb2131c0f  1024 bytes
    layer 1         sha256:496acb4688782cf4c4f1773b8240e4cffd05fe1ed5b7f7cd318aa9379786ad0d  11264 bytes
    layer 2         sha256:b2ecb69a85d3f825f3f3c432b9a5e0011418f621e765aac318fdc70a06c07e0d  5120 bytes
    layer 3         sha256:b5cc4fec4e9def02c7db40433113656a887377eddfd03d5e72da621e739a2000  4608 bytes
    layer 4         sha256:78fc3417caa2b8be90faf529561691198fdbc98971f39da2826b05f577f15efb  3072 bytes
```

- **What changed between `calafate` and `rehecha`:** layer 3, the config and the manifest. Layers 1, 2 and 4 are the same. The config changed because in `rootfs` it keeps the list of the layers' hashes. The manifest changed because it names both.
- **How the other library finds out.** The tag says the same, and the digests inside match. The only thing that gives it away is the manifest's digest, compared with the one Calafate published. It has to be received from somewhere else: written down beforehand or requested from the Red, and not read from the same folder being checked.
- **What each name promises.** `catalogo-web:2027-05` promises whatever has that tag today. The digest promises that content. Neither promises that it is right: `calafate` has perfect digests and a key inside.

## 5. Three recipes and a new image

| Recipe | In a layer | In the config | Why |
| --- | --- | --- | --- |
| `uno` | yes | no | `COPY` closes layer 2 with the key. The `rm` adds a marker in layer 4 |
| `dos` | no | yes | The value of `ARG` stays in the history: on its own line and on that of the `RUN` that uses it |
| `tres` | no | no | The key is mounted only during that `RUN`, and the program doesn't keep it |

```text
in the config: history[1].created_by
in the config: history[3].created_by
```

**The corrected image.** A Dockerfile that works:

```dockerfile
FROM base-catalogo:1
COPY servidor.py config.ini leeme.txt /srv/app/
RUN --mount=type=secret,id=clave bajar-catalogo --clave-en /run/secrets/clave && rm -r /srv/app/ejemplos
CMD ["python3", "/srv/app/servidor.py"]
```

```text
The corrected image
fine   the key isn't in any layer or in the config
fine   the site is whole: its three files, the index and the CMD
```

**These also count:** mounting the key as a variable, with `env=CLAVE`; mounting it at another path, with `target=`; leaving the base's `ejemplos/` folder; or keeping Nahuel's order without copying the key. Copying it from the mount to a file and deleting it in the **same** `RUN` doesn't leave it in a layer either, because the layer is closed at the end of the step. It is easier to get wrong that way, and there is no need.

**These don't:** adding a `RUN rm` at the end, or going from `ARG` to `ENV`. The first adds another marker. The second leaves the key in two parts of the config.

**The tag and the digest.** Both images say `catalogo-web:2027-05`. The manifest of `calafate` is `sha256:b21a830b…`, and the corrected one's is another. Yours may be different from ours if you wrote another Dockerfile. Whoever asks for the tag will get the new one once it is published; whoever already downloaded the old one still has it.

**The note for Celia.** For example: “The catalogue image published on 3 May carries the server's key in its second layer. Whoever downloaded it can read it, even though the site doesn't show it. First we cut that key: the site keeps working and only the next index is delayed. Then we create another, publish the corrected image, tell the libraries and delete the old one from the download place. We don't know whether anyone read it; we are going to check on the server who has used the key since 3 May”.

Here revoking comes first because cutting it doesn't stop anything urgent. If the note starts by publishing the new image, the main thing is missing: the old key still works.

## 6. The lighthouse

| File | Visible | Layer | Key in | Why |
| --- | --- | --- | --- | --- |
| `etc/version-base` | yes | 1 | none | |
| `opt/turnos/app.py` | yes | 4 | none | Layer 4 replaces the one from layer 2 |
| `opt/turnos/correo.conf` | yes | 3 | **2** | Layer 3 brings one without the key. The one from layer 2 has it |
| `opt/turnos/ejemplo.env` | no | | none | It says `poner-la-clave-aca` (put the key here): it is there to be filled in |
| `opt/turnos/plantillas/aviso.html` | no | | none | Layer 3's opaque marker |
| `opt/turnos/plantillas/entrada.html` | yes | 3 | none | It comes in the same layer as the opaque marker |
| `opt/turnos/plantillas/grupo.html` | no | | none | The opaque marker too |
| `opt/turnos/plantillas/visita.html` | no | | none | The opaque marker too |
| Config | | | no | `CLAVE_CORREO_EN` (mail key in) says where to look for it, not what it is |

Here nobody deleted the key: they **replaced** it. There is no marker to catch the eye, and the file that is visible is fine. What looks worrying by its name, `ejemplo.env` and `CLAVE_CORREO_EN`, isn't a key.

**What to answer.** It isn't shared like this: layer 2 carries the mail key. The image has to be built again, with the `correo.conf` that doesn't have it from the first `COPY` on, and the layers and the config searched again. As the image hasn't left the office, revoking the key isn't as urgent as in Calafate. It is still worth changing if someone who shouldn't have it opened the image. If you said you would change it anyway, just in case, that counts too.
