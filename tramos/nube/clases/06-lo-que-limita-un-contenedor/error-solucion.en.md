---
original: 611a439a4e0a
---
# Solution: the notes about the subtitles

The wrong ones are **3**, **4** and **6**.

## The three wrong ones

**4. Through the socket it can give any order.** **F2 refutes it:** the program already restarts another container with this same configuration, and restarting isn't looking. `:ro` prevents changing the socket's file, and not sending a request through it. Docker makes no distinction: whoever connects can ask for everything. **Minimum test:** on a disposable machine, ask Docker through that socket to create an empty container, without launching it, and see that it appears in the list. It is section 3 of `salidas-docker.txt`. **What was needed:** asking what a request changes.

**3. There is another way to get to the videos.** The mount doesn't allow changing them, and up to there the note is right. But **the third mount and F4 refute it:** through the socket, Docker, which is root, can be asked for another container with the same folder and with write access. **Minimum test:** on the same machine, create through the socket a container with a test folder mounted without `:ro`, and see with `docker inspect` that it was left with write access. **What was needed:** reading the mounts together, and not one by one. The strongest limit is worth as much as the weakest one.

**6. The kernel is still the same one.** **The class's basic idea refutes it:** a container uses the machine's kernel. Without capabilities there are fewer ways to get to a flaw, and not none. It matters because of F3: nobody has read that code. **Minimum test:** `uname -r`, which shows the kernel's version, gives the same inside and outside. That alone doesn't prove it is the same one, but here there is no virtual machine to bring another. **What was needed:** telling “it is harder” from “it can't be done”.

## The ones that hold

- **1:** `User` starts with 10001. The 988 is the group. With the socket it can make Docker act as root outside, and inside it is still 10001.
- **2:** the filter comes in place, and `SecurityOpt` doesn't have `seccomp=unconfined`. F4 says that Docker is as it comes.
- **5** looks like 3, because both talk about two fields together. This one puts them together well: the socket doesn't go through the network.
- **7:** `Memory` is 536870912, which is 512 MB.
- **8:** F2 uses the socket. One way out is for a program on the machine to restart «reproductor» when a new file appears in `listos`.
- **9:** the check looks at how it was launched, and not at what the code does.
