---
original: 1957baeea8e7
---
# Two keys and a fingerprint

## The lock

Fictional case. A canal lock raises and lowers boats. A computer running Debian in the control cabin operates it, and Renata, who is in charge, gets in remotely from home. Today she gets in with a password.

**SSH** (*Secure Shell*) is the usual way to open a terminal on another computer across the network, with everything you type encrypted. The program you use to get in is the **client**, `ssh`. The one waiting for connections on the other computer is the **server**, `sshd`.

Every connection has two questions, and it pays not to mix them up:

| Question | Who answers it | With what |
| --- | --- | --- |
| Is this server the cabin, or another machine in the middle? | The server | Its own key |
| Is whoever wants to get in allowed to? | The client | A password or a key |

## Getting in with a key

An SSH key is two files created together:

- The **private** one, `renata`, stays on Renata's computer. It's used to sign.
- The **public** one, `renata.pub`, is copied to the server. It's used to check a signature, and it can't be used to get in.

The server keeps the public keys it accepts in a file, **`authorized_keys`**, one per line. When getting in, the client signs a piece of data from that connection with the private key, and the server checks it with the public one. The private key doesn't travel.

With a password it's different: you have to send it to the server. If there's an impostor at the other end, they receive it. It can also be tried from anywhere, over and over, until someone gets it right.

Whoever copies the private key file gets in as Renata. That's why it's kept with a **passphrase** that encrypts it: the file alone isn't enough. The server doesn't know the passphrase, and it doesn't travel. It isn't a permanent solution either: if someone took the file, that key has to be withdrawn from the server and another one created.

## The server introduces itself too

The first time Renata connects, `ssh` doesn't know whether the cabin is at the other end. It shows the **fingerprint** of the server's key, which is a hash of its public part, and asks:

```text
The authenticity of host '[127.0.0.1]:2222 ([127.0.0.1]:2222)' can't be established.
ECDSA key fingerprint is SHA256:qxcTUHfA/0YhzMfmIpSlCYu0t2v4iJHD/9IiZitlmpg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

Answering `yes` without looking means accepting anyone. The fingerprint has to arrive **by another route**: Renata read it on the cabin's screen the day she installed it. If she pastes that fingerprint instead of typing `yes`, `ssh` compares it and only carries on if it's the same.

Afterwards, `ssh` saves that key in a file, **`known_hosts`**, and doesn't ask again. If one day the server shows another key, it warns and stops.

## A worked case

Renata connects from a new computer. The fingerprint `ssh` shows starts with `SHA256:mBUt`. The one she has written down starts with `SHA256:HvK7`.

1. **What is known?** That this server doesn't have the key she wrote down.
2. **What isn't known?** Why. There may be someone in the middle, or the cabin may have been reinstalled, or there may be another machine at that address.
3. **What does she do?** She doesn't carry on. She calls the cabin and asks them to read the fingerprint on the screen. If it's the new one, she accepts it. The message being a common one doesn't count as proof.

## Which type of key

If you don't choose, Debian 13's `ssh-keygen` creates an Ed25519 key. On this path we use **ECDSA P-384**, and you have to ask for it. It's **for now**, and the reason has two parts:

- **Agreeing the connection's encryption.** Whoever saves today what goes over the network could decrypt it the day a large quantum computer exists. Debian 13 already takes care of that: it uses `mlkem768x25519-sha256`, a **hybrid** method, which combines a post-quantum one with a classical one. You don't have to choose anything.
- **Signing, to show who you are.** A signature is checked on the spot, so there's nothing to save for later. The method has to be changed before that computer exists. The SSH in Debian 13 doesn't come with any post-quantum signature yet.

**P-384 isn't post-quantum**: it will have to be replaced with an ML-DSA signature. The newest versions of OpenSSH already have it, and Debian 13 is still on 10.0, which doesn't. NIST, the United States standards body, set a deadline in October 2026: it deprecates signatures of this type after 2030 and disallows them in its standards after 2035. On 3 December it asked for the change to be sped up and announced stricter dates. At the time of writing this class, 23 December, we haven't found them published.

Before the check, cover the table and say from memory which two things are checked in a connection, and with whose key.

> **Source:** what the key pair, the passphrase and `authorized_keys` are for, and what to do if the private key is copied, adapted from §9.2.1 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.remote-login.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: summary, another type of key and our own case. How the server's key is checked, from “Verifying host keys” in [ssh(1)](https://manpages.debian.org/trixie/openssh-client/ssh.1.en.html); the default type, from [ssh-keygen(1)](https://manpages.debian.org/trixie/openssh-client/ssh-keygen.1.en.html). The difference between agreeing a key and signing, from [OpenSSH: Post-Quantum Cryptography](https://www.openssh.com/pq.html), and since when it signs with ML-DSA, from its [release notes](https://www.openssh.com/releasenotes.html) for 10.4 and 10.6. All four are only linked. The deadline, from §4.1.1 and table 2 of NIST's [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), and the request to speed up, from its [statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): both are in the public domain in the United States. The question from `ssh` is from a run of the lab with Debian 13, on 23 December 2026. The case and the tables are our own.
