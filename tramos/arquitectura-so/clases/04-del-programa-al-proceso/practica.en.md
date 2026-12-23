---
original: 40205020bf8c
---
# Two copies of your program

**Help allowed: documentation** in parts 1 to 3: the book, the man pages for `ps` and `/proc`, and the simulator’s README and code. In part 4, **no help**: paper, pencil, the simulator and the rules from this class. Everything is free and needs no account: the book and the simulator are downloaded from their authors’ websites.

**Before checking**, write down what you expect: what a command shows, what a trace looks like, how long a case takes. **Afterward**, compare and explain the difference. End each part with something your evidence shows and something it doesn’t. What you do in part 2 goes into the log for this stage’s server: keep it.

## 1. The definition in the book (25 min)

1. **Before opening the book**, write in your own words what a process is and what the operating system has to keep about each one.
2. Open chapter 4 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), “The Abstraction: The Process.” Find and copy, with the section number:
   - the informal definition of a process (in the introduction and again in §4.1);
   - the parts of the machine state that §4.1 names;
   - what the operating system does before jumping to `main()` (§4.3);
   - the three states and the four transitions in figure 4.2 (§4.4);
   - what xv6’s `proc` structure in figure 4.5 (§4.5) keeps, and which of its fields match what you saw in the reading.
3. Compare the book’s definition with the one in [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043), in Spanish, which in our translation reads: “a unit of activity characterized by the execution of a sequence of instructions, a current state, and an associated set of system resources.” What does each one put in the foreground?

**To pick up later:** keep together your definition from before, the quotes with their section and the comparison.

## 2. Two copies in your virtual machine (55 min)

Start the Debian virtual machine from class 3 and log in with your user.

1. Write the script from the reading with `nano espera.sh`:

   ```sh
   #!/bin/bash
   echo "Copy with PID $$; my parent is $PPID"
   sleep 600
   ```

2. Run `echo $$` and write down your shell’s PID.
3. **Before running the copies**, make a table with one row per question and one column per copy, and write down what you expect: are the two PIDs the same? And the PPIDs? What STAT letter will they have? What files will they have open? Will both have `/usr/bin/bash` among their memory regions, and at the same virtual addresses?
4. Run `bash espera.sh &` twice and then `ps -o pid,ppid,stat,rss,cmd`. Copy the output.
5. For each copy of `bash espera.sh`, run and copy:

   ```sh
   grep -E '^(Name|State|Pid|PPid|VmRSS|Threads)' /proc/<PID>/status
   ls -l /proc/<PID>/fd
   grep bash /proc/<PID>/maps
   ```

   In the `maps` output, the columns are address, permissions, offset, device, inode and file, according to [proc_pid_maps(5)](https://man7.org/linux/man-pages/man5/proc_pid_maps.5.html).
6. Fill in your table with what you observed. For each row, mark **same**, **different** or **can’t tell from this output**, and explain. Say in particular what shows that the two copies run the same program, and what you can’t know about whether they share physical memory.
7. **Before doing it**, write down what will happen to each copy if you end one of the `sleep 600` with `kill <PID of the sleep>`. Do it, run `ps` again and explain what you see.
8. End whatever is left with `kill` and check with `ps` that nothing is still running.

**To pick up later:** keep the script, the outputs and the table of predictions with what you observed.

## 3. Traces with the simulator (45 min)

1. Download the simulator. If `python3` isn’t installed, install it with `sudo apt install python3`. You can also do this part on your host, if it has Python 3.

   ```sh
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/cpu-intro/process-run.py
   python3 process-run.py -h
   ```

   With `-P`, each process is written as a list: `c3` is three CPU instructions, `i` is an input and output (which the simulator completes with its `io_done`), and processes are separated with `:`. For example, `-P c2,i,c1:c4` is the worked example in the second reading. This way of writing processes isn’t in the README: it comes from `process-run.py` itself, from the comment on the function that loads each process and from the code that splits processes at `:`.
2. For each case, **first** write the complete trace on paper, the total ticks and the CPU use. **Then** run the same command with `-c -p` and compare. If they don’t match, find the tick where you went off track and which rule you applied wrong.
   - a. `python3 process-run.py -P c3:i,c1 -L 3` and then `python3 process-run.py -P i,c1:c3 -L 3`: the same jobs, in the other order.
   - b. `python3 process-run.py -P i,i:c4 -L 2`.
   - c. `python3 process-run.py -P i,c2:i,c2 -L 3`: both processes ask for input and output.
3. With what you saw in a, write a short rule: if one process does input and output and another only uses the CPU, which one should start, and why?

**To pick up later:** keep the paper traces and the simulator outputs side by side.

## 4. Julián’s report (35 min)

Here’s a fictional case. On a server with a single CPU, two jobs have to run overnight: a **backup**, which does three disk reads, and a **compression**, which only calculates. In the simulator, with input and output that lasts 3 ticks, they’re `i,i,i` and `c6`. Julián proposes in his report:

“Let’s run the whole backup first and then the compression, one after the other. If we mix them, the system wastes time switching from one to the other and both finish later.”

Decide whether you’d sign the report. **Before simulating**, write down your prediction. Then use the simulator to compare what Julián proposes with the other ways of running them the simulator allows, and for each one write down when each job finishes, the total and the CPU use. Hand in your verdict with that evidence, the proposal you’d make and which part of Julián’s argument the simulator doesn’t let you check.

**To pick up later:** keep your prediction, the outputs and the verdict before you open the solution.

> **Sources.** The definition quoted in part 1 is from [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043) in Spanish, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the translation is ours. The book and the simulator, by Remzi and Andrea Arpaci-Dusseau, we only link to (they have no open license); the `-P` syntax is summarized in our own words from the code of `process-run.py`. Julián’s case is our own.
