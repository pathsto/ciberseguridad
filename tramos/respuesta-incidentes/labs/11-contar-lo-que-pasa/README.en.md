---
original: e123ac854edf
---
# Nine updates and one to repair

Fictional case. There is an incident at Radio Comunitaria Totoral and you write the updates, with the log cut at three moments. **Nothing is sent to anyone:** the programs read and write text files in this folder. They don't use the network or look at your computer.

You need Python 3.9 or later. Nothing is installed and no accounts or special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows.

## The files

| File | What it is |
| --- | --- |
| `radio.py` | Shows the log up to each moment, and your sentences next to what they cite. |
| `revisar.py` | Checks your updates. It has part of the answers: open it after you finish. |
| `comun.py` | What both of them use: how each file is read. |
| `textos/` | The whole logs, the channels and the update to repair. If you open them ahead of time, you lose the practice. |
| `solucion/` | The updates of the solution. For afterwards. |

`python3 radio.py preparar en` prepares the practice in English. `probar.sh` and `probar.py` are for whoever maintains the class: don't open them before you finish.

## Using it

From this folder:

```sh
python3 radio.py preparar en
python3 radio.py momento 1
python3 revisar.py 1
python3 radio.py frases 1
python3 radio.py pista
python3 revisar.py reparado
```

`momento` (moment), `frases` (sentences) and `revisar.py` take 1, 2 or 3. `frases` also takes `reparado` (repaired). With Bash, `bash preparar.sh en` and `bash check.sh` work too; with nothing after it, the second one checks everything you have started. To start again, rename `trabajo/`.

## How an update is written

```text
[users]
channel: page, air
what: A sentence with its citation [4]. Another with two [5 7].
unknown: We do not know yet who it was.
```

- **One line per item,** with its name, a colon and the text. If you split it over two lines, they count as one. 40 words fit.
- **A sentence ends** in a full stop, a question mark or an exclamation mark. The citation goes before it or right after it.
- **To say that something isn't known**, “we do not know yet”, “it is not known”, “unknown”, “nobody knows”, “it is unclear” and “it is not confirmed” are all fine. In `unknown` you can also cite a question from the log.
- **`channel`** takes only names from `trabajo/canales.txt`.
- **Times** go in the radio's time, UTC−3. In `next`, the log's time is also fine if you write `UTC`.

## What `revisar.py` checks

- that no line is missing and none goes over 40 words;
- that each sentence cites an entry or says it isn't known;
- that the entry exists, was written down at that time and hasn't already been corrected;
- that a claim doesn't rest only on a question;
- the time of the next update, the channels and, at moment 2, the correction;
- that the public update doesn't name what someone could try.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. **The program doesn't know whether your sentence says the same as the entry:** that is what `frases` is for, and you decide.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab's folder. `pwd` shows which one you are in.
- **“I can't find trabajo/…”**: you still have to run `preparar`, `momento` or `pista`, or you renamed a file.
- **“First finish the updates for moment…”**: the next one is shown when the one before has no `FAIL`. If you can't find how to fix one, compare that line with the one in `solucion/avisos-1.en.txt`.
- **“cites no entry…”** and the citation is there: check whether it ended up in the sentence before. Two sentences need two citations.
- **“changed after it went out”**: copy the file again from `trabajo/enviados/`.
- **“I don't know the title…”**: the titles are `[team]`, `[management]` and `[users]`, alone on their line.
- **“is not saved as UTF-8”**: save the file again with that option in the editor.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in under a minute. It uses the published solution in both languages, tries two other valid submissions and rejects the ones with the foreseeable mistakes. It doesn't touch `trabajo/`.
