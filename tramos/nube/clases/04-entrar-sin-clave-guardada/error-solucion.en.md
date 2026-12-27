---
original: 2a53f3e3a221
---
# Solution: the observatory's notes

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. With another name, «publicar» is kept out.** **K3 refutes it:** the condition asks for an exact text, and that text has the organization's name in it. That the repository is the same doesn't count, because the condition doesn't look at any identifier. **Smallest test:** write the `sub` that would arrive with the new name and compare it with the one in K3. They aren't equal, so it doesn't get in. With the new format it doesn't either. **What was needed:** separating what the repository is from what the condition compares.

**5. Key A no longer worked.** **K5 and the 9:30 line of 4 May refute it:** from then on it was deactivated, and a deactivated key can't be used to get in. **Smallest test:** a request with key A on 8 May. It has to be rejected. **What was needed:** telling deactivating from deleting. It was deleted on the 11th, and stopped working on the 4th.

**8. With an environment, `sub` doesn't say the branch.** **K4 and K3 refute it:** the token carries `repo:club-ejemplo/sitio:environment:prueba`, and the condition asks for it to end in `ref:refs/heads/main`. **Smallest test:** compare those two texts. They are different, so it doesn't receive the role. **What was needed:** reading what `sub` carries, and not where the job runs.

## The ones that hold

- **1:** K1 says each credential is valid for six hours from when it is issued. The machine requests another, but the copy isn't renewed with it. It talks about a copied credential, not about someone who is still inside the machine.
- **2:** `sub` ends in `pull_request`, and the condition asks for the branch. It looks like 8, and here the conclusion is the right one.
- **4:** «fotos» uses a role and «publicar» a token. K2 says the device on the roof only accepts a key.
- **6** talks about the same days as 5. It was deactivated and not deleted, and K5 says it can be activated again.
- **7:** there are measurements at 9:15, 9:25 and 9:35, one every ten minutes. The new key was already working before the old one was deactivated.
- **9:** the case says who gets in and for how long. It doesn't say what it uploads.
