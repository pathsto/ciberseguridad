---
original: 7dca426996f1
---
# Which advisory to deal with first

## An advisory is not an order

Hashes make sure you always install the same thing. Sometimes that same thing has a flaw that someone discovers later. Then a **security advisory** is published. It usually says which package, which versions, which part of the code, what can happen, how severe it is and in which version it was fixed.

A program that looks for advisories, such as `pip-audit`, compares your list of versions with the published advisories. One day three turn up together, and you have to decide where to start.

The **severity** says how much harm the flaw can do when it happens. It does not say whether it happens in your program. That takes three questions, in order:

1. **Is it my version?** You compare what is **installed** with the advisory’s range. Versions are compared part by part, as numbers: 1.12 comes after 1.7, even though as text it looks the other way round. If it is not in the range, it does not affect you. You write that down and stop there.
2. **Does my program reach that part?** You look for who calls that function: your code and also the other packages you use.
3. **With what data?** It is different if anyone outside writes it or if your own program supplies it.

If someone is already exploiting the flaw, that goes to the front. There is a public catalogue of the ones known to be in use, the *Known Exploited Vulnerabilities* from CISA, a United States agency.

## Less urgent is not never

A function your program does not call goes later. It does not disappear: tomorrow someone may start using it. That is why the decision is written with three things: what you looked at, what you decided and **what would make you look again**.

| Situation | What to do |
| --- | --- |
| Your version is affected and your program gets there with other people’s data | Deal with it now: update and test |
| It is affected and nobody calls that function | Write it down, and update when you can. Look again if the code changes |
| Your version is not in the range | It does not affect you. Write down which version you compared |
| It is affected, you get there, and there is no fixed version | Cut the path in the meantime: turn that function off or isolate it. Look again |

In the last row, limiting which data gets in helps only if you know the flaw well and the limit covers every path.

## Updating is a change

The fixed version is different code. Treat it like any change:

1. Write a test that shows the flaw **in your program**. It has to fail with the old version.
2. Change the number and the hash together.
3. Install in a new environment and run all the tests, not just yours.

The test stays. If someone takes the version back, it warns you.

## What an assistant suggests

The best dependency may be the one you do not add. An AI assistant that writes code suggests packages, and it may name one that **does not exist**. A 2024 study asked 16 models for code: on average, at least 5.2% of the packages named by the commercial ones did not exist, and 21.7% for the open-source ones. Models change, so today’s number may be different. The risk is that someone registers that name and puts whatever they like there.

It is not enough for the package to exist, either. It may have a name almost identical to the one you were looking for. Before installing, and without installing it “to have a look”, there are four questions:

- **Does it exist?**
- **Is it the one I was looking for?** You get there from the project’s page, not by resemblance.
- **Who maintains it?** Since when, how actively, and what happens to its advisories.
- **Do I need it?** Python may already include it.

A “yes” to one does not answer the others. You will use them in the practice.

## Takeaways

- Pinning the version pins a name. Pinning the hash pins the content, and it holds for all the packages or for none.
- The hash is written down from a file you decided to trust, not from the one you want to check. If it does not match, you find out why; you do not copy the new one.
- An advisory is decided with three questions: my version, whether I reach that part and with what data. Severity alone does not set the order.
- Before adding a package: that it exists, that it is that one, who maintains it and whether you need it.

> **Source:** that severity does not say how likely it is, the CISA catalogue, that a function that is not reached has lower priority and must be documented, and what to do without a fixed version, adapted from “Prioritizing which issues to handle first” and “Cases” in [Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions about a package, from “Initial Assessment” and “Maintenance & Sustainability” in [Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software), by OpenSSF, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, translation, table and our own examples. The percentages, from [We Have a Package for You!](https://arxiv.org/abs/2406.10279), by Spracklen and colleagues; link only.
