---
original: a4eff33d0729
---
# Explain it and stand by it under questioning: La Percha Andariega

The lab for phase 9 of the Integrative final project. It has the templates for the report and the defence, a draw of questions for anyone not using an agent, and a checker. It works on your `proyecto` folder, with whatever you did in the earlier phases. You need Python 3.10 or later and nothing else. Git, if you have it, is used for one of the checks. The programs’ messages are in Spanish.

**If you’re doing the phase, don’t open `preguntas.en.md` before the defence.** It has the twenty questions.

1. `plantillas/en` has `informe.md`, `defensa.csv` and `correccion.md`: the report, the defence and the correction. You copy them to `etapa-9`. `plantillas/es` has the same ones in Spanish.
2. `sh check.sh etapa-9 informe`, from `proyecto`, checks only the report, before the defence.
3. `python3 sortear.py etapa-9 --idioma en` draws eight of the twenty questions and shows one. Once its row has an answer, it shows the next. With `--numero 27` you always get the same eight; without `--idioma en`, they come in Spanish. The draw is saved in `etapa-9/sorteo.json`.
4. `sh check.sh etapa-9` checks everything. Without `sh`, for example on Windows: `py comprobar.py etapa-9`.

The checker looks at whether:

- the report has its seven parts, and the first one has three decisions with their cost in hours and their risk;
- each mark, like `[A1]`, has its row in part 7, and the file, line or test it names exists in your project;
- the report is free of any password that opens something in your copy today;
- there are eight questions, at least one that attacks the strongest decision and another that changes an assumption;
- each answer cites evidence or says how you would find out;
- the corrected sentence is in the report, and the earlier one isn’t.

`FALLA` (fails) has to be fixed. `mirá` (look) is for you to decide: a line without a mark that seems to claim something, an acronym on the first page, a page of more than 450 words, a file Git doesn’t keep.

**It doesn’t say whether the file proves what you wrote**, or whether your decisions are good. It doesn’t open the links either. That is validated with the checklist in the practice.

Maintenance: `sh probar.sh` builds a project with the published solutions of the other phases, compares the output and the figures in the solution, tests the draw, and checks that `check.sh` accepts other valid submissions and rejects the ones that don’t meet the requirements.
