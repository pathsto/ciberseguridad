---
original: 4a1c324cedd6
---
# Someone else’s submission for this same phase

**Help allowed:** no help.

Fictional case. Somebody defended a copy of the website of a toy library, which lends board games. This is **everything that is known**, and it’s true:

1. The phase asked for six checked defences, from four or more groups. Checked means that its test was seen failing for the expected reason before the change, and passing afterwards.
2. This table was submitted. In row B, 409 means “that request is already approved”: the test used request 7, which the staff had approved the day before.

   | Row | Group | Before the change | After |
   | --- | --- | --- | --- |
   | A. A member doesn’t see another’s record | Accounts and permissions | `200 != 403` | Passes |
   | B. Approving a request is for staff | Accounts and permissions | `409 != 403` | Passes |
   | C. A surname with an apostrophe can be searched for | Web application | `500 != 200` | Passes |
   | D. A comment is shown as text | Web application | The comment’s `<b>` arrived as a tag | Passes |
   | E. The backup has the latest data | Database and backups | `0 != 1`: the new request was missing | Passes |
   | F. The website’s old key doesn’t work | Secrets and encryption | `200 != 303`: the old one opened the website | Passes |

3. The nine normal-use tasks were run after the last change, and they passed. None of them uses the treasurer’s account.
4. One of the changes was to deny every action that isn’t in the list of permissions. Nobody signed in with the treasurer’s account afterwards, or looked at whether “see the balance” is in the list.
5. The old key is in the first commit. The new one is in a file Git never tracked, and it doesn’t appear in any commit.
6. On 12 June, with the website open, a backup was made. It was restored into an empty folder and compared row by row with the database as it was at that moment: it matched. It’s the only backup that was restored.

The submission says this. **Three of the nine sentences are wrong:** they contradict what is known, or treat as checked something nobody checked.

> **Summary of the phase**
>
> 1. Row A shows that, before the change, a member’s account opened another member’s record.
> 2. The treasurer still sees the balance, because all of normal use passed after the changes.
> 3. The website’s old key can be read in the Git history, and it no longer opens anything.
> 4. There are six checked defences, from four different groups.
> 5. The website’s new key isn’t saved in Git, either in the last commit or in the earlier ones.
> 6. The 12 June backup had the same rows as the database at that moment, even though the website was open.
> 7. After the last change, the nine normal-use tasks still worked.
> 8. In row D, the test failed before the change for the reason that was being looked for.
> 9. The 12 June backup is enough to confirm that the July ones will come out complete.

For each one, decide whether it’s right. If it’s wrong, write **the fact that refutes it or that is missing**, **the smallest test** that would settle it, and correct it with the smallest possible change. If it’s right, note which facts support it.
