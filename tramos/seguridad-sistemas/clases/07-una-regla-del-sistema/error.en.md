---
original: 60b586d967dd
---
# The handover note

Fictional case. At a radio station, the program `/opt/emisora/grilla.py` runs as root and has an AppArmor profile in enforce. Whoever set it up left this note. It sounds sure of itself. **Three of the nine statements are wrong.**

For each one you mark, write **what refutes it** and **the smallest test** that shows it: a profile, a command and what you expect to see. For the correct ones, which rule supports them. If you have not deleted the case, you can test with the program from the practice.

> **AppArmor on this machine**
>
> 1. Even running as root, `grilla.py` cannot open a file that neither its profile nor the abstractions it includes name.
> 2. If one day it needs to read another file, it is enough for the owner to open it to every account with `chmod`.
> 3. The profile naming a file does not guarantee it can be read either: the owner also has to allow it.
> 4. To add something to it, we switch it to complain for a while. During that time, whatever has `deny` is still stopped.
> 5. When a run in complain leaves no new lines, the profile already has everything the program is going to need.
> 6. If someone starts it with `python3 /opt/emisora/grilla.py`, it runs without this profile.
> 7. A symbolic link is another path: started from a link, the program is left without a profile too.
> 8. Loading a profile for the first time does not reach a program that was already running: it has to be restarted.
> 9. Whoever logs in as root from a terminal can remove the profile. It limits the program, not that person.

The note is going to stay next to the machine: whatever you don’t correct, someone will use to decide.
