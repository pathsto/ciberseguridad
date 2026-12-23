---
original: 825bb894fb48
---
# When the length isn’t known at the start

## Sending in parts

Sometimes the server starts answering before it knows how much it’s going to send: it builds the list as it reads it. It can’t write `Content-Length`. So it uses `Transfer-Encoding: chunked` and sends the body in **chunks**: parts that each announce their own size:

```text
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Transfer-Encoding: chunked\r\n
Connection: close\r\n
\r\n
c\r\n
Caño: 4200\n
\r\n
a\r\n
Codo: 950\n
\r\n
14\r\n
Llave de paso: 7800\n
\r\n
0\r\n
\r\n
```

The size is in **hexadecimal**, which counts in sixteens: after 9 come `a` (10), `b` (11), `c` (12), `d` (13), `e` (14) and `f` (15). With two digits, the first is worth sixteen times more: `14` is 1 × 16 + 4 = 20.

| Written size | Bytes | Chunk |
| --- | --- | --- |
| `c` | 12 | `Caño: 4200` and its line ending `\n`, one byte long |
| `a` | 10 | `Codo: 950` and its line ending |
| `14` | 20 | `Llave de paso: 7800` and its line ending |
| `0` | 0 | There’s no more: an empty line follows and the message ends |

The content takes 12 + 10 + 20 = **42 bytes**. The sizes and the `\r\n` around each chunk are the **framing**: the bytes that mark where each one starts and ends. They aren’t part of the list. The end is marked by the chunk of size 0. It isn’t marked by a pause: this server waits two tenths of a second between chunks, and during that silence the response still hasn’t ended.

## The four ways to end

To know where the response to a `GET` ends, ask in this order:

1. Is the code 204, 304 or does it start with 1? **There’s no body**: it ends at the empty line.
2. Does it say `Transfer-Encoding: chunked`? It ends with the **chunk of size 0** and its empty line.
3. Does it say `Content-Length`? It ends after that number of **bytes**.
4. Does it say none of that? It ends when **the server closes** the connection.

The fourth exists mostly because of old servers and has two problems. No other response can come over that connection. Besides, whoever reads can’t tell a normal ending from a cut halfway through.

In a request the fourth doesn’t exist: if it brings neither of the two headers, it has no body.

## Complete or cut off

With ways 2 and 3 a cut does show. If the connection ends and fewer bytes arrived than announced, or the chunk of size 0 never appeared, the response is **incomplete**.

The status code doesn’t help with this. It travels in the first line, before the body. A response can start with `200 OK` and be cut off later: the 200 doesn’t promise that everything arrived.

And what if a message states its length in two ways, with `Content-Length` and `chunked` at once? Two programs could cut it in different places and disagree on where the next one starts. The sender must not do it. The standard allows a server to reject such a request, and in any case requires it to close the connection after answering. The lab’s server answers 400 and closes.

## To complete

The first row is solved. Complete the other three with **where it ends** and **why**, using the four questions in order:

| What the head of the response says | Ends | Why |
| --- | --- | --- |
| 200, `Content-Length: 12` | 12 bytes after the empty line | It isn’t 204, 304 or 1xx, and it isn’t chunked: the length counts |
| 204, with no other headers | … | … |
| 200, `Transfer-Encoding: chunked` | … | … |
| 200, with `Content-Type` and nothing about the length | … | … |

Then mark in which of the four you could tell that the response arrived cut off.

> **Source:** the order of the rules, the chunks, incomplete messages and what to do with two lengths, from §§6.1 to 6.3, 7.1 and 8 of [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html). It’s only linked. §6.3 has two more cases, for the `HEAD` and `CONNECT` methods, which this class doesn’t use. The chunked response is real output from this class’s lab; the table to complete is our own.
