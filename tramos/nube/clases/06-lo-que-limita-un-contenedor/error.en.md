---
original: 1834d685785b
---
# The notes about the subtitles

Fictional case. A film club runs «subtitulos» (subtitles) in a container. Before leaving it running, they asked an assistant for some notes on its configuration. The notes were written for this class. **Three of the nine statements are wrong.**

**The task sheet:**

> - **F1.** It reads each video in `/srv/cineclub/videos` and writes the subtitle file in `/srv/cineclub/listos`.
> - **F2.** When it finishes one, it asks Docker to restart the container «reproductor» (player), so that it shows up. It has done so since it was installed, with this same configuration, and it works.
> - **F3.** The program came from a web page. At the film club nobody has read its code.
> - **F4.** Docker is installed on the machine as it comes, and runs as root. The machine has 8 GB of memory.

**The configuration**, with all the fields the class looks at:

```json
{
  "Name": "subtitulos",
  "User": "10001:988",
  "Binds": [
    "/srv/cineclub/videos:/videos:ro",
    "/srv/cineclub/listos:/listos",
    "/var/run/docker.sock:/var/run/docker.sock:ro"
  ],
  "NetworkMode": "none",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": ["ALL"],
  "SecurityOpt": ["no-new-privileges"],
  "ReadonlyRootfs": true,
  "Tmpfs": {},
  "Memory": 536870912,
  "PidsLimit": 50
}
```

The class's check gives `socket`, and nothing else.

> **Notes on the configuration**
>
> 1. The program doesn't run as root inside the container, even though the configuration names the socket.
> 2. The system call filter is in place, even though no field says so.
> 3. The videos are mounted with `:ro`, so «subtitulos» has no way of changing them.
> 4. The socket has `:ro` too: it can see the containers, and not create or delete any.
> 5. `NetworkMode` set to `none` doesn't stop it from talking to Docker, because the socket reaches it as a mount.
> 6. With no capabilities, a flaw in the kernel is no longer any use to this program for getting out.
> 7. If it fails and keeps asking for memory, the cap prevents it from taking all of the machine's.
> 8. Removing the socket cuts F2: another way to tell «reproductor» has to be found first.
> 9. The fact that the check gives a single finding says nothing about what the program does with the videos it reads.

For each one you mark as wrong, write **the piece of data that refutes it** (a line of the task sheet, a field or an idea from the class) and **the minimum test** that would show it on a test machine. For the others, write what supports them. You don't need to run anything.
