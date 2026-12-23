---
original: 157e01dc4d9f
---
# The guide for small services

Fictional case. Irupé asked an assistant for a guide to the in-house services on the nursery's machines, all with Debian 13 and the default configuration. The guide was written for this class. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write down **the evidence that refutes it** and **the minimum test** that shows it: what you'd run and what you expect to see. For the correct ones, write down what supports them. There's no need to run anything: writing the test is enough.

> **Guide for small services**
>
> 1. `systemctl disable` takes a service out of startup; if it's running, it goes on running until someone stops it or the machine is switched off.
> 2. For a service that isn't root, `CapabilityBoundingSet=CAP_NET_BIND_SERVICE` is enough to open port 80.
> 3. A service that listens on port 8080 can have an empty ceiling on capabilities.
> 4. With `PrivateTmp=yes`, the service can write in `/tmp`, and other programs don't see there what it wrote.
> 5. Two unit files can have the same score in `systemd-analyze security` and leave different folders within reach.
> 6. If `systemctl restart` finishes without showing an error, the service started fine with the new unit file.
> 7. If the probe can't write in a folder, it can't read what's inside either.
> 8. If you put a hyphen in front of a path in `InaccessiblePaths=` and misspell it, the service starts anyway and the folder isn't hidden.
> 9. Moving a service from root to an account of its own doesn't stop it from reading a file that's open to every account.

Whoever configures the services will follow the guide to the letter: whatever you don't correct, they'll do.
