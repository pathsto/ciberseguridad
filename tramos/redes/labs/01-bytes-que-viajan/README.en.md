---
original: e5f422e69f39
---
# Mark the boundaries of a frame

A program builds four frames and you say where each part ends. You need no network, accounts or special permissions: the program only writes files. It doesn’t capture traffic and doesn’t open connections.

You need Bash and Python 3.8 or later, on Linux or macOS. The virtual machine from Architecture will do. `tcpdump` is optional.

## A round

From this folder:

```sh
bash preparar.sh
```

You get a `trabajo/` folder with three files:

- `tramas.txt`: the bytes of each frame, laid out like `tcpdump -xx`. `Trama` is frame.
- `captura.pcap`: the same frames in a capture file.
- `respuestas.txt`: one row per frame, to fill in with numbers of bytes in decimal.

The columns of `respuestas.txt` are `ethernet`, `ip`, `transporte` (transport), `datos` (data), `relleno` (padding) and `datos_desde` (data starts at). The first five are lengths and have to add up to the length of the frame. The last is the position of the first byte of data, counting from 0. If a frame carries no data, write `0` and `-`.

```sh
bash check.sh
```

It says which length doesn’t match, without saying what the right one is. It compares only the numbers: you review the reason for each boundary yourself with the practice’s solution. The messages are in Spanish: `no coincide` means it doesn’t match.

For another round, rename `trabajo/` and run `bash preparar.sh` again. With a number, `bash preparar.sh 1` always builds the same one.

Don’t open `tramas.py` before you finish: the checker’s calculation is inside.

## The class capture

`clase/` keeps the nine frames you see in the readings, the practice and the planted error. They were built by `tramas.py`: they weren’t captured on a network. The addresses are reserved for examples ([IANA registry](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml) and [RFC 9542](https://www.rfc-editor.org/rfc/rfc9542.html), §2.1.4). The lengths and the checksums are computed. If you have `tcpdump`, you can read them without special permissions:

```sh
tcpdump -nn -t -e -v -r clase/captura.pcap
```

## For whoever maintains the class

`bash probar.sh` compares the lengths of 500 rounds with those that come from reading the bytes, checks the checksums, solves a round and verifies that padding counted as data is rejected. If `tcpdump` is there, it also compares the bytes it shows. It works in a temporary folder.
