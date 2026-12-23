---
original: 8164f74256c7
---
# The workshop’s sheet

Fictional case. Someone wrote this sheet for newcomers to the bandoneon workshop. It’s about accounts and files on a machine with Windows and UAC in its classic mode. It sounds sure of itself. **Three of the nine statements are wrong.**

For each one you mark, write **what refutes it** and **the smallest test** that shows it: a token, a short list and a request, with the result you expect. For the correct ones, which rule supports them. You can use your function.

> **Permissions on our machine**
>
> 1. If two groups enabled in your token appear in the list, one with read and the other with write, and no entry denies you anything, a program can ask for both things and open the file.
> 2. If the list denies something to one of your groups, that file is closed to you.
> 3. When no entry gives you what you ask for, you don’t get in, even if nobody wrote a denial.
> 4. When an account is renamed, its access stays: the list stores the SID.
> 5. A permission set on the file can count for more than a denial that comes from the folder, because it’s read first.
> 6. Nélida, without elevating, is like anyone who isn’t in `Administrators`: those entries don’t affect them.
> 7. Opening the editor as administrator isn’t enough to save in a file whose first entry denies writing to `Administrators`.
> 8. A file with no permission list can be opened by anyone on the machine.
> 9. With an empty list the same thing happens: if nothing denies, you can get in.

The sheet is going up on the wall: whatever you don’t correct, someone will use to decide.
