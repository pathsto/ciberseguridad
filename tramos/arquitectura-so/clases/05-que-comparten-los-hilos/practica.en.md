---
original: fa9266c6736c
---
# Two threads in your program

**Help allowed: documentation** in parts 1 to 3: the book, the man pages for `ps`, `/proc` and `pthreads`, and the simulator’s README and code. In part 4, **no help**: paper, pencil, the simulator and the rules from this class. Everything is free and needs no account: the book and the simulator are downloaded from their authors’ websites, and the compiler is installed from the Debian repositories.

**Before checking**, write down what you expect: what a command shows, what a trace looks like, what a variable holds at the end. **Afterward**, compare and explain the difference. End each part with something your evidence shows and something it doesn’t. What you do in part 2 goes into the log for this stage’s server: keep it.

## 1. The chapter in the book (25 min)

1. **Before opening the book**, write in your own words what two threads of a process share, what each one has and why an addition to a shared variable can go wrong.
2. Open chapter 26 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), “Concurrency: An Introduction.” Find and copy, with the section or the figure:
   - how a thread is like a process and how it differs (introduction to the chapter);
   - what’s saved in a thread control block and what doesn’t need to be switched when going from one thread to another of the same process (introduction);
   - how the address space changes with two threads (figure 26.1);
   - the two reasons for using threads and when it’s better to use processes (§26.1);
   - what value the program in figure 26.6 expected and what values it gave (§26.3);
   - the trace in figure 26.7 and the four terms in the “Key Concurrency Terms” box (§26.4).
3. Compare the book’s summary with the sentence in [Hilo (informática)](https://es.wikipedia.org/w/index.php?title=Hilo_%28inform%C3%A1tica%29&oldid=167330898), in Spanish, which in our translation reads: “What belongs to each thread is the program counter, the execution stack and the state of the CPU (including the value of the registers).” Do they say the same thing? What does each one add?

**To pick up later:** keep together your answer from before, the quotes with their section and the comparison.

## 2. Two threads in your virtual machine (55 min)

Start the Debian virtual machine from class 3 and log in with your user.

1. Install the C compiler, if you don’t have it: `sudo apt install gcc libc6-dev`. Write down how many CPUs the virtual machine has with `nproc`.
2. Write this program with `nano threads.c`. It’s a program of our own, similar to the one in figure 26.6 of the book: two threads add into the global variable `total` and each one keeps its own count in the local variable `mine`.

   ```c
   #include <pthread.h>
   #include <stdio.h>
   #include <stdlib.h>
   #include <unistd.h>

   static volatile long total = 0;   /* global: just one, in the process's data */
   static long laps;
   static int delay;

   void *work(void *name) {
       long mine = 0;                /* local: on each thread's stack */
       for (long i = 0; i < laps; i++) {
           total = total + 1;
           mine = mine + 1;
       }
       printf("%s: &total=%p &mine=%p mine=%ld\n",
              (char *) name, (void *) &total, (void *) &mine, mine);
       sleep(delay);
       return NULL;
   }

   int main(int argc, char *argv[]) {
       laps = argc > 1 ? atol(argv[1]) : 1000000;
       delay = argc > 2 ? atoi(argv[2]) : 0;
       pthread_t a, b;
       printf("PID %d\n", getpid());
       pthread_create(&a, NULL, work, "A");
       pthread_create(&b, NULL, work, "B");
       pthread_join(a, NULL);
       pthread_join(b, NULL);
       printf("total = %ld; expected = %ld\n", total, 2 * laps);
       return 0;
   }
   ```

   The first number you give it is how many laps each thread does; the second, how many seconds each one waits before finishing. Compile it with `gcc -Wall -pthread -o threads threads.c`.
3. **Before running it**, make a table with one row per question and write down what you expect: will `&total` be the same in A and in B? And `&mine`? Will `mine` reach the number of laps in each thread? Will `total` reach the expected value? How many rows will `ps -L` show for `threads`, with what PID and what NLWP? Will the folders in `/proc/<PID>/task` have the same `maps`?
4. Run `./threads 1000000` five times and copy the outputs. If `total` always gave the expected value, run `./threads 100000000`, which takes a few seconds, five more times and copy those outputs too.
5. Now run `./threads 1000 600 &` and, while it waits, copy the output of:

   ```sh
   ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd
   grep -E '^(Name|Tgid|Pid|PPid|Threads|VmRSS)' /proc/<PID>/status
   ls /proc/<PID>/task
   ls -l /proc/<PID>/task/*/fd
   ```

   To compare the `maps` of two threads, use `diff` with the two TIDs that aren’t the PID: `diff /proc/<PID>/task/<TID1>/maps /proc/<PID>/task/<TID2>/maps`. If it prints nothing, the two files are the same.
6. Fill in your table with what you observed. For each row, mark **same as I expected**, **different** or **can’t tell from this output**, and explain. Compare with the two copies of `espera.sh` from class 4: what was different between the two processes that here is the same between the two threads.
7. **Before doing it**, write down what will happen to the three threads if you end the process with `kill <PID>`. Do it, run `ps -L` again and explain what you see.

**To pick up later:** keep the program, the outputs and the table of predictions with what you observed.

## 3. Traces with the simulator (45 min)

1. Download the simulator and the chapter’s programs. You can also do this part on your host, if it has Python 3.

   ```sh
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/threads-intro/x86.py
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/threads-intro/looping-race-nolock.s
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/threads-intro/simple-race.s
   ```

2. For each case, **first** write the trace on paper and the final value of the addresses asked for. **Then** run the same command with `-c` at the end and compare. If they don’t match, find the step where you went off track and which rule you applied wrong.
   - a. `python3 x86.py -p looping-race-nolock.s -t 2 -a bx=2 -M 2000 -R ax -i 3` and then the same with `-i 4`: two laps per thread, with two intervals.
   - b. `simple-race.s` adds 1 at address `2000 + %bx`. Run `python3 x86.py -p simple-race.s -t 2 -a bx=0,bx=0 -M 2000,2001 -i 1` and then the same with `-a bx=0,bx=1`. What changes when each thread has a different value in its `%bx`? Which variable in `threads.c` is each case like?
   - c. With random switches: `python3 x86.py -p looping-race-nolock.s -t 2 -a bx=3 -M 2000 -R ax -i 4 -r -s 1`, and the same with `-s 2`. Without `-c` the simulator shows in what order the instructions run and where the switches fall; with that, predict the final value of 2000.
3. With what you saw, write a short rule: at what moments can a thread switch fall without an addition being lost, and at which can’t it? Is it enough for the switch to fall inside the critical section for one to be lost?

**To pick up later:** keep the paper traces and the simulator outputs side by side.

## 4. Lucía’s ticket machine (35 min)

Here’s a fictional case. Lucía maintains the ticket machine at a neighborhood clinic. There are two counters and the program has one thread for each. When someone arrives, their counter’s thread does `ticket = ticket + 1` on a global variable and prints that number for them. In the simulator, with the variable at 2000, it’s `looping-race-nolock.s`: each lap is one ticket handed out. Lucía writes in her report:

“I tested it fifty times with both counters and a number was never repeated. Besides, each thread has its own registers, so one can’t overwrite the other’s work. If a ticket is ever repeated, I’ll switch it to two processes, one per counter, and that’ll fix it.”

Decide whether you’d sign the report. **Before simulating**, write down your prediction. Then gather evidence with the simulator and with what you saw in your virtual machine, and hand in your verdict on each of the three statements, the proposal you’d make and which part of the case the simulator doesn’t let you check.

**To pick up later:** keep your prediction, the outputs and the verdict before you open the solution.

> **Sources.** The sentence quoted in part 1 is from [Hilo (informática)](https://es.wikipedia.org/w/index.php?title=Hilo_%28inform%C3%A1tica%29&oldid=167330898) in Spanish, by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the translation is ours. The book, the simulator and its programs, by Remzi and Andrea Arpaci-Dusseau, we only link to (they have no open license). The `x86.py` options come from its [README](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro). `pthread_create` and `pthread_join` are explained in [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), which we only link to. The `threads.c` program and Lucía’s case are our own.
