---
original: 2ab2d621f180
---

# Systems security and identity assessment

The pieces to check on your own what you learned in the stage's fifteen classes. None requires a paid service or another person. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 74 true or false statements, with “I don't know” as an option. Each attempt draws 32, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. A machine drifted from its access table in three places; then there is a log, two tokens and a decision about permissions. Six questions per case, and at the end a fact to check your prediction. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it is written so that a free one is enough. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A text for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The assessment is done on paper.** You do not need a virtual machine or `sudo`. The project does ask for a virtual machine of your own. If you also want to practise on it, the script from class 15 makes random changes for you to find. It is optional and not part of the rule.

## What it covers and what you validate separately

It covers classes 1 to 15.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** a virtual machine hardened for a fictional organization, with its table of who can do what, its scripts, the script that checks again and its report. You validate it with [`validar-proyecto.en.md`](validar-proyecto.en.md), and you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** finding and repairing a machine that drifted from its table in more than one place, and saying beforehand what each change should do; reading a log, deciding whether two tokens are accepted, explaining a decision about permissions and answering questions from two earlier stages. Those are the cases in this kit. You mark yourself with the [checklist](lista.md).
- **The challenges:** the stage has three. They are on the site and are optional. They are not part of the rule and do not hold back anything that comes next.

## The criteria

The true or false test has **eight criteria**, so the result tells you what to review:

| Criterion | Prefix | Classes |
|---|---|---|
| Accounts and PAM | `vf-cue` | 1, 2 and 4 |
| Second factor and SSH keys | `vf-seg` | 3 and 4 |
| Borrowed permissions and services | `vf-sud` | 5 and 6 |
| AppArmor and Windows permissions | `vf-apa` | 7 and 8 |
| Versions and secrets | `vf-ver` | 9 and 10 |
| Logs, directory and Kerberos | `vf-reg` | 11 and 12 |
| Federated identity, services and agents | `vf-tok` | 13 and 14 |
| Checking again | `vf-com` | 1, 5, 9, 11 and 15 |

The checklist and the cases use **six criteria**, all of them **essential**. They do not go by class, because when something fails nobody tells you which class it belongs to:

1. Find what drifted.
2. Repair, predict and test again.
3. Read what a log shows.
4. Decide whether a token is accepted.
5. Explain a decision about permissions.
6. Use ideas from two earlier stages.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the fifteen classes count as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (26 points or more out of 32, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask you to order a PAM file, say what a passkey checks or follow a repository's signature. Of that, what is taught in the classes this stage asks you to do is checked only by the test.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 26 points out of 32 (81 %, the same as in Data networks), the minimum of 2 per criterion, the 4 statements per criterion and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, what an option does, what closing an account cuts off or what a log falls short of proving. It does not measure whether you can review a new machine: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 32 statements are drawn from the bank: 4 from each criterion, in shuffled order. The criterion comes from the id (`vf-cue-…`, `vf-seg-…` and so on).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **26 points or more out of 32** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 26 are points, not correct answers: each wrong answer takes one away. For example, 26 correct and 6 “I don't know” reach the total, and so do 27 correct, 1 wrong and 4 “I don't know”. If you answer all 32, you need 29 correct: with 28 correct and 4 wrong you score 24. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has between 8 and 11 statements and 4 are drawn: on the second attempt you have already seen, on average, between 36 % and 50 % of the ones you get, and on the third, between 60 % and 75 %. If you're doing only the essential classes, the test asks only about classes 1, 3, 4, 5, 6, 8, 9, 10, 11 and 14, and there are between 6 and 8 statements per criterion: on the second attempt you have already seen, on average, between 50 % and 67 % of the ones you get, and on the third, between 75 % and 89 %. That is why it is better to wait more than a day. If you try again straight away, you may pass by remembering what you saw.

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

- 37 true statements and 37 false ones, with true and false ones in each criterion.
- True and false statements are of similar length. None depends on a word like “always” or “never”, and there are true ones that say “proves”, “shows” or “enough”, and false ones that say “may” or “not enough”, so that they cannot be answered by their form.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The machines, the people and the outputs are our own. We built the following points on a disposable Debian 13, with systemd, OpenSSH and sudo, and they gave what the cases say: the expired account and the key that still got in; the rule with `*`; what the probe reads and what the process sees before and after a restart; the `sudo` group and the old session that keeps it; the key in the log; passwords and forwarding, before and after reloading `sshd`; `limpiar` with the `s` and without it; the permissions in questions 5 and 6. **We did not run** AppArmor, Windows, Kerberos, the audit system or the agent's door for these cases. What they say about those comes from classes 7, 8, 11, 12 and 14 and their labs. The tokens were checked by hand. How the tools behave comes from:

- That in `sshd` the first value read is the one that counts: [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). What `restrict` and `command=` take away: [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html).
- That `*` also accepts spaces and that `""` means no arguments: [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html). That `less` runs commands with `!`: [less(1)](https://manpages.debian.org/trixie/less/less.1.en.html).
- `ProtectSystem=`, `InaccessiblePaths=` and `SupplementaryGroups=`: [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html). An account's expiry: [usermod(8)](https://manpages.debian.org/trixie/passwd/usermod.8.en.html).
- That a process already running without a profile stays without one: [apparmor(7)](https://manpages.debian.org/trixie/apparmor/apparmor.7.en.html).
- That the journal adds the fields starting with an underscore: [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html). The fields of Windows' 4624: [event 4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624).
- The order of a Windows permission list: [Order of ACEs in a DACL](https://learn.microsoft.com/en-us/windows/win32/secauthz/order-of-aces-in-a-dacl).
- The nonce: [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html), §3.1.3.7. The expiry, `exp`: [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html), §4.1.4. Who acts, `act`: [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §4.1.
- What `-allow_tix` does: [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html).
- Addresses and names reserved for examples: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html) and [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html), §6.2.

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don't know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
