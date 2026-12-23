---
original: 43e18d101ac9
---
# The nursery's guide to permissions

Fictional case. Irupé asked an assistant for a guide to giving permissions with sudo on the nursery's machines, all with Debian 13 and the sudo configuration that comes with the system. The text was written for this class. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't have to run anything: writing the test is enough.

> **Permissions with sudo**
>
> 1. With Teo's rule, sudo asks for his own password: there's no need to give him root's.
> 2. A rule that names a program without arguments only lets it run that way, without any.
> 3. If the rule ends in `""`, the program can be run, but without adding anything to it.
> 4. `visudo -c` can answer `parsed OK` about a rule that hands over the entire machine.
> 5. With `sudoedit`, the editor runs with the person's account and works on a copy.
> 6. A script that Teo runs as root shouldn't be in a folder where Teo can write.
> 7. If Teo is in the `sudo` group and gets an exact rule added, he's limited to that rule.
> 8. When a person's rules are deleted, they also stop being able to use setuid programs.
> 9. A setuid program coming from a Debian package doesn't say if it's needed on this machine.

Whoever administers the machines will follow the guide to the letter: what you don't correct, they'll do.
