---
original: 8316d70fbf05
---
# Your revised decision

## Back to the nephew’s plan (10 min)

Copy your answer to the opening question without changing it. Then answer:

- My first answer about which kernel the label program uses was… Now I would answer…
- About what it could read from `/srv/ferreteria`, my first answer was… Now I would answer…
- The test that changed my answer, or the one that held it up, was… (for example, the same `uname -r` in the virtual machine and in the Alpine container, the `cat` of `sueldos.txt` from a container running as root or the “Read-only file system” with `:ro`).
- The `docker run` I would sign for the label program is…, and each option is there because…
- I would revise it if…

Write, in your own words and without copying the reading, what happens from the moment you type `sudo docker run --rm alpine:3.22 uname -r` in the virtual machine until the number appears: which process is created, which namespaces it ends up in, which kernel handles the `uname` call and where the `uname` program that runs comes from.

## Present your log (12 min)

Write up cleanly, for the server log:

- the installed Docker version (`sudo docker version`) and the images you downloaded;
- the table of `uname -r` and `/etc/os-release` in the four places, with your predictions, and the drawing of the stack;
- the same process seen from both sides, the namespace numbers and what happened with `kill` and with `docker stop`;
- the caps read in `/sys/fs/cgroup`, what `nproc` and `free` showed, and the exit of the container that went over its memory cap;
- the table of the three ways of mounting `/srv/ferreteria`, with your prediction in each cell, and what changed with `--group-add`;
- your ruling on the nephew’s report.

Close with something your outputs don’t prove.

## Verification report (8 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… Still not proven…
- In part 5, the nephew’s statement that was hardest to decide was… and what decided it was…
- If I got help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Don’t include full conversations or personal data.
