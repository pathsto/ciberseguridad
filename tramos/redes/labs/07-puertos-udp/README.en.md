---
original: f52a7cdd1da8
---
# Orders over UDP

Checks the two programs from part 5 of the practice: `servidor_3.py` and `cliente_3.py`. You need a terminal with `sh` and Python 3.10 or later. No `sudo` or connection is needed: everything uses `127.0.0.1` and free ports.

1. Write your programs in a folder of your own, for example `~/redes07`, and write down what you expect each terminal to say.
2. Run `sh check.sh ~/redes07`. Without a folder, it looks in `trabajo/`, next to this file.
3. Each line starts with `bien` (fine) or `FALLA` (fails). It takes less than a minute and closes whatever it opens.

What it expects from your programs:

- `servidor_3.py PORT [RULE]`, with the rules `normal`, `pierde-pedido` and `pierde-respuesta`. It writes one line once it is listening. The message is `ID ORDER` and the reply ends with the number of orders noted.
- `cliente_3.py PORT "ID ORDER"`. It makes up to three identical sends. It shows the reply and exits with 0, or exits with 1 if it got none.

“Todo bien” (all fine) doesn’t check your predictions or your explanation.

Maintenance: `sh probar.sh` takes the programs published in the class, runs them, compares their output with the solution’s and checks that `check.sh` accepts that solution and rejects five versions that don’t meet the requirements. It needs Linux and `ss`, and it holds the answers: don’t use it as a reference for the exercise.
