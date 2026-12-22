---
original: aaa298bdf163
---
# Solution: the change log guide

The wrong ones are **3**, **4** and **6**. The tests here are deductions from the documentation and the packages: they weren’t run on a virtual machine.

## The three wrong ones

**3. `apt remove nginx` doesn’t leave the machine as it was.** `remove` takes out the package’s files and leaves its configuration. Also, the installation command brought two packages, and this one names one: `nginx-common`, with all of `/etc/nginx`, is still installed. **Evidence:** the comparison of pictures in reading 1, with two lines in `paquetes.txt`. **Minimal test:** `apt-get -s remove nginx` shows what it would do without doing it; you expect to see `nginx` in the list of what’s removed and `nginx-common`, at most, among what’s “no longer required.” **What you needed to notice:** going from “one command” to “what changed.” That it was installed with one command doesn’t say how many things came in.

**4. `nginx -t` doesn’t load anything.** It reads the files, says whether it understands them and ends. The service that handles the requests is another process and carries on with what it read when it started or at the last `reload`. **Evidence:** in part 3, after a successful `-t` and before the `reload`, 8080 didn’t accept connections and 80 kept answering. **Minimal test:** change the port in the file, run `sudo nginx -t` and request the page on both ports: the old one answers. **What you needed:** to separate written from loaded.

**6. Permissions do count.** It’s true that the main process runs as root. But the requests are handled by the workers, which run as `www-data`, and the worker is the one that opens the file. **Evidence:** the line `user www-data;` in `/etc/nginx/nginx.conf`. **Minimal test:** `ps -o user,args -C nginx` shows both accounts, and `sudo -u www-data cat /srv/ferreteria/sueldos.txt` gives `Permission denied` (from a root terminal without `sudo`, `runuser -u www-data -- cat /srv/ferreteria/sueldos.txt`). **What you needed:** to ask which process does the operation, not which one is the most powerful. The fact is true; the conclusion isn’t.

## The correct ones that look like them

- **1 and 2** are both correct, even though they form a pair. Each says what one picture doesn’t see: the package one doesn’t see the configuration, and the contents one doesn’t see permissions. Neither promises the opposite.
- **5** is correct and looks like 4, but it separates the states properly: what’s loaded keeps running, what’s written is broken and the boot will read what’s written.
- **7** is correct for the same reason: `enable` and `disable` change the boot; `start` and `stop`, what’s running now. It says the site “can still be seen,” and that’s so as long as nobody stops the service.
- **8** is correct: `/usr/bin` belongs to the packages and `/usr/local` is reserved for what’s installed by hand. It doesn’t have 3’s defect, because it doesn’t promise that the script is recorded in any change log.
- **9** is correct: a snapshot brings back the complete state, and what was written afterwards is lost. That’s the difference from 3: going back to the saved state does leave the machine as it was, at the cost of losing everything after it.

Shortcuts don’t work here: the first pair is two correct ones, 6 has no partner, and the wrong ones are neither the longest nor the shortest.
