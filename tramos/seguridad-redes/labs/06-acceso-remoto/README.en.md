---
original: 39189322cbb7
---
# Remote access is not permission for everything · local practice

For class 6 of Network security and monitoring. These are three separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `tunel.py`, `organillos/`, `quesos/`, `marmol/`, `ssh/authorized_keys`, `preparar.sh` and `check.sh` | The required practice: tunnels, filters and keys written as text | On any computer with Python 3.9 or later, with no network and as a regular user |
| `ssh/salidas.txt` | What a real SSH server showed with those two lines | You read it. It comes from `ssh/ensayo.sh` |
| `laboratorio.sh` and `conectar.py` | The workshop’s tunnel, with network namespaces | Optional, only on your own Linux virtual machine, with `sudo` |

The networks, the people and the WireGuard keys are made up. `organillos/` (street organs) is the case in the practice; `quesos/` (cheeses), the one in the readings and the planted error; `marmol/` (marble), the one in part 6. The two public keys in `ssh/authorized_keys` were generated for the class and their private keys were deleted. **Don’t put them on a server.**

## With text files

```sh
bash preparar.sh                                  # sets up trabajo/ with four files, without overwriting another folder
bash check.sh paquetes                            # checks trabajo/paquetes.txt
bash check.sh filtro                              # compares trabajo/filtro.nft with organillos/permisos.txt
bash check.sh baja                                # checks that bruno is no longer in trabajo/wg0.conf or trabajo/filtro.nft
bash check.sh ssh                                 # checks the fuelles line in trabajo/authorized_keys
python3 tunel.py sale organillos 10.61.40.5       # which peer a packet leaving through wg0 goes to
python3 tunel.py entra organillos irma 10.61.99.11    # whether the tunnel accepts that source with irma’s key
python3 tunel.py probar organillos                # the list of connections, with the case’s files
```

`python3 tunel.py`, with nothing else, shows all the commands. `check.sh`, with nothing else, checks the final state: the packets, the removal and SSH. It says what isn’t met, not how to fix it, and exits with 0 only if everything is right. It’s for practising, not for proving who wrote it.

**`tunel.py` calculates, it doesn’t observe.** It follows a new connection through the tables in the files. It doesn’t know whether `nft` or `wg` accept the file, or whether the service then asks for a password.

**Which filters it understands.** A small part of the `nft` language:

- `flush ruleset`; `ip`, `ip6` and `inet` tables; `prerouting`, `input`, `forward` and `output` filter chains;
- `iif`, `iifname`, `oif` and `oifname`; `ip` and `ip6` with `saddr` and `daddr`; `tcp`, `udp` and `th` with `sport` and `dport`; `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto` and `meta nfproto`; with `!=`, `{ }` sets and ranges;
- `accept`, `drop`, `reject`, `counter`, `log` and `comment`; `limit rate` only in a rule that logs and doesn’t decide.

If something isn’t on that list, it names the line and stops. Valid forms of `nft` are left out, such as `vmap`, named sets, `define` and `jump`.

**How it checks the filter.** It takes the addresses and ports that your rules, the table and the tunnel name, and tests one example of each kind of connection they distinguish, from each peer and each interface. Each row of the table has to get through, with its response and the ICMP messages about it, and no new connection the table doesn’t ask for may get through. **It doesn’t look at `ping`:** it accepts either allowing it or not.

**How it checks the SSH line.** The `fuelles` key has to be able to ask for `piezas`, TCP 8080, and no other destination, and have `command`. It accepts it without `restrict`, with a note about the other kinds of forwarding that remain. It doesn’t look at `-R` or at the server’s configuration.

## The SSH output

`ssh/ensayo.sh` runs an `sshd` as a regular user on `127.0.30.20`, with keys it generates on the spot and deletes when it finishes, and three services that answer with their name. Everything stays on a single machine, and it only works on Linux. `ssh/salidas.txt` keeps one run: at the top it says where it came from. You don’t need to run it for the practice.

## With network namespaces

**It hasn’t been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar                       # deletes its own things, sets it up again and shows the public keys
sudo bash laboratorio.sh cargar trabajo/filtro.nft   # checks the file and loads it on the simulated router
sudo bash laboratorio.sh probar                      # tries the connections on the list that leave from a peer
sudo bash laboratorio.sh probar sin-bruno            # the same, with bruno’s no longer meant to get through
sudo bash laboratorio.sh ver                         # shows the tunnel and the filter
sudo bash laboratorio.sh borrar                      # deletes it, with the keys
```

You need `iproute2`, `nftables`, `procps`, `wireguard-tools` and `python3`, by their Debian package names. The machines are the namespaces `sr06-r1`, `sr06-servicios`, `sr06-irma`, `sr06-bruno` and `sr06-camioneta`, and nothing connects to the machine’s network. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them, along with the programs running inside.

## Maintenance

`bash probar.sh`, as a regular user and without `sudo`, checks the class’s numbers, valid answers written in several ways, invalid answers, and the commands `laboratorio.sh` would give, with a fake `ip` and `wg`. On Linux with `sshd`, it also runs `ssh/ensayo.sh`: it compares the output with `ssh/salidas.txt`, and 14 ways of writing the line with what `tunel.py` calculates. If there’s an `nft`, it asks it to check how the filters are written with `-c`, without loading them. Whatever it couldn’t test, it says so.

The `Dockerfile` is for CI: there all of that runs with Debian 13’s OpenSSH.
