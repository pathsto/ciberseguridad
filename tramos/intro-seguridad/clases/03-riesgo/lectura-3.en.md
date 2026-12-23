---
original: 8f0129f96ddb
---
# A copy you can get back to work with (7 min)

**Fictional case.** A greengrocer recovers Monday's list. It opens fine. On Tuesday the price of tomatoes had changed, with authorization. What would you charge if you put that copy back on the counter?

A copy can open and be out of date. Before replacing anything, find the last approved version of **that file**. Compare the closing hash, the later record and the content you have now. If the record authorizes a later change, keep that version. If you cannot identify a reliable reference, stop.

> **Source:** [Back up and recover from information loss](https://securityinabox.org/en/files/backup/), Security-in-a-Box, Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Adaptation of the recovery test. The comparison with the record and the greengrocer are our own.

## A separate output

Read this fictional example on paper. In the practice you will choose the real names from your synthetic round.

```sh
tar -tzf lunes.tar.gz
tar -xOzf lunes.tar.gz datos/tomate.csv > ensayo/lunes.csv
```

A package gathers several files. In the first command, `t` lists their names. Copy the exact internal path. In the second, `x` extracts and the capital letter O sends the content to standard output, where you would normally see the text. In both, `z` indicates gzip compression and the package name goes after `f`.

The terminal interprets `>` and directs that output to a file. If it already exists, you can lose what was there before, even if you made a mistake typing the internal path. That is why each attempt goes to a **new name** in an empty trial folder. Ask for a single file per attempt.

Check that the command finished correctly. Compare the hash of the result with the reference and open the trial file to see whether it works. What would you do if the name matches and the hash does not?

> **Sources:** adapted from the redirection explanation in [Pipes and Filters](https://swcarpentry.github.io/shell-novice/04-pipefilter.html), © [The Carpentries](https://carpentries.org/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Brief summary with our own commands. To look up the options: [tar(1)](https://man7.org/linux/man-pages/man1/tar.1.html), Free Software Foundation, GPLv3+ notice, link only, without reproducing the manual.

## Takeaways

- A list of incidents helps estimate frequency. To estimate harm, ask what work stops.
- When you lose a key, look for a complete path before crossing out each access.
- Test the copy separately. Keep the work approved after the closing.
- Choose a measure and write down what could fail even if it works.
