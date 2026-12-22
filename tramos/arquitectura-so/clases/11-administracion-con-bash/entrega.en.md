---
original: 1432ba26f81e
---
# Your revised decision

## Back to the nephew’s plan (10 min)

Copy your answer to the opening question without changing it. Then answer:

- About what the report run with `sudo` would say about Tomás and Lucía, my first answer was… Now I would answer…
- About what could go wrong with no argument or with a folder with a space, my first answer was… Now I would answer…
- About how to know whether the script went well without reading the whole report, my first answer was… Now I would answer…
- The test that changed my answer, or the one that supported it, was… (for example, the `sudo` column against the `sudo -u tomas` one, the unreplaced `*` in the `pedidos` error or the exit status of the empty folder).
- The way of running the daily report I would sign off on is…, with the account…, and the script is kept in… because…
- I would revise it if…

Write, in your own words and without copying the reading, what happens from the moment you type `sudo -u tomas /usr/local/bin/legibles.sh /srv/ferreteria` until the first line appears: which process is created and with which account, what the kernel checks before letting the file run, who replaces the `*` and who answers each `-r`.

## Present your log (12 min)

Write up cleanly, for the server log:

- the final version of `estado.sh` and `legibles.sh`, where they were installed and with which owner and permissions (`ls -l /usr/local/bin/estado.sh /usr/local/bin/legibles.sh`);
- the table of cases from part 3, with your predictions, the output and the status of each one, and your decision about `nullglob`;
- the table of accounts from part 4, with the cells where you were wrong and why, and the two `find` outputs;
- today’s report for Marta, with the account you obtained each output with, the change in the scripts and its test.

Close with something your outputs don’t prove.

## Verification report (8 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… What still isn’t proven…
- In part 5, what was hardest to find was… and what made me find it was…
- If I got help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Don’t include complete conversations or personal data.
