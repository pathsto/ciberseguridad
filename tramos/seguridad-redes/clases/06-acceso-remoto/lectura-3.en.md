---
original: 706563ffea50
---
# One connection inside another

## The chamber technician

Fictional case. The technician who maintains the dairy’s chambers doesn’t use the tunnel. They come in over **SSH**, which is used to administer a machine remotely, to a server called `puente` (bridge). The router opens a single path for them from the internet: to `puente`, TCP 22.

They need to look at `camaras`, TCP 8080, which isn’t open to the internet. SSH solves this with **port forwarding**: it carries another connection inside its own. On their computer, the technician runs:

```sh
ssh -N -L 127.0.0.1:18080:10.34.30.12:8080 visitas@203.0.113.34
```

- `visitas@203.0.113.34` is the account (`visitas`, visitors) and the address where `puente` is reached. It’s the router’s, which passes on to `puente` whatever arrives at port 22.
- `-N` asks it not to run anything on `puente`: only forward.
- `-L` has four parts. The first two say where **their** computer listens: on `127.0.0.1`, which is itself, port 18080. The other two, where **`puente`** connects when someone uses that port: `10.34.30.12`, 8080.

Then they open `http://127.0.0.1:18080` and see the `camaras` dashboard.

## Worked example: who sees what

There are two connections, and each one starts on a different machine:

| Connection | Opened by | Does it cross the router? | What the router sees |
| --- | --- | --- | --- |
| to `puente`, TCP 22 | the technician’s computer | yes | source, destination, port and how much is sent. What’s inside is encrypted |
| to `camaras`, TCP 8080 | `puente` | no: both are in `servicios` | nothing |

To `camaras`, the one connecting is `puente`. To the router, there was one allowed connection to port 22. Neither of them saw the technician enter `camaras`, and both are telling the truth.

Now change one part of the command: `10.34.30.11:8443`, which is `recetas`. The first connection is identical, and the router can’t tell them apart. A stricter rule in `forward` doesn’t help either, because the second one doesn’t go through there. The limit has to be on `puente`, which is what receives the request and understands it, in an outbound filter on that same machine, or in each service.

## The line that decides

On `puente`, the `visitas` account has a file, `authorized_keys`. Each line is a public key that is accepted. In front of it there can be **options**, separated by commas and without spaces, which apply only to that key. The technician’s:

```text
restrict,port-forwarding,permitopen="10.34.30.12:8080",command="/usr/bin/false" ecdsa-sha2-nistp384 AAAA… tecnico
```

| Option | What it does | What it **doesn’t** do |
| --- | --- | --- |
| `restrict` | closes port forwarding, the terminal and other kinds of forwarding | doesn’t prevent running a command |
| `port-forwarding` | reopens the port forwarding that `restrict` closed | doesn’t say where to: on its own, any destination will do |
| `permitopen="host:port"` | lets `-L` forward only to that destination | doesn’t reopen what `restrict` closed |
| `command="…"` | whatever is asked for, that program is what runs | doesn’t touch port forwarding, which runs nothing |

`/usr/bin/false` is a program that ends without doing anything: that way the key is good for forwarding and nothing else.

They’re read in order, and between two that contradict each other the last one counts: that’s why `port-forwarding` goes **after** `restrict`. A line with no options lets you open a terminal and forward to any destination `puente` can reach, unless the server’s configuration forbids it.

`ecdsa-sha2-nistp384` gives the type of key: it uses the P-384 curve. It’s enough **for now**. It isn’t post-quantum: a large enough quantum computer, which doesn’t exist today, could work out the private key from the public one. Limiting the line doesn’t change that.

## What’s still open

`permitopen` limits **one** request: “`puente`, connect to such a place”. Other paths remain:

- **`-R`, the other way round.** It asks `puente` to **listen** on a port and send whatever arrives to the technician’s computer. `port-forwarding` allows that too. If nobody needs it, in the server’s configuration, `/etc/ssh/sshd_config`, you put `AllowTcpForwarding local`, which leaves only `-L`.
- **Running programs.** Someone who can run whatever they like on `puente` can bring their own program that forwards. That’s why `command` is needed too: the manual warns that closing port forwarding doesn’t improve security if the person still has a terminal.
- **The allowed service.** Inside `camaras`, the technician can do whatever `camaras` lets them.

## Decide without help

A neighbour of the dairy, a goat farm, has a server like that one. Whoever looks after it says: “The vet comes in over SSH and forwards a port, only to see the medical records. I opened just port 22 on one machine for them and, so that they can’t run anything, I added `command`. It couldn’t be more limited”.

What can the vet reach? What would you add to their line, and which test should fail afterwards? Write it down before the check.

## To take with you

- **The key says who it is.** What it reaches is decided by something else, and someone has to write it.
- **The limit goes where the other person can’t change it** and where what you want to limit can be seen: for the tunnel, the router’s filter; for port forwarding, the SSH server.
- **A removal is done when the key is neither in what’s running nor in the file,** and the others can still get in.
- **The router not having seen it doesn’t prove it didn’t happen.**

> **Source:** `-L`, `-N` and `-R`, from [ssh(1)](https://manpages.debian.org/trixie/openssh-client/ssh.1.en.html). The options on each line, from “AUTHORIZED_KEYS FILE FORMAT”, in [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). `AllowTcpForwarding` and the warning about someone who still has a terminal, from [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). That port forwarding can bypass what a firewall decides, from §9.5.2 of [RFC 4251](https://www.rfc-editor.org/rfc/rfc4251.html#section-9.5.2). All four are only linked. That a remote access server should only be able to start connections to the machines and services authorised for it, from §3.2.1 of NIST’s [SP 800-46 Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-46r2.pdf), in the public domain. In Spanish, with a drawing: §9.2 of [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.remote-login.html), by Raphaël Hertzog and Roland Mas, CC BY-SA 3.0. The case is our own, and the command in this reading **was not run**: the trial with a real server is in the practice.
