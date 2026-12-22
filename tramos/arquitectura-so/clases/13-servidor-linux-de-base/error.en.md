---
original: 6d648d3421bf
---
# The change log guide

Fictional case. The nephew left Marta this guide so someone else can maintain the hardware store’s server, a Debian 13 with nginx installed from the packages. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: a command, what you expect it to give and, if you have the virtual machine, what it gave. For the correct ones, write what supports them.

> **Guide to maintaining the server**
>
> 1. If `paquetes.txt` is the same before and after, that doesn’t prove nobody touched the configuration: changing a line in `nginx.conf` doesn’t add or remove packages.
> 2. If `etc-contenido.txt` is the same, that doesn’t prove everything in `/etc` is as before either: a `chmod` doesn’t change a file’s hash.
> 3. To retire the server, `sudo apt remove nginx` is enough: what came in with a single command goes out with a single command, and the machine is left as it was.
> 4. If `sudo nginx -t` says “test is successful,” the requests that arrive from that moment on are already answered with the new configuration.
> 5. If a `reload` fails because the file has an error, the site can still be seen, but it has to be fixed before the machine is rebooted.
> 6. nginx can deliver any file in `/srv`, whatever permissions that file has, because the main process it starts with runs as root.
> 7. After `sudo systemctl disable nginx` the site can still be seen: `disable` changes what happens at boot, not what’s running.
> 8. A script of your own goes in `/usr/local/bin` and not in `/usr/bin`: there, no Debian package will overwrite it on upgrade.
> 9. Restoring a snapshot takes the machine back to the saved state, but it also deletes the change log if it was kept only inside.

Marta is going to give this guide to whoever she hires: whatever you don’t correct, they’ll believe.
