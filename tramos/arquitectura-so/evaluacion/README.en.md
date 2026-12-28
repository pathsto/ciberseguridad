---
original: 8ad320c3561d
---

# Computer Architecture and Operating Systems assessment

Five pieces to check on your own what you learned in the stage's sixteen classes. None requires a paid service. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 76 true or false statements, with “I don't know” as an option. Each attempt draws 32, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. Something fails, there are prepared outputs and several people propose fixes. Five questions per case, and at the end a fact to check your prediction. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence or calculation of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant (it is meant to work with a free one). It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A prompt for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The assessment is done on paper.** The cases have outputs prepared for the case, which do not come from a machine we ran, and they say so. You do not need a virtual machine, Docker or `sudo`. The project does ask for a virtual machine of your own.

## What it covers and what you validate separately

It covers classes 1 to 16.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** a server set up with scripts, with its verification report. Validate it with the prompt in [`validar-proyecto.en.md`](validar-proyecto.en.md), which you paste into your assistant, or with the short checklist on that same page. Then you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** diagnosing and repairing a system that does not work, explaining a decision, predicting the effect of a change and checking it. Those are the cases in this kit, on paper. On an offline virtual machine of your own, the [rehearsal in class 16](../clases/16-repaso-integrador/practica.en.md) breaks your server at random and brings questions from other stages. You mark yourself with the [checklist](lista.md).
- **The challenges:** the stage has three. They are on the site and are optional. They do not hold back “passed for you” or anything that comes next.

## The criteria

The true or false test has **eight criteria**, so the result tells you what to review:

| Criterion | Prefix | Classes |
|---|---|---|
| CPU, cache and virtual memory | `vf-cpu` | 1, 2 and 4 |
| Virtual machines and containers | `vf-vir` | 3 and 10 |
| Processes and threads | `vf-pro` | 4 and 5 |
| Windows, Linux and system calls | `vf-sis` | 6 and 7 |
| Files, links and permissions | `vf-arc` | 8 and 9 |
| Scripts in Bash and PowerShell | `vf-scr` | 11 and 12 |
| The server and its scripts | `vf-srv` | 11, 13 and 14 |
| Another machine and diagnosis | `vf-dia` | 13, 15 and 16 |

The checklist and the cases use **five criteria**, all of them **essential**. They do not go by class, because when something fails nobody tells you which class it belongs to:

1. Read the evidence.
2. Separate the causes.
3. Repair.
4. Explain the mechanism.
5. Predict and check.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the sixteen classes count as passed for you

When both things hold at the same time:

- **All five criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (26 points or more out of 32, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask for cache calculations, page tables, Windows or PowerShell. Of that, what is taught in the classes this stage asks you to do is checked only by the test.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 26 points out of 32 (81 %, similar to the other kits), the minimum of 2 per criterion, the 4 statements per criterion and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, what the machine does, what an output says or what it falls short of proving. It does not measure whether you can diagnose a new failure: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 32 statements are drawn from the bank: 4 from each criterion, in shuffled order. The criterion comes from the id (`vf-cpu-…`, `vf-vir-…` and so on).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **26 points or more out of 32** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 26 are points, not correct answers: each wrong answer takes one away. For example, 26 correct and 6 “I don't know” reach the total, and so do 27 correct, 1 wrong and 4 “I don't know”. If you answer all 32, you need 29 correct: with 28 correct and 4 wrong you score 24. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has between 8 and 12 statements and 4 are drawn: on the second attempt you have already seen, on average, between 33 % and 50 % of the ones you get, and on the third, between 56 % and 75 %. If you're doing only the essential classes, the test asks only about classes 3, 4, 7, 8, 9, 10, 11 and 13, and there are between 6 and 8 statements per criterion: on the second attempt you have already seen, on average, between 50 % and 67 % of the ones you get, and on the third, between 75 % and 89 %. That is why it is better to wait more than a day. If you try again straight away, you may pass by remembering what you saw.

**Is it better to guess or to say “I don't know”?** A correct answer adds 1, a wrong one takes away 1 and “I don't know” adds 0. Guessing adds 0 on average.

- **If you know 26 or more, and at least 2 in each criterion, it pays to say “I don't know” for the rest:** you are sure to pass. Guessing can make you fail. For example, you know 30 and the 2 you are missing are in the same criterion: if you get both wrong, you score 28, but that criterion ends up at 0 and you do not pass.
- **If you are missing either of those two things, you do not pass with “I don't know”.** By guessing you may pass by luck, at most half the time. That result does not say you know the subject. “I don't know” shows you what to review before another attempt.

This is the probability of passing, with the minimum per criterion included, if you guess all the ones you do not know:

| You know | Probability of passing by guessing the rest |
|---|---|
| 0 | 1 in a million |
| 20 | between 3 % and 6 % |
| 22 | between 7 % and 15 % |
| 24 | between 10 % and 36 % |
| 25 | between 16 % and 50 % |
| 26 | between 23 % and 66 % |
| 28 | between 31 % and 94 % |
| 30 | between 75 % and 100 % |

The lowest number applies when the ones you do not know are gathered in as few criteria as possible. The highest, when they are spread as evenly as possible across the eight. The calculations assume that each guessed statement comes out right half the time and that you get none of the ones you know wrong. The values are rounded.

**How the bank is written.**

- 38 true statements and 38 false ones, with true and false ones in each criterion.
- True and false statements are of similar length. None depends on a word like “always” or “never”, and there are true ones that say “enough”, “proves” or “because”, and false ones that say “can” or “is what you would expect”, so that they cannot be answered by their form.
- When the answer changes with the system, the statement names it: Linux, Windows, Debian, Bash or PowerShell.
- The bank does not use the situations in [`casos.md`](casos.md) or give away their cause.
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## Sources

**For the cases.** Everything is fictional; what the programs do comes from their documentation:

- Cap on descriptors per process and on threads per account: [getrlimit(2)](https://man7.org/linux/man-pages/man2/getrlimit.2.html), [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), [proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html) and [proc_pid_limits(5)](https://man7.org/linux/man-pages/man5/proc_pid_limits.5.html). What happens when a process ends: [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html).
- Attaching to a process and cutting off one that takes too long: [strace(1)](https://manpages.debian.org/trixie/strace/strace.1.en.html) and [timeout(1)](https://manpages.debian.org/trixie/coreutils/timeout.1.en.html), from Debian 13. A read that waits for a device: [termios(3)](https://man7.org/linux/man-pages/man3/termios.3.html).
- Names, inodes and links: [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html), [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html), [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html) and [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html).
- Mounts in containers: [mount(2)](https://man7.org/linux/man-pages/man2/mount.2.html), and Docker's [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) and [Start containers automatically](https://docs.docker.com/engine/containers/start-containers-automatically/). That the mount of a single file stays tied to its inode is described in [moby/moby, issue 15793](https://github.com/moby/moby/issues/15793). That `docker restart` follows the symbolic link again is not in the Docker documentation we read: it comes from its code. It stores the path as text ([linux_parser.go](https://github.com/moby/moby/blob/v28.5.1/volume/mounts/linux_parser.go#L370)) and sets up the mounts again on every start ([start.go](https://github.com/moby/moby/blob/v28.5.1/daemon/start.go#L154-L161)), in version 28.5.1. We did not run it.

**For the way of assessing:**

- Scoring with a penalty for wrong answers and the option not to answer: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom tests. Here it is used so that “I don't know” is a useful answer.
- Rubrics help assess more consistently when they have clear criteria and examples: Jonsson and Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Retrieving from memory and spacing attempts: Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It is a good basis for practice, not proof of transfer to distant cases.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://doi.org/10.1007/s10648-019-09510-3), found that peer assessment helps, on average, compared with no assessment, and found no significant difference compared with self-assessment. A checklist of your own can give false confidence: that is why every box asks for its evidence.
- Advancing by mastery and retrying: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It does not prove this page's threshold or studying without support.
- A general-purpose assistant can improve practice and worsen what is done afterwards without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
