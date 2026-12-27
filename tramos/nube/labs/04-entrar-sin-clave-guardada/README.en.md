---
original: ca3573d4a3d9
---
# Getting in without a stored key

The lab for class 4 of Cloud and container security. You need Python 3.9 or later. No `sudo`, connection, account or installation is needed. The Red de Bibliotecas Populares Calafate and its tokens are invented: they carry no signature, they can't be used to get in anywhere and no program connects to anyone.

1. Copy the folder `inicial/` (starting files) to a place of your own, call it `tokens` and work there. The practice says what each file does.
2. `python3 entrar.py CONDITION` compares a condition with the ten tokens.
3. `sh check.sh FOLDER tabla` checks your table. `sh check.sh FOLDER mia` checks your condition. Without the last word, it checks both. Without `sh`, for example on Windows: `py comprobar.py FOLDER tabla`.

On Windows, write `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`tabla.csv`** (table): the ten rows, in any order, separated by commas or semicolons. In `corresponde` (is it the right job) and in the three conditions, write `yes` or `no`; `si` works too. In `dato` (value) write at least one name from `tokens.json` that shows your decision. A wrong prediction is valid if you explain it.
- **`condicion-mia.json`** (my condition): it lets in the job that publishes today and keeps the others out. There are several right ones. You can write the name of the value alone, `sub`, or with the issuer in front, as in AWS.

Each line of the checker starts with `bien` (fine) or `FALLA` (fails), and a failing one says what to look at. `comprobar.py` has the answers: open it after you finish.

`condiciones.py` is for studying. It reads `StringEquals`, `StringLike` and `StringNotEquals`. For any other comparison it answers «no lo puedo evaluar» (I can't evaluate this). It doesn't check signatures.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `py` or `python`. If there is none, Python has to be installed |
| `No encuentro ...` (I can't find) | You are in another folder, or the path has spaces and goes in quotes |
| `No pude leer ...: Expecting ...` or `Illegal trailing comma ...` (I couldn't read) | The JSON has a comma, quote or brace too many or too few near the line it names |
| `el primer renglón tiene que decir ...` (the first line has to say) | The table's header was changed. Copy it from `inicial/tabla.csv` |
| `tiene columnas de más` (it has extra columns) | A text has commas. Put it in double quotes |
| `está dos veces en el mismo lugar` (it is twice in the same place) | Put both values inside a single `StringEquals` |
| `deja afuera al trabajo que publica hoy` (it keeps out the job that publishes today) | Compare your condition with the values of T09, letter by letter |

`solucion/` (solution) has a table and two conditions that pass. `probar.sh` is for whoever maintains the class.
