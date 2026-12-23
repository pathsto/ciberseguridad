---
original: a9dccb202b35
---
# Was it the name, the connection or the server?

## Three moments, three failures

“The page doesn’t work” can be many things. Before a response arrives, three things happen in order, and each one fails in its own way:

| Moment | What you see if it fails | `curl` exit code | What’s known |
| --- | --- | --- | --- |
| 1. Resolve the **name** | “Could not resolve host” | 6 | There wasn’t even an attempt to connect |
| | No answer from DNS, until time runs out | 28 | It never got an address |
| 2. Open the **connection** | Refused, right away | 7 | Someone answered no: most often, there’s nobody on that port |
| | No answer, until time runs out | 28 | Nobody answered. There’s no telling who stayed silent or where |
| 3. Receive the **response** | It connected and nothing arrived | 28 | The connection opened; the program didn’t answer in time |
| | It connected and the server closed without answering | 52 | The connection opened; the program closed without sending anything |
| | It arrived cut off | 18 | Some of the announced bytes are missing |
| | A 4xx or a 5xx arrived | 0 | A response arrived: between you and whoever answered, the network worked |

Three confusing details:

- **28 appears three times.** `curl` uses it for any **timeout**, that is, whenever the waiting time runs out. With `-w '%{time_connect}'`, it shows how many seconds it took to connect; if it never managed to, it shows 0. A number greater than 0 points to the third moment. If it’s 0, the text of the error separates the other two: `Resolving timed out` is the name, and `Connection timed out` is the connection.
- **6 and 7 don’t tell the whole story.** With 6, the name may not exist or the DNS server may not be answering. 7 is “couldn’t connect”: a refusal is the most common cause, and `curl -v` adds the reason, for example `Connection refused`.
- **With a 404 or a 500, `curl` exits with 0.** For `curl` the transfer went well, and that’s true: it asked, and it got an answer.

Between you and the program there may be a **filter** (a firewall): rules, on the destination machine or along the way, that decide which packets get through. It can treat each port differently. If it refuses, you see the same as with a closed port; if it silently discards, you see a timeout. Class 14 shows how to write those rules.

## What the first digit says

- **4xx**: whoever answered says the problem is in the request. 404: there’s nothing at that path. 400: it didn’t understand the message.
- **5xx**: whoever answered says the request looked valid and that it couldn’t fulfil it. 500: something failed inside.

In both cases there’s no need to check cables or routes between you and whoever answered: the request went and the response came back.

## Who answered?

Often you’re not talking to the server that holds the data, but to an **intermediary** (a proxy or a gateway, depending on the case): a program that receives your request, makes it to another server and gives you back the response. They’re two different connections:

```text
you ──── connection 1 ────> mostrador ──── connection 2 ────> ferreteria
```

In the lab, `mostrador` (the counter) receives two requests that end badly, on their way to `ferreteria` (the hardware store):

```text
HTTP/1.1 502 Bad Gateway                 HTTP/1.1 500 Internal Server Error
Server: mostrador                        Server: ferreteria
Content-Type: text/plain; charset=utf-8  Content-Type: text/plain; charset=utf-8
Content-Length: 48                       Content-Length: 24
                                         Via: 1.1 mostrador
```

- The **500** was written by the hardware store. The counter only passed it on, and left its name in `Via`.
- The **502** was written by the counter: it means it was acting as an intermediary and didn’t get a valid response from the other server. Here, there was nobody on the port it tried to connect to.

So with a 502, the network worked **between you and whoever answered**. About connection 2 you know almost nothing: the other server may be off, there may be a filter in the middle, or it may have answered something that can’t be understood. Its relative, the **504**, says that the other server didn’t answer in time.

`Server` and `Via` are clues, not proof: they can be missing, and each server writes whatever it likes. What settles it is each program’s log, or repeating the request from the intermediary’s machine.

## To decide without help

Fictional case. You’re sent three notes from the same day, about a club’s booking system:

- “At 9, `curl` exited with 28. It said it had connected at 0.002 seconds.”
- “At 10, `curl` exited with 7, right away.”
- “At 11, `curl` exited with 0 and the code was 502.”

Before the check, write for each one which moment was reached, what you rule out and what you’d look at next. The reading doesn’t solve it.

## To take away

- TCP delivers bytes in order, with no marks between messages. Each message states its length: with the empty line, with `Content-Length` or with the chunk of size 0.
- `Content-Length` counts bytes, and chunk sizes are in hexadecimal.
- A 200 says how the request went, not that the whole response arrived.
- First the name, then the connection, then the response. If a 4xx or a 5xx arrived, the network worked between you and whoever answered, which may be an intermediary.

> **Source:** what the first digit tells you and what 400, 404, 500, 502 and 504 say, from §§15, 15.5 and 15.6 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html); intermediaries and `Via`, from its §§3.7 and 7.6.3. That a host refuses a connection to a closed port, from §3.5.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). The exit codes and `time_connect`, from the [curl man page](https://curl.se/docs/manpage.html). The text `Resolving timed out` was obtained in the lab with a maximum time of one millisecond, which runs out before DNS answers, not with a DNS server that was down. That 502 is also used when the intermediary can’t manage to connect, from the [nginx 1.26.3 source code](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http_upstream.c). All of that is only linked. The two responses are real output from the lab, placed side by side and without the body; the case and the tables are our own.
