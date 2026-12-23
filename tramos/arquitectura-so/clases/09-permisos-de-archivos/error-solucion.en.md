---
original: 7137cdcc792e
---
# The three wrong statements

The wrong ones are 3, 4 and 7.

**3. “Tomás can remove `stock.txt`: whoever can write a file can remove it.”** Writing changes the file’s bytes; removing takes an entry out of the folder that contains it, as `unlinkat` does. The folder decides it: in `/srv/ferreteria` Tomás gets the group’s class, `r-x`, without `w`. To notice it, you had to look at the `ls -ld /srv/ferreteria` line, not the `stock.txt` one. **What I would sign:** “Tomás can add lines to `stock.txt`, but not remove it, because the group doesn’t have `w` on `/srv/ferreteria`.” Minimal test: `sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/stock.txt`; our own test gave `-1 EACCES (Permission denied)`.

**4. “Marta can still add lines to `stock.txt`, because she’s also in the group.”** The kernel picks a single class and starts with the owner’s: Marta is the owner, so `r--` is used and the group isn’t looked at. The classes don’t add up, and the most generous one isn’t picked. To notice it, you had to follow the rule in order and not stop at “Marta is in the group.” **What I would sign:** “Marta can’t add lines to `stock.txt` while she has `r--` as the owner, even though the group has `rw-`.” Minimal test: `sudo -u marta bash -c "echo 'arandelas 90' >> /srv/ferreteria/stock.txt"`; our own test gave `Permission denied`, and the same line as Tomás worked.

**7. “Marta can hand `stock.txt` to Tomás with `chown`, without `sudo`.”** According to chown(2), only a privileged process (on Linux, one with the `CAP_CHOWN` capability) changes a file’s owner; the owner can only change the group, and only to one of her own. **What I would sign:** “To hand `stock.txt` to Tomás you need root: `sudo chown tomas /srv/ferreteria/stock.txt`.” Minimal test: `sudo -u marta chown tomas /srv/ferreteria/stock.txt`; our own test gave `chown: changing ownership of '/srv/ferreteria/stock.txt': Operation not permitted`.

**The correct ones that look like mistakes.**
- Statement 5 is about removing, like 3, and it’s right: in `pedidos` the group has `rwx`, so Tomás can take out the `proveedor.txt` entry even though the file, whose group is `marta`, gives him `---`. The difference from 3 is the folder, not the file.
- Statement 9 is about the same `-r--rw-r--` as 4 and it’s right: `chmod` doesn’t require `w` on the file, it requires being the owner (chmod(2), “Errors”). Marta can’t write the file, but she can change its permissions.
- Statements 6 and 8 are about root and both are right. Root bypasses the read and write checks, but to execute it needs some class to have `x`; `cierre.sh` is `-rw-r-----`. In our own test, root read `sueldos.txt` and `./cierre.sh` gave it “Permission denied” (with `bash cierre.sh` it does run, because there `bash` only reads the file).
- Statements 1 and 2 apply the single-class rule: Lucía goes through `/srv/ferreteria` with `--x` without being able to list it, and Tomás gets the group’s `---` on `sueldos.txt`.

> **Source:** that a single class is picked, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), “Permissions,” and what root can do, from the same page, “Bypassing permission checks: superuser and capabilities”; that removing requires writing to the folder, from [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), “Errors”; who changes the owner and the group, from [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), “Description”; who changes the permissions, from [chmod(2)](https://man7.org/linux/man-pages/man2/chmod.2.html), “Errors.” The man pages are only linked and summarized in our own words. The outputs are from our own tests and the explanation is our own.
