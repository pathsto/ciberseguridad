---
original: a7486dcd743b
---
# Losses, waits and pace · local practice

For class 9 of Data networks. These are three separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `ritmo.py`, `preparar.sh` and `check.sh` | The required practice: a simulated TCP transfer, with an invented clock | On any computer with Python 3.9 or later, with no network and as your regular user |
| `transferir.py` | A real transfer between two programs | On `127.0.0.1` or inside the lab |
| `laboratorio.sh` | Three machines in a row, with delay or with loss | Only on your own Linux virtual machine, with `sudo` |

## The simulator

```sh
python3 ritmo.py rto 100 180 110             # the calculations in RFC 6298, in ms
python3 ritmo.py seguir 6 rtt=40 pierde=3    # one transfer, line by line
python3 ritmo.py medir 2000 perdida=2 semillas=100
bash preparar.sh     # sets up a random round in trabajo/, without overwriting another
bash check.sh        # reviews trabajo/respuestas.txt; exits with 0 if all seven are right
```

Write your prediction before running each command. The options are in the help: `python3 ritmo.py`. The meaning of the program’s Spanish output is in the practice.

**The program calculates, it doesn’t observe.** It doesn’t open connections or look at your computer’s network. With the same seed it always gives the same result. It applies slow start, the repair by three duplicate ACKs and the timeout from RFCs [5681](https://www.rfc-editor.org/rfc/rfc5681.html), [6582](https://www.rfc-editor.org/rfc/rfc6582.html) and [6298](https://www.rfc-editor.org/rfc/rfc6298.html), and simplifies all of this:

- The round trip is always the same and the link has no speed limit: sending one segment or a thousand takes the same.
- Only segments with data are lost, each one by draw and unrelated to the others. No acknowledgments or opening messages are lost, and nothing arrives out of order.
- The receiver acknowledges each segment at once and always announces the same window.
- When it reduces the window it counts everything in flight, including what RFC 5681 says to leave out: the new segments sent on the first and second duplicate.
- It counts segments, not bytes. It has no SACK, nor Linux’s detection by time or its congestion control (CUBIC). It resends after three duplicates or when the timeout expires; Linux may do so earlier. `minimo=linux` changes only the timeout’s floor.

The times are for comparing one case with another, not for predicting those of a network. In the round, the answers are accepted in English or in Spanish (`timeout`, `repetidas`, `receptor`, `nada`), with decimals with a comma or a point and a difference of up to 1 ms in the times. The segment number has to be exact. `check.sh` reads the answer from the round itself: it’s for practicing, not for proving who answered.

## A real transfer

In two terminals:

```sh
python3 transferir.py recibir 127.0.0.1 20009        # receive
python3 transferir.py enviar 127.0.0.1 20009 2000    # send
```

You close it with Ctrl+C. On Linux it also shows the RTO, the SRTT, the congestion window and how many segments were resent, according to the kernel. Inside your machine there’s hardly any delay or loss.

## With network namespaces

**It has not been run on a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar     # can be repeated: deletes its own and sets it up again
sudo bash laboratorio.sh demora    # round trip of about 220 ms
sudo bash laboratorio.sh perdida   # r1 discards 2 out of every 100 towards videoteca
sudo bash laboratorio.sh normal    # round trip of about 20 ms, without loss
sudo bash laboratorio.sh ver       # addresses, and what r1 discarded
sudo bash laboratorio.sh borrar    # deletes it
```

It needs `iproute2`, `ethtool`, `procps`, `tcpdump` and `python3`, the package names in Debian. Installing them may need the internet once. The `netem` seed asks for Linux 6.6 or later: Debian 13 has it. The machines are the namespaces `rd9-cabina`, `rd9-r1` and `rd9-videoteca`, and nothing connects to the machine’s network. If you already use any of those names for something else, don’t run it: `armar` and `borrar` delete them. Read the script before giving it `sudo`.

The script turns off `tso`, `gso` and `gro`, which join several segments into one large one. If they stay on, the capture can show segments of more than 1500 bytes and each discard takes several with it.

## Maintenance

`bash probar.sh`, as a regular user, checks the calculations, the numbers the class cites, 1500 random transfers against the rules, twenty-five rounds solved another way and two transfers on `127.0.0.1`. For `laboratorio.sh` it only looks, with fake commands, at whether it names those three namespaces and can be repeated. In the CI the real network can’t be set up: that user has no permission to create interfaces.
