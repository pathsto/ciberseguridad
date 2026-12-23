---
original: f75def7a9d0c
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3 and curl 8.5.0. If yours says something else, yours counts: write it down and look for the cause.

## 1. A handwritten request

A request and a response have the same things in the same order: a first line, headers, an empty line and a body that may be missing. The first line changes: method, path and version in the request; version, code and a text in the response.

| File | Answers | Does it take long? | Why |
| --- | --- | --- | --- |
| `uno.txt` | 200 | The response doesn’t; the close, 5 s | The request is complete. The server leaves the connection open in case another one arrives |
| `sin-final.txt` | 408, “request timeout” | 5 s | The empty line is missing: the server waits for more headers until it gives up |
| `sin-host.txt` | 400 | No | The request ended, but a mandatory header is missing |

Another server may wait longer, or close without sending a 408. The 400 without `Host` is required by the standard.

With `uno.txt`, the last byte arrived at 0.0 seconds and the connection ended at 5.0. The one that should have noticed is the program that reads, from `Content-Length: 17`. `enviar.py` doesn’t do it on purpose: it’s the nephew’s program.

**What this doesn’t prove:** that every server accepts this request. Many ask for or expect other headers.

## 2. Two messages, one connection

- `tres.txt` has three empty lines: one at the end of each request. The first two are what separates them.
- The heads of the first two responses take 100 bytes: they’re the same as the one for `uno.txt`, except for the two digits of the length. The first response ends at 100 + 12 = 112, so the second one starts at **113**. That one takes 100 + 17 = 117 and ends at 229, so the third one starts at **230**. Both cuts show `HTTP/1.1 200 OK`. With 229, `sHTTP/1.1 200 OK` appears: it’s what happens if you count 16 letters instead of 17 bytes.
- The server recorded **one** connection and **three** requests. `curl` shows the same from the other side: one new connection for the first address and zero for the second, because it reused the one it had.
- In `/lista`, `c` + `a` + `14` are 12 + 10 + 20 = **42 bytes**. `enviar.py` counts the 190 that arrived: 127 for the head, 42 of content and 21 of framing. The last byte arrived at 0.6 seconds, because of the three pauses. A program that cuts after a tenth of a second in silence is left with the first line: 12 of 42 bytes, and with no error in sight.

**What this doesn’t prove:** that the bytes travelled in a single packet. To see that you need a capture.

## 3. A connection to separate

Round 12 has **five** responses:

| | Line | Where it ends |
| --- | --- | --- |
| 1 | `200 101 completo` | 101 bytes after its empty line: at `avisale a Marta.` |
| 2 | `200 10 completo` | 10 bytes: `Cupla: 640` |
| 3 | `204 0 completo` | At the empty line: a 204 has no body |
| 4 | `200 30 completo` | At the chunk of size 0. The sizes are `a` and `14`: 10 + 20 |
| 5 | `200 32 incompleto` | It doesn’t end: `16` and `a` are 22 + 10, and the chunk of size 0 is missing |

- The line `HTTP/1.1 500 Internal Server Error` is **inside** the first one. It’s quoted text, as if someone copied a message into a note. What settles it is the `Content-Length: 101` that contains it. To check it with `conexion.bin`: the first head takes 40 bytes, 40 + 101 = 141, and `tail -c +142` starts right at `HTTP/1.1 200 OK`.
- The fifth has its two lines whole and is still incomplete. Without the chunk of size 0 there’s no knowing whether there was a third one.

In the other rounds the order, the texts and the ending change, and there are always five responses and a quoted one. The last one may be cut off by `Content-Length` or by the missing chunk 0, or it may be complete. If `check.sh` says “Todo coincide” (everything matches), your separation is correct.

## 4. Which side is the failure on?

| | Reaches | Exit | Answers | What’s ruled out |
| --- | --- | --- | --- | --- |
| 1. No address | Name | 6 | Nobody | Nothing about the server: it wasn’t asked |
| 2. 8015 `/precio` | Connection, refused | 7 | The destination machine’s kernel, not a program | That the address leads nowhere |
| 3. 8014 `/precio` | Connection, no answer | 28 | Nobody | That the connection opened on that attempt |
| 4. 8012 `/lenta` | Response: it connected and nothing arrived | 28 | Nobody in time | The name and the connection |
| 5. 8012 `/preciso` | Response, 404 | 0 | The hardware store | The name and the connection. The path is misspelled |
| 6. 8012 `/cortada` | Response, incomplete 200 | 18 | The hardware store | The name and the opening. 19 bytes of 40 arrived |
| 7. 8013 `/deposito` | Response, 502 | 0 | The counter | Problems between you and the counter |
| 8. 8013 `/falla` | Response, 500 | 0 | The hardware store, through the counter | Problems on either connection |

- **The two with 28:** rows 3 and 4. The connection time separates them: 0 in row 3, greater than 0 in row 4. The text of the error changes too.
- **The three with 0:** rows 5, 7 and 8. In all three `curl` got an answer; the status code and who wrote it separate them.
- **The two 5xx:** in row 7, the counter couldn’t connect to port 8015; its log says so, and that request doesn’t appear in the hardware store’s. In row 8, the hardware store recorded `GET /falla -> 500`: the problem is its own. The `Server` and `Via` headers agree, but the log is better evidence.
- **The misleading 200:** row 6.
- A **refused connection** in row 2 shows that there’s a machine answering on the other side. A filter placed along the way can also refuse; there isn’t one here, because everything happens on the same machine.
- **If row 1 didn’t give 6:** with 28 and `Resolving timed out`, the DNS server didn’t answer in time and there was no attempt to connect. Also, some DNS servers answer with an address of their own for names that don’t exist. Then `curl` connected, or tried to, to a machine that isn’t yours, and any answer comes from it.

## 5. Iván’s report

**Verdict:**

1. **Wrong.** A 504 is a response, and it arrived whole: 48 bytes of 48. The tablet resolved the name, connected to `recepcion` and received the answer (A). The 504 was written by `recepcion` and talks about the other side: its server didn’t answer in time.
2. **Wrong.** B alone would leave it standing. But it isn’t off: D and E were run on it. And C shows that it knows how to return packets to `recepcion`: the attempt arrived, the refusal left `archivo` and `recepcion` received it.
3. **Correct.** D: 200, with the 300 bytes announced.
4. **Wrong.** F gave 200 and 60 bytes of 90 arrived: the notices are cut off. It’s another failure. It doesn’t go through `archivo`, because `recepcion` answers that path on its own.
5. **Unsupported.** D and E show the program answering and accepting connections on every address. Restarting it changes nothing of what B shows.

**Where `/hoy` breaks:** between the intermediary on `recepcion` and the appointments program on `archivo`, when opening the connection.

**What explains it all:** something silently discards what goes from `recepcion` to port 8080 on `archivo`, or what comes back from that port, and not what goes to 8099 or comes back from there. The most likely thing is a filter, on `archivo` or along the way.

| Cause | Ruled out by |
| --- | --- |
| A failure of the name, or between the tablet and `recepcion` | A |
| `archivo` off | D and E |
| `archivo` with no way there or back | C |
| Appointments program down | D and E |
| A program that only accepts requests from its own machine | E, because it says `0.0.0.0`. Besides, the usual thing in that case is a refusal |

**The next test:** look on `archivo` at which packets reach port 8080 while `recepcion` repeats B, with a capture program such as `tcpdump`. If the connection request arrives and nobody answers, `archivo` discards it: its filtering rules have to be read. If it doesn’t arrive, it’s discarded earlier. If it arrives and `archivo` answers, what gets lost is the way back. Repeating B from another machine on the same network as `archivo` also helps.

**What can’t be known:** whether the filter is on `archivo` or along the way, who put it there and since when; why `/avisos` is cut off.

The most common mistake is to settle for number 2. B looks like “there’s no way through,” and the test that disproves it is C, which looks like one more failure.
