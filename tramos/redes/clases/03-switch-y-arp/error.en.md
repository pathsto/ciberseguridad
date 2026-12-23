---
original: 162e59ed2c20
---
# The studio’s notes

Fictional case. Whoever used to look after the photography studio’s network left these notes for the next person. The network is the one from part 3 of the practice: `edicion` (`192.168.30.20/24`), `impresora` (`192.168.30.30/24`), `notebook` (`192.168.30.40/24`) and `router` (`192.168.30.1/24`), joined by a switch. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a run of `red.py`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes for maintaining the network**
>
> 1. The switch builds its table from the source address of the frames it receives, not from the destination address.
> 2. A frame for an address the switch doesn’t have in its table goes out on every port except the one it came in on.
> 3. A broadcast doesn’t teach the switch where anyone is, because it isn’t addressed to any particular machine.
> 4. To send something to `198.51.100.7`, `edicion` uses ARP to ask who has `192.168.30.1`.
> 5. In the frame that carries that packet, the destination Ethernet address and IP address are both the router’s.
> 6. If `notebook` asks about `router` and the printer didn’t have `notebook` in its neighbor table, after that question it still doesn’t have it.
> 7. If on `notebook` you see an ARP question from `edicion` about the printer and don’t see the reply, you can’t tell from there whether the printer replied.
> 8. When the switch forgets the printer, `edicion` has to ask again with ARP before sending it anything.
> 9. If `notebook` moves to another port without the switch finding out and doesn’t send anything, the frames for it may keep going to the old port until the entry expires.

The next person is going to work with these notes: whatever you don’t correct, they’ll believe.
