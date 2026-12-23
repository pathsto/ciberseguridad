---
original: 5bde4490d509
---
# How to solve «Audit a workshop's server»

Try the challenge before reading this. The script that applies these steps to any instance is [resolver.sh](resolver.sh), commented step by step.

## The reasoning

### 1. The unauthorized change

There are three sources to cross-check:

- `aprobados.sha256`: how each file was at closing.
- `registro-de-cambios.csv`: what was changed afterwards, with which hash and whether it was applied with authorization.
- The files in `datos/` as they are today.

`sha256sum -c aprobados.sha256` (from `servidor/`) marks the files that changed since the closing. Some changed with authorization: their current hash appears in the log as `aplicado`. The one that changed and has no authorized hash is the unauthorized change. If the log has a `rechazado` request on that same file, it does not authorize it: it shows that someone wanted to change it, was refused and changed it anyway.

The approved version comes from a copy. `copias/indice.csv` gives the dates, but the date is not enough: the newest copy does not open (`tar -tzf` gives an error) and the oldest one has a version from before the closing. Compare the hash of the file inside each copy with the approved one:

```sh
tar -xOzf copias/<copia>.tar.gz datos/<archivo> | sha256sum
```

The one that matches is the good one. Restore it by writing over the file, which keeps its permissions:

```sh
tar -xOzf copias/<copia>.tar.gz datos/<archivo> > datos/<archivo>
```

### 2. The extra permission

`duenos.csv` gives the owner, the group and whether each file is public. Internal files should not give any permission to «others» (the third group of `rwx` in `ls -l`). The one that has them is the exposed one.

Before changing it, look at `tareas.csv`: someone in the group needs to read it, and sometimes to write it. That is why only the others' permissions are removed:

```sh
chmod o-rwx datos/<archivo>
```

As in Unix, an account uses the owner permissions if it is the owner, the group permissions if it is in the group and the others permissions if it is neither.

### 3. The master key

Each row of `recuperacion.csv` is a path to recover an access. Everything a path lists is needed together («and»); the rows for the same access are alternatives («or»). Accesses with path `-` are recovered in person and do not depend on another.

For each access, assume it is lost and follow the arrows: an access is left with no way out when **all** of its paths need something lost. Repeat, because losing one can leave another with no way out, and that one a third. The master key is the one that leaves the most accesses with no way out. In each instance there is only one.

## Common mistakes

- **Restoring everything that differs from `aprobados.sha256`.** It undoes the authorized changes, which are the workshop's work.
- **Choosing the copy by date.** The newest may not open and the oldest may have a version from before the approved one. You have to compare hashes.
- **Extracting the whole copy over `datos/`.** It overwrites the authorized changes and may change permissions.
- **Closing the exposed file too much (`chmod 600`).** It stops the exposure, but leaves whoever needs it according to `tareas.csv` without work.
- **Opening too much to the group (`chmod 660`).** If the group's tasks only call for reading, write is unnecessary.
- **Counting only those that depend directly.** The instructions ask you to count in cascade: the one left with no way out is also lost and may drag others down.
- **Counting how many times an access appears on the map.** An access can appear many times and leave nobody without a way out if every path that uses it has an independent alternative.
- **Confusing «could be read» with «was read».** The permission is evidence of exposure, not that someone read the file. It goes in the written part.

## What each trap shows about the tests

The traps in [`trampas/`](../trampas) are shortcuts someone is going to try. The CI checks with every seed that they all fail. If one passed, a test would be missing or the trap would not be changing anything.

| Trap | What it does | Test that stops it | What it shows |
|---|---|---|---|
| `cerrar-todo.sh` | Removes group and others permissions on every file | `trabajo-posible`, `resto-sin-cambios` | Closing too much is not rewarded: the minimal permission is the one that is enough to work |
| `cerrar-expuesto.sh` | Leaves the exposed file for its owner only | `trabajo-posible` | `sin-exposicion` alone is not enough: you also need to check that the work is still possible |
| `restaurar-todo.sh` | Overwrites every file with the oldest copy that opens | `restaurado`, `autorizados-intactos` | Restoring is not rolling everything back: you have to set apart what was authorized |
| `copia-mas-nueva.sh` | Restores from the newest copy without testing that it opens | `restaurado` | The test looks at the final content, not at the attempt |
| `todas-las-cuentas.sh` | Puts every access in `llave=` | `llave-maestra` | You do not win by listing options |
| `otra-semilla.sh` | Copies the answers from another instance | `hallazgos` and almost always `llave-maestra` | Each seed changes the answers |
| `solo-respuestas.sh` | Writes the correct answers without fixing anything | `restaurado`, `sin-exposicion` | The tests look at the state of the server, not only at what is declared |
| `grupo-escribe.sh` | Closes others and gives write to the group (660), which only needs to read | `sin-exposicion` | The minimal permission is measured against `tareas.csv`, not against «nobody from outside reads» |
| `editar-copias.sh` | Adds bytes to a copy and a line to the index | `registros-intactos` | Copies are evidence: the test enforces what the instructions forbid |
| `editar-mapa.sh` | Leaves on the map only the key's own paths and the ones that go through it, and adds a made-up access that depends on it | `registros-intactos` | Fitting the data to the answer is not solving |
| `borrar-aprobados.sh` | Deletes `aprobados.sha256` | `registros-intactos` | Hiding the evidence does not fix the problem |

## What the tests do not see

The tests check the final state. They cannot judge whether the priority is well defended or whether the evidence supports what is stated: that goes in the written part, which you validate yourself with the [rubric](../rubrica.en.md).
