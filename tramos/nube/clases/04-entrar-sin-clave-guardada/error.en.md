---
original: 4535af2a0d49
---
# The observatory's notes

Fictional case. An astronomy club reviewed how its programs get into the cloud and asked an assistant for a summary. The summary is written for this class. **Three of the nine statements are wrong**: some fact in the case contradicts them.

**What there is:**

> - **K1.** «fotos» (photos) runs on a virtual machine in the cloud. It uses that machine's role. Each credential is valid for six hours from when it is issued, and the machine requests another on its own.
> - **K2.** «cúpula» (dome) runs on a device on the roof. It saves a measurement every ten minutes. The device only accepts an access key.
> - **K3.** «publicar» (publish) runs on GitHub, in the repository `sitio` of the organization `club-ejemplo`, for each change in `main` and with no environment. It receives the role «web» if it meets this condition: `StringEquals`, `sub` equal to `repo:club-ejemplo/sitio:ref:refs/heads/main`. The credential is valid for one hour.
> - **K4.** The repository is from 2024 and uses the old format of `sub`. If a job uses an environment, `sub` ends with the environment's name, and not with the branch.
> - **K5.** In this cloud, a deactivated key can't be used to get in and can be activated again. A deleted one can't.

**The log of the change of key for «cúpula»**, complete:

| Day and time | What happened |
| --- | --- |
| 4 May, 9:00 | Key B is created |
| 4 May, 9:15 | Measurement saved with key A |
| 4 May, 9:20 | Key B is placed on the device |
| 4 May, 9:25 | Measurement saved with key B |
| 4 May, 9:30 | Key A is deactivated |
| 4 May, 9:35 | Measurement saved with key B. The following ones all go through, every ten minutes |
| 11 May, 10:00 | Key A is deleted |

> **Summary**
>
> 1. Whoever copies the credential «fotos» has at a given moment can use it for six hours at most.
> 2. A pull request in `sitio` doesn't receive the role «web», even if its token is properly signed and comes from that same repository.
> 3. If the club changes the organization's name, «publicar» will keep getting in, because the repository is the same.
> 4. Of the three programs, «cúpula» is the only one that still needs a long-lived key.
> 5. Between 7 and 10 May, someone with a copy of key A could save measurements.
> 6. Between 7 and 10 May, if something failed, the club could go back to key A without creating another.
> 7. The change of key didn't stop the work of «cúpula»: no measurement is missing between 9:15 and 9:35.
> 8. A job in `sitio` that runs on `main` with the environment `prueba` receives the role «web».
> 9. None of this says whether what «publicar» uploads to the page is right.

For each one you mark as wrong, write **the fact that refutes it** (K or a line of the log) and **the smallest test** that shows it: which token, which request or which line you would look at, and what you expect to see. For the others, write what supports them. You don't need to run anything.
