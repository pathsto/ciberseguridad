---
original: dca4d057a79d
---
# Both sides come to an agreement

## A socket that does have another end

Two reminders from class 7. A **socket** is an object the kernel keeps, through which a program sends and receives; an address and a port say which socket each message goes to. With UDP, nobody tells you that something arrived, or is missing, or came twice.

TCP (Transmission Control Protocol) adds that bookkeeping. To do it, the two kernels have to remember something about each other. What they remember, between two pairs of address and port, is a **connection**. It isn’t a cable or a reserved path: the routers in between don’t need to know it exists.

## Every byte has a number

TCP numbers the **bytes**, not the messages. Each packet carries a **segment**: a TCP header and, sometimes, data. Three things in that header matter today:

- **Sequence Number** (`seq`): the number of the first byte this segment carries.
- **Acknowledgment Number** (`ack`): the number of the **next** byte its sender expects. Saying `ack 1010` means “I have everything up to 1009”.
- **The flags**, one-bit signals. `SYN`: I want to start. `ACK`: the `ack` field is valid. `FIN`: I won’t send any more. `RST`: this is no good, it ends here.

There are two independent counts, one in each direction. One side’s numbers have nothing to do with the other’s.

## A worked example: the radio

Fictional case. At a community radio, the **studio**’s program asks the record **library**’s whether a record is available. The studio chooses to start at 1000 and the library, at 5000.

| n | From | Type | `seq` | `ack` | Data |
| --- | --- | --- | --- | --- | --- |
| 1 | studio | SYN | 1000 | - | 0 |
| 2 | library | SYN+ACK | 5000 | 1001 | 0 |
| 3 | studio | ACK | 1001 | 5001 | 0 |
| 4 | studio | data: `disco 312` | 1001 | 5001 | 9 |
| 5 | library | ACK | 5001 | 1010 | 0 |
| 6 | library | data: `disponible` | 5001 | 1010 | 10 |
| 7 | studio | ACK | 1010 | 5011 | 0 |

The first three are the opening, the three-way handshake:

1. **SYN.** The studio says “my count starts at 1000”. There’s nothing to acknowledge yet: it’s the only segment without an `ack`.
2. **SYN+ACK.** The library acknowledges and says where its own count starts. It answers 1001, not 1000, because **the SYN takes up a number**, even though it carries no data. That way it can be acknowledged as if it were a byte.
3. **ACK.** The studio acknowledges the library’s SYN. This segment takes up no number: that’s why number 4 says `seq 1001` again.

After that, the count is just adding. Number 4 carries 9 bytes, 1001 to 1009, and the library expects 1010. To check it: 1000 + 1 for the SYN + 9 of data = 1010.

The initial numbers don’t start at zero. If two connections in a row use the same addresses and ports, an old, delayed segment from the first could pass for one of the second. Starting somewhere else each time makes that much less likely.

You’ll see this same thing written by `tcpdump`, with one letter per flag and a dot for ACK: `[S]`, `[S.]` and `[.]` are the opening; `[P.]`, data; `[F.]`, the FIN; `[R.]`, an RST with ACK. From the third segment on, `tcpdump` subtracts the initial number and shows counts that start at 1. With `-S` it shows the real ones.

## Who answers: the kernel

In Python, the library does three things and the studio, one:

```python
escucha.bind(("127.0.0.1", 20008))    # library: this is my port
escucha.listen()                      # library: I accept connections here
conexion, origen = escucha.accept()   # library: give me the next one

s.connect(("127.0.0.1", 20008))       # studio: open a connection
```

The three segments are sent by the **kernels**. `listen` tells the library’s kernel that it may answer SYNs on that port. When the opening is done, it leaves the connection in a queue. `accept` takes one out of that queue: **it plays no part in the opening**.

Something worth remembering follows: `connect` finishing without an error proves that the kernel on the other side completed the opening. It doesn’t prove that the program has seen it. It may be stuck and never call `accept`.

`accept` returns a **new** socket, for talking to that client. The one that listens goes on listening. Many clients share port 20008 without getting mixed up, because the kernel tells connections apart by four things: address and port on one side, address and port on the other.

`ss -tan` shows the **state** of each end: `LISTEN`, the socket that waits; `ESTAB`, an open connection. `SYN-SENT` is where the one that sent the first SYN waits. `SYN-RECV`, the one that has already answered and waits for the third segment.

> **Source:** the opening, why the next number is acknowledged and why the initial one changes, from §§5.2.2 and 5.2.3 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), by Larry Peterson and Bruce Davie. That SYN and FIN take up a number, and what each state means, from §§3.4 and 3.3.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). The queue of connections already open, from [listen(2)](https://man7.org/linux/man-pages/man2/listen.2.html). The flag letters and `-S`, from [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). The names `ss` uses, from [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html). Links only. The case is our own, and its numbers were checked by `tcp.py`, the lab’s program.
