---
original: 381a4621cc6c
---
# Written, loaded and at boot

## Three answers to “is it done?”

When you change a configuration file, the service doesn’t find out. nginx reads it when it starts and keeps what it read, until it’s asked to read it again or it’s restarted. That’s why, on a server, “it’s done” can mean three things:

| State | Where it is | How you look at it |
| --- | --- | --- |
| **Written** | In the file, on disk | `cat`, the hash, `sudo nginx -t` |
| **Loaded** | In the process that’s running | Ask it for something: `curl -i http://127.0.0.1:8080/lista.txt` |
| **At boot** | What will happen the next time it’s turned on | `systemctl is-enabled nginx`, and a real reboot |

The three may not match, and looking at one doesn’t answer for the others.

## From written to loaded

```sh
sudo nginx -t
sudo systemctl reload nginx
curl -i http://127.0.0.1:8080/lista.txt
```

- **`nginx -t`** reads the files and says whether it understands them. It doesn’t touch the service that’s running: after a successful `-t`, nginx keeps answering with the old configuration.
- **`systemctl reload`** asks the service to read its configuration again. If it’s valid, nginx starts new workers with it and lets the old ones finish what they were handling. If it isn’t valid, it **carries on with the previous one**.
- **`curl -i`** makes a request and shows the answer with its code. It’s the only one of the three that looks at what’s loaded.

The fact that a failed reload doesn’t cut the service off is an advantage and also a trap. The broken file stays on disk and nobody notices, because everything keeps answering. The next time the machine is turned on there’s no previous configuration to hold on to: nginx reads the broken file and doesn’t start. The failure shows up days after the change that caused it.

A `reload` without errors isn’t enough either: if the new port is taken, nginx carries on with the previous configuration and the warning is left in `error.log`.

## Running and enabled

systemd keeps two things separately:

- whether the service **is running now**: `systemctl is-active nginx`; you change it with `start` and `stop`;
- whether it **will start on its own** with the machine: `systemctl is-enabled nginx`; you change it with `enable` and `disable`.

`disable` doesn’t stop a service that’s running, and `enable` doesn’t start a stopped one. A server can answer perfectly today and not come back after a power cut.

## The check that counts

Rebooting the machine tests all three together: it forces everything to be read from disk, with whatever is enabled and without anything you started by hand. On your own virtual machine it costs a minute. On a server other people are using, you don’t reboot to test without agreeing on it first.

Even so, the test has a limit. It shows that today, with what’s on disk, the server comes back. It doesn’t show that someone can reach the same result from a new installation by following your change log.

## To decide without help

Fictional case. The nephew sends you these four outputs from the hardware store’s server, taken one right after the other, and says: “everything’s in order, you can go home.”

```text
$ grep listen /etc/nginx/sites-available/ferreteria
    listen 127.0.0.1:9090;
$ curl -i http://127.0.0.1:8080/lista.txt
HTTP/1.1 200 OK
(trimmed)
$ systemctl is-active nginx
active
$ systemctl is-enabled nginx
disabled
```

(Sample listing, made up for the case.) Before the check, write down what happens if the machine is turned off and on again, and what you’d do before leaving. The reading doesn’t solve it.

## To take with you

- One command can make several changes. The change log records the ones shown by the comparison with the picture from before, not the ones you meant to make.
- Each picture sees only one kind of change. “No differences” in one says nothing about the others.
- `/usr` belongs to the packages; your configuration goes in `/etc`, your programs in `/usr/local` and the data you serve in `/srv`.
- Written, loaded and at boot are three states. You check them separately, and a reboot tests them together.
- A picture speaks for the moment it was taken. If some time has passed, take it again before you conclude.

> **Source:** that changes aren’t applied until a reload or a restart, and that nginx goes back to the previous configuration if the new one fails, from [Beginner’s Guide](https://nginx.org/en/docs/beginners_guide.html) and [Controlling nginx](https://nginx.org/en/docs/control.html), by nginx. That Debian checks the configuration before starting the service, from the package’s [nginx.service](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx-common.nginx.service/) file. `reload`, `enable`, `disable`, `is-active` and `is-enabled`, from [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html). That a taken port doesn’t make the `reload` fail, from [nginx 1.26.3’s source code](https://github.com/nginx/nginx/blob/release-1.26.3/src/core/ngx_connection.c). All of that is only linked. The case and the table of states are our own.
