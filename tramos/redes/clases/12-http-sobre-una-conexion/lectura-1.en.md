---
original: 4618a4317ec2
---
# Where a message ends

## The program that always took five seconds

Fictional case. Marta’s nephew wrote a program that asks the hardware store’s server for the price of a pipe and reads **until the connection closes**. It works, but it takes five seconds to bring one line. The price arrives right away. What takes time is the close: the server leaves the connection open for a while, in case there’s another request.

Two reminders, because the class leans on them:

- **DNS** translates a name into an IP address. It’s consulted before connecting and plays no part in what follows.
- A **TCP connection** joins two programs, each with its address and its port. What one writes reaches the other in order and without gaps; if that can’t be achieved, the connection fails.

Notice what TCP doesn’t promise: it doesn’t say where a message ends. It delivers a row of bytes. Whoever reads may get half a message, or the end of one stuck to the start of the next. Watching for pauses doesn’t work either, because a pause can fall in the middle of a message. So the length has to be stated by the message itself.

**HTTP** is the set of rules by which a client asks for something and a server answers. Here we use HTTP/1.1, which can be read and written as text. HTTP/2 carries the same requests and responses in binary frames, and HTTP/3 carries them over QUIC instead of TCP.

## A request, byte by byte

This is a complete request. `\r\n` stands for two bytes you can’t see, HTTP’s line ending:

```text
GET /precio HTTP/1.1\r\n
Host: ferreteria.test\r\n
\r\n
```

1. **The first line** says what’s being asked for: `GET`, fetch; `/precio`, the path, and the version.
2. **The headers** go one per line, with a name, a colon and a value. `Host` is mandatory in HTTP/1.1: it says which name you’re asking for, because one server can handle several.
3. **An empty line** ends the head of the message.

This request brings nothing else, so it ends there. The empty line isn’t decoration: until it arrives, the server doesn’t know whether another header is missing, and it waits.

## The response states its length

```text
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Caño: 4200 pesos
```

The shape is the same. The first line carries the **status code**, 200, which means the request went well. After the empty line comes the **body**: what was asked for.

`Content-Length: 17` says how many **bytes** the body takes up, counted from right after the empty line. They’re bytes, not letters. “Caño: 4200 pesos” has 16 letters, counting spaces and signs, but the `ñ` takes two bytes in UTF-8, the most common way of storing text. With that number, the nephew’s program can stop reading at byte 17 without waiting for any close.

A real server also sends the date, in the `Date` header. The lab’s server leaves it out so that the output can be compared.

## A worked case: two responses stuck together

In HTTP/1.1 the connection stays open after each response, unless one side says otherwise with `Connection: close`. That saves opening another one. The nephew sends two requests together, `/precio` and `/horario`, and the 248 bytes below arrive. (Many programs wait for one response before sending the next request; the responses are separated by the same rule.)

```text
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Caño: 4200 pesosHTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 12\r\n
Connection: close\r\n
\r\n
Abre a las 9
```

Look at the sixth line: `pesosHTTP/1.1`. There’s no separator at all. How are they cut?

1. The first head runs up to the first empty line. It takes 100 bytes, with every `\r\n`.
2. Its `Content-Length` says 17. The first message ends at byte 100 + 17 = **117**.
3. The second starts at byte 118, right on the `H`. The same thing is repeated: up to the empty line, and 12 bytes more.

**Check:** a first line has to start at byte 118. If you count letters instead of bytes, the cut falls one too early and the second response starts with `sHTTP/1.1`.

And which response belongs to which request? The message doesn’t say. Order rules: the first response is the one to the first request.

> **Source:** the shape of the request and the response, adapted from [Mensajes HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Messages), by the MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); changes: summary and our own examples. The relationship between HTTP and TCP, from [An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), by MDN, under the same license. That `Host` is mandatory, that the connection stays open and that responses go in order, from §§3.2, 9.3 and 9.2 of [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html); what `Host` is for, that `Content-Length` counts bytes and who sends `Date`, from §§7.2, 8.6 and 6.6.1 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). The RFCs are only linked. The case is our own, and the messages are real output from this class’s lab, which shows each `\r\n` written out.
