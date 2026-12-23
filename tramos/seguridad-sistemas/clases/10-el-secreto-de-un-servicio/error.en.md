---
original: fd3a037a646e
---
# The note about keys

Fictional case. Rocío asked an assistant for a note for whoever sets up services at the nursery, on machines with Debian 13 and the default configuration. The note was written for this class. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run, with which account, and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Note about keys**
>
> 1. A key that goes in a program's arguments can be seen by any account on the machine while the program runs.
> 2. `SetCredential=` delivers the key as a credential, so the other accounts don't see it.
> 3. With `LoadCredential=` and a path, any account can find out which file the key is in, and that isn't enough for it to read the key.
> 4. If a key appears in an old commit and not in the latest one, whoever clones the repository with its full history receives it anyway.
> 5. With `LoadCredential=`, if you replace the key's file, the service uses the new one on its next request.
> 6. If the service works after you restart it with the new key, the previous one is no longer accepted.
> 7. A key that the program wrote in the log can be read by an account in the `systemd-journal` group, even if it can't open the key's file.
> 8. Withdrawing a key also makes the copies you didn't find stop working.
> 9. With `LoadCredential=`, root can read the key just as before.

Whoever sets up the services will follow the note to the letter: whatever you don't correct, they'll do.
