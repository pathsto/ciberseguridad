---
original: fc511d22ffb9
---
# Correct the step, not the machine

## The fix that hides the problem

Fictional case. On the second machine, 3 fails: `curl` reports a 403. The nephew looks at the permissions, types `sudo chmod 755 /srv/ferreteria /srv/ferreteria/precios`, runs 3 again and sees `listo`. “Solved,” he says.

What’s solved is **that** machine. The scripts and the sheet say the same as before. On the third one, the 403 will be back. And the second one is no longer any use for testing: now it too has something nobody wrote down, like the first.

The rule has three steps:

1. **Diagnose on the machine.** There you can look at and try whatever you need.
2. **Correct outside it**, in the place where whoever comes next will find it.
3. **Start from scratch** with the corrected version. The test counts when a whole run goes well **without touching anything by hand**.

So you don’t have to reinstall on every round, take a snapshot as soon as the installation finishes and go back to it.

## Where each correction goes

| What depended on the first one | Where it’s corrected | Example |
| --- | --- | --- |
| A missing step | In the sheet, with its command, or in a script | Creating `precios` with its permissions |
| Something that has to be there and nobody checks | In a check that runs before anything changes | That `www-data` can read the list |
| A piece of the first one’s data written as fixed | In a parameter | The machine’s name inside a path |
| An order known by heart | In the sheet, and if possible, in the check | The list goes before 3 |
| A piece of data that belongs to a person | In the sheet: the script asks for it, it doesn’t make it up | Marta’s prices |

The last row sets a limit. A script could create an empty `lista.txt` so that 3 doesn’t fail. It would exit with 0 and publish a list with no prices. That doesn’t correct the requirement: it hides it.

Class 14’s three scripts stay as they are. What the practice adds is one that goes before them, `0-requisitos.sh` (“requirements”): it looks at what the others need and none of them creates, and it changes nothing. Unlike 2, it doesn’t stop at the first thing that’s missing; it lists them all together. On a new machine there are usually several.

## When everything exits with 0

Fictional case. The third machine isn’t new: the nephew used it for something else and it has an old site, `agenda`, active on the same port. Both files say `listen 127.0.0.1:8080;`. He runs the three scripts, and all three exit with 0. 3 says `listo: 127.0.0.1:8080 entrega lista.txt` (“delivers lista.txt”). He opens the address and reads:

```text
lunes 9 h
```

That’s “Monday 9 am”: an appointment, not a price. When two sites have the same address and the same port, and neither says which name it’s for, nginx answers with the first one it read. `sites-enabled` is read in alphabetical order, and `agenda` goes before `ferreteria`. According to its source code, `nginx -t` writes a warning, `conflicting server name`, and exits with 0 all the same.

3 checks that **someone** delivers **a** `lista.txt`. It never promised more: the 0 is worth what the check looks at. To know whether it’s Marta’s list you have to compare the contents with the original. On the first machine this never showed, because there was no other site.

## Comparing two machines

With class 13’s five pictures you can compare the first machine with the second. They won’t come out the same, and there’s no reason they should. Each difference goes into one of three groups:

- **It belongs to each machine.** The name in `/etc/hostname` and the identifier in `/etc/machine-id`, which is generated during installation or on the first boot. If the latter comes out **the same**, it’s most likely a clone.
- **The first one had something extra.** A program you installed for another class. You write it down and don’t copy it.
- **It changes the result.** The site’s file, the permissions along the path, the open ports. You look for the cause.

What 2 wrote with the same port has to give the same hash, the number calculated from the contents, on both. And whatever no picture looks at hasn’t been compared: the contents of the list, for example.

## A decision for the check

Fictional case. The nephew corrects the sheet, goes back to the snapshot and starts from scratch. 0, 1 and 2 exit with 0. 3 fails with a new message. He fixes it, writes the fix down in the sheet, runs only 3 and it exits with 0. It’s eleven at night and Marta asks whether another server can now be set up by following the sheet. Write what you’d answer and what’s missing. The reading doesn’t solve it.

## To take with you

- A new machine tests whether what’s written is enough. The same one, or its clone, doesn’t.
- The code says whether it failed; the message and who wrote it say at which step. The step that fails may not be where the cause is.
- The correction goes in the script or in the sheet. Then you start from scratch, without touching anything by hand.
- A 0 is worth what the check looks at. Something answering doesn’t prove that it’s yours answering.

> **Source:** that the port’s first site answers if none matches the requested name, from [How nginx processes a request](https://nginx.org/en/docs/http/request_processing.html); the warning, from [ngx_http.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http.c), and the reading order, from the `glob` function used by [ngx_files.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/os/unix/ngx_files.c), both from nginx 1.26.3; what `/etc/hostname` and `/etc/machine-id` hold, from [hostname(5)](https://manpages.debian.org/trixie/systemd/hostname.5.en.html) and [machine-id(5)](https://manpages.debian.org/trixie/systemd/machine-id.5.en.html). All of that is only linked. The cases and the tables are our own. The two-sites case was tested with an imitator, not with nginx.
