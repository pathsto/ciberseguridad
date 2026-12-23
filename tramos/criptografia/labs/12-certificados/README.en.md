---
original: 2754eefe766b
---
# A root, an intermediate and a clock

Fictional case. A homing pigeon league certifies the clocks that sign the arrival sheets. It's for predicting which certificates pass, seeing what changes when one is revoked and completing the program that decides. It's only files on your computer: it opens no connections and no servers.

You need Linux or macOS, Bash and **OpenSSL 3.0 or later**. No special permissions, accounts or internet needed. If you don't have it, the practice comes with saved output and can be done entirely with that.

## The files

| File | What it does |
| --- | --- |
| `limites.cnf` | The limits each authority writes in what it signs. Read it first. |
| `crear.sh` | Creates `raiz` (root), `norte` (north) and `reloj-07` (clock) in the `trabajo` folder. |
| `emitir.sh` | A key signs a new certificate. It doesn't ask whether it has permission. |
| `revocar.sh` | An authority notes that it revoked a certificate. It publishes nothing. |
| `publicar.sh` | An authority signs its revocation list, good for 7 days. |
| `aceptar.sh` | Decides whether the desk accepts a clock. It doesn't look at the lists yet: you write that. |
| `check.sh` | Presents nine new cases to your `aceptar.sh` and says which to look at again. |
| `comun.sh` | What the others share. No need to change it. |

`probar.sh` is for whoever maintains the class and solves the practice: don't open it before finishing.

The messages are in Spanish. The practice has a table with what they mean.

## The keys

They're on the P-384 curve. We use it for now, because many versions of OpenSSL still don't have ML-DSA. It isn't post-quantum: it will have to be replaced.

`trabajo` has unencrypted private keys, to keep the lab short. They're for testing, and only your user can read them. Don't use them for anything else, don't upload them anywhere and don't add these authorities to your system or your browser. When you finish, delete the folder.

## If something fails

- **`openssl version` says `LibreSSL`**: it's the one macOS comes with and it doesn't work here. If you use Homebrew, you may already have the other one. Try this command, which applies to that terminal, and check the version again: `export PATH="$(brew --prefix openssl@3)/bin:$PATH"`. If it's still the same, use the saved output.
- **`openssl` isn't found**: on Debian and Ubuntu it's the `openssl` package. If you can't install it, use the saved output.
- **On Windows**: we haven't tested it. If you already have WSL, follow the Linux steps inside it. If not, use the saved output.
- **`Ya hay autoridades en trabajo/`** (there are already authorities in trabajo/): you already ran `crear.sh`. Carry on with the next step, or delete the `trabajo` folder and start again.
- **`Ya hay un certificado…`** (there's already a certificate…): that name is taken. If you're repeating the practice, delete `trabajo` and run `crear.sh`.
- **`Could not open file`** when verifying: the file name is misspelled, you're not in the lab folder, or there are options after the certificate.
- **`aceptar.sh tiene un error de escritura`** (it has a typing error): the message says on which line. The most common is an unclosed quote.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It tests the checker with solutions that meet the task and with insecure versions. It uses the first `openssl` it finds.
