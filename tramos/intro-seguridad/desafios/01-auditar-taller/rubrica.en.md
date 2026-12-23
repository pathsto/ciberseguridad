---
original: 1a26aa9c23f4
---
# Rubric for the written part

**Audit a workshop's server.** Report for whoever runs the workshop, up to 400 words. It passes with "achieved" or "outstanding" in all three criteria. The examples come from a fictional instance; the names change in each one.

## Priority

| Level | What you see | Example |
|---|---|---|
| Not yet | Does not choose a finding or does not say why | "The three findings are important and need to be dealt with." |
| Achieved | Chooses one and justifies it by the impact on the workshop | "First the change in `proveedores-4015.csv`: with an altered price the workshop buys or quotes wrongly from today on, and it is fixed with a copy." |
| Outstanding | Also compares it with another finding and says what would change the decision | "First the change in `proveedores-4015.csv`, because it affects today's purchases. The extra permission comes second: it shows that it could be read, not that it was read. If the logs showed accesses by the pasante account to that file, I would deal with it first." |

## Evidence

| Level | What you see | Example |
|---|---|---|
| Not yet | States things without saying where they come from | "Someone modified a file and there is a wrong permission." |
| Not yet (convincing but without evidence) | Sounds confident and technical, but does not cite anything that can be checked | "After an exhaustive analysis of the server, it is clear that an insider altered the supplier prices to divert purchases and that the exposure of deliveries facilitated the leak. It is a serious incident that requires immediate action." |
| Achieved | Cites the evidence for each finding | "The hash of `proveedores-4015.csv` matches neither `aprobados.sha256` nor any applied change in the log. `entregas-7699.csv` has `-rw-r--r--` and is internal according to `duenos.csv`." |
| Achieved (brief but sufficient) | Short, and each finding has its evidence | "`proveedores-4015.csv`: hash different from the approved one and no authorized change in the log. `entregas-7699.csv`: internal and readable by others (`-rw-r--r--`)." |
| Outstanding | Also separates what the evidence proves from what it does not | "The different hash proves that the content changed, not who changed it: the log does not record it. The permission proves that any account could read `entregas-7699.csv`, not that someone read it." |

## Proposed control

| Level | What you see | Example |
|---|---|---|
| Not yet | Generic or unrelated to what was found | "Improve the server's security." |
| Achieved | Concrete and related to the finding | "Every night, compare the hashes in `datos/` with the approved ones plus those in the log, and alert admin1 if any appears in neither of the two." |
| Outstanding | Also says how it would be checked that it works | "The same, and to test it I would deliberately change a row in a test file: the alert has to arrive the next morning. If it does not arrive, the control does not work." |

## For graders

Before grading for the first time, grade these examples without looking at the level and compare. Pay attention to the two calibration examples: the convincing one without evidence stays at "not yet" and the brief one with evidence reaches "achieved". What is graded is what is shown, not how it sounds: do not lower a level for style, fluency or length.

Return the level for each criterion and, per criterion, feedback that names a decision, a piece of evidence and a next step, without rewriting the solution. If your level and the other peer's do not match on a criterion, whoever maintains the path decides.
