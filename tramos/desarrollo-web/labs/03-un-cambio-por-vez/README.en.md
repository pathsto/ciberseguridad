---
original: 96581ded4a2c
---
# One change at a time, with Git · local practice

For class 3 of Software and web development. Fictional cases: a housing cooperative’s pages, a toy library’s notice board and a garden’s files. Everything happens in folders on your computer: there’s no server, no network, no accounts and no `sudo`.

You need Git 2.28 or newer, Python 3.10 or newer and Bash. Check with `git --version` and `python3 --version`.

## What’s here

| File | What it does |
| --- | --- |
| `preparar.sh` | Creates `trabajo/` with three repositories. It doesn’t overwrite a folder you’ve started. |
| `check.sh arreglos` | Says what’s missing in the history of `trabajo/arreglos`, parts 2 to 5. |
| `check.sh ludoteca` | The same with `trabajo/ludoteca`, part 6. |
| `cambios.py` | The program that creates and checks. The other two call it. |
| `paginas/` | Where the cooperative’s files come from. |

`probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

| Repository in `trabajo/` | What for |
| --- | --- |
| `arreglos` | The cooperative’s pages, with three mixed changes not saved |
| `ludoteca` | The history someone else saved |
| `huerta` | The example from the readings, to test the planted error’s notes on a copy |

`preparar.sh` doesn’t change your user’s Git configuration. In each of the three repositories it leaves a made-up identity, “Persona de práctica”, so that the first commit doesn’t stop if you never configured yours. It also turns off there any signing and automatic checks you may have. In your own projects you’ll use your name: `git config --global user.name "…"` and `git config --global user.email "…"`.

## Using it

From this folder:

```sh
bash preparar.sh
cd trabajo/arreglos
git rev-parse --show-toplevel
git status
```

The third command has to end in `trabajo/arreglos`. If it ends in something else, you’re in another repository. To check, come back to this folder:

```sh
bash check.sh arreglos
```

## If something fails

- **I don’t have Git.** On Debian and Ubuntu it’s in the `git` package. On macOS the system offers it the first time you run `git`. For Windows, the installer from [git-scm.com](https://git-scm.com/downloads) also brings Git Bash, a terminal where every command in the class works.
- **I don’t have Bash.** Use `python3 cambios.py preparar`, `python3 cambios.py revisar arreglos` and `python3 cambios.py revisar ludoteca`. On Windows, the command may be called `py`. In PowerShell, create `.gitignore` with the editor and not with `echo`: some versions write it in a format Git doesn’t read.
- **“Hace falta Git 2.28”** (Git 2.28 is needed). It’s from 2020. Update it the same way you installed it.
- **`not a git repository`.** You’re in another folder. Go into `trabajo/arreglos` or `trabajo/ludoteca`.
- **“Estás en la rama …, y se revisa main”** (you’re on another branch, and main is what gets checked). Run `git switch main` in that repository.
- **I want to start over.** Rename `trabajo/` and prepare again.

## What the checker looks at and what it doesn’t

It prints in Spanish: `bien` is something that’s right, `FALTA` something that’s missing and `aviso` a warning that doesn’t count against you. After `FALTA`, these words tell you where to look: `cambios sin guardar`, changes not saved; `junta más de un motivo`, that commit mixes reasons; `etiqueta`, the label; `color`, the color; `sector`, the Terraza option; `rama`, the branch; `cambió algo que ningún pedido nombra`, something changed that no request names; `la cartelera no quedó como se pidió`, the notice board isn’t as requested; `está en algún commit`, that file is in some commit even if you took it out later (`«Si algo falla»` is “If something fails” in the practice); `tiene que seguir en tu carpeta`, the file has to stay in your folder and be listed in a saved `.gitignore`. The last line says `cumple todo` if everything passes, or `para revisar` and how many to review. File names appear as they are.

It looks at the commits on `main` one by one: which reason each one touches, whether the contacts appear on any branch, whether the color changed and went back in full, whether Terraza came from a branch and whether something changed without anyone asking for it. It accepts another order, other messages and other ways of undoing. It doesn’t know whether your messages explain the reason, or whether you looked at `git diff --staged` before saving.

## Maintenance

`bash probar.sh` works in temporary folders. It runs the examples from the readings, solves the practice, tests the planted error’s nine notes and checks that `check.sh` accepts other valid answers and rejects the ones that don’t comply. Its parts run at the same time; `bash probar.sh lecturas` runs just one, and there are also `practica`, `validas` and `invalidas`. The solved notice board is stored as a fingerprint in `cambios.py`: it’s enough to compare and avoids reading the answer by accident.
