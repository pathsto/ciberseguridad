---
original: e26a71270fc6
---
# Solution: the guide for small services

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. A ceiling doesn't give permission.** `CapabilityBoundingSet=` says which capabilities the service could come to have. It doesn't hand any over. **Evidence and minimum test:** a unit file with `User=` and that line alone: the log shows `Permission denied` on opening port 80. **What was needed:** `AmbientCapabilities=CAP_NET_BIND_SERVICE`, which gives it. The ceiling is added as well, so it has no others.

**6. `restart` can come back before the program fails.** With the default type of service, systemd considers it started as soon as it launches the process. **Evidence and minimum test:** step 1 of the practice: `restart` showed nothing and the service didn't answer. You see it with `systemctl status` and with a request. **What was needed:** to look at whether it's running and send it a request. And for the new unit file to apply, `daemon-reload` first.

**7. Writing and reading are stopped separately.** With `ProtectSystem=strict`, the folder can't be changed and can be read. **Evidence and minimum test:** the probe from step 6: `escribir-comun` gives `no` and `leer-pagos`, `sí`, with the whole tree read-only. Or, in the same folder: `escribir-etc` gives `no` and `leer-passwd`, `sí`. **What was needed:** one test for each thing, and hiding with `InaccessiblePaths=` what it has no business reading.

## The correct ones that look like them

- **1** is correct: `disable` changes what happens on startup, not what's running now. It's the second row of the table in part 2.
- **3** is correct and goes with 2: 8080 isn't below 1024, and with nothing to give, the ceiling can be “none”.
- **4** is correct: it writes in a `/tmp` of its own. Other programs see theirs.
- **5** is correct: it's output F. The score reads the configuration and doesn't know which folder matters.
- **8** is correct: the hyphen makes systemd skip a path that doesn't exist. It's output D.
- **9** is correct: an account of its own takes away root's powers. What's open to everyone is still open to this one.

Shortcuts don't work here: the wrong ones aren't the longest, two talk about commands or directives that also appear in correct statements, and 6 has nothing like it.
