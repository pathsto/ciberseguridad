---
original: be15184fb686
---
# The campsite handover

Fictional case. Bruno looks after a campsite’s server: a virtual machine with Debian that publishes the rates and the map. Yesterday there were several problems, and Bruno left these handover notes for the next person on duty. They’re tidy and sound sure of themselves. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it**, with the line from the outputs, and **the smallest test** that would show it: what you’d run and what you expect it to give. For the correct ones, write what supports them. You don’t need a virtual machine: the outputs are enough and, if you like, trying something similar in a temporary folder.

**Outputs prepared** for the case; they didn’t come from a machine. `pileta cerrada` means “pool closed”:

```text
$ sed -n 6p avisar.sh
echo "$1" > /srv/camping/avisos.txt || exit 1
$ ./avisar.sh "pileta cerrada"; echo "salida: $?"
./avisar.sh: line 6: /srv/camping/avisos.txt: Permission denied
salida: 1

$ df -h / /mnt/externo
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1       7.8G  7.8G     0 100% /
/dev/sdb1        30G  4.1G   25G  15% /mnt/externo
$ sudo mv /var/log/mapa-viejo.log /mnt/externo/
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1       7.8G  4.7G  3.1G  61% /

$ ls -l /srv/camping/tarifas.txt
-rw-r----- 1 root www-data 212 Nov 10 09:00 /srv/camping/tarifas.txt
$ ps -C nginx -o user,pid,cmd
USER         PID CMD
root         801 nginx: master process /usr/sbin/nginx
www-data     802 nginx: worker process
$ sudo cmp tarifas.txt /srv/camping/tarifas.txt; echo "salida: $?"
salida: 0

$ ps -L -C reservas -o pid,lwp,nlwp,cmd
    PID     LWP NLWP CMD
    640     640    2 /usr/local/bin/reservas
    640     655    2 /usr/local/bin/reservas

$ uname -r; docker exec mapa uname -r
6.12.48+deb13-amd64
6.12.48+deb13-amd64
$ docker exec mapa ps -e
    PID TTY          TIME CMD
      1 ?        00:00:02 mapa
     14 ?        00:00:00 ps

$ systemctl is-enabled nginx
enabled
```

> **Thursday’s handover**
>
> 1. `avisar.sh` couldn’t write the notice. The message carries the line number, so the script had already started: it isn’t missing its `x`.
> 2. I moved the map’s old log to `/mnt/externo` and space was freed on `/`, because it’s another disk. Taking it to another folder on `/` wouldn’t have helped.
> 3. Not everyone can read `tarifas.txt`. nginx’s worker can: it runs as `www-data`, which is the file’s group. For the same reason, it can also write to it.
> 4. `/srv/camping/tarifas.txt` has the same content as the file in my folder: `cmp` found no differences. Whether the rates are up to date is something that doesn’t tell us.
> 5. Sometimes two families get the same pitch. `reservas` runs as two processes, and each one keeps its own count of the free ones.
> 6. In the morning, saving a booking gave `No space left on device`. It was the disk and not a permission: `/` was at 100%.
> 7. The `mapa` container uses the virtual machine’s kernel, and that’s why both show the same version. Changing the image won’t update it.
> 8. Since the kernel is the same, from inside `mapa` you can see all the machine’s processes. Whoever gets in there sees `reservas` too.
> 9. nginx is enabled: when the machine is switched on, systemd will try to start it. Whether it manages to, we’ll know when we restart it.

The next person will make decisions with these notes: whatever you don’t correct, they’ll believe.
