---
original: b44144f84055
---
# A handwritten request and eight failures

The practice adds up to 175 minutes in five parts. You can stop at the end of any of them: the “To pick up later” note says what to keep so you can carry on another day.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab’s README, `man curl` and the linked pages. It’s for looking up how something is written, not for being given the result. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and write it down:

- **With Linux:** the virtual machine from the Architecture stage, or another Linux with Python 3.10 or later, Bash and `curl`. You do everything.
- **Without Linux:** you write the same requests and the same predictions, and where it says “check” you use the saved output at the end. Next to each result write “read,” not “run.”

Don’t open the saved output before writing your prediction. If you work with Linux, you don’t need it.

The lab listens only on `127.0.0.1`. The only lookup that may leave your machine is for a name ending in `.test`, which is reserved for testing and belongs to nobody.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README. You can close the server with Ctrl-C and open it again whenever you like: it stores nothing.

**A short glossary.** There’s a single lab for both languages, so its paths and messages stay in Spanish. These are the ones you’ll need to read:

| In the lab | Meaning |
| --- | --- |
| `/precio`, `/horario`, `/lista` | price, opening hours, list |
| `/lenta`, `/cortada` | slow, cut off |
| `/deposito`, `/falla` | warehouse, failure |
| `ferreteria`, `mostrador` | hardware store, counter |
| `mando`, `llegaron` | I’m sending, arrived |
| `último byte`, `fin de la conexión` | last byte, end of the connection |
| `abierta`, `pedido` | opened, request |
| `la cerró el servidor`, `la cierra el servidor` | closed by the server |
| `la cerró el cliente` | closed by the client |
| `no pudo hablar con el puerto` | couldn’t talk to port |
| `conexión: … s`, `salida` (in part 4) | connection time in seconds, exit code |
| `conexiones nuevas` | new connections |

## 1. A handwritten request (30 min)

1. **From memory**, draw a request and a response with their parts. Then read, in [HTTP messages](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Messages), the introduction, “HTTP requests” and “HTTP responses.” Write down what they have in common, what changes in the first line and which part may be missing. Correct your drawing.
2. Get the lab. With an Internet connection, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository. Go into `ciberseguridad/tramos/redes/labs/12-http-sobre-una-conexion` in two terminals. In the first one, run `python3 servidor.py` and leave it in view. It has to say “listo” (ready).
3. In the second one, write three files by hand. `printf` turns each `\r\n` into the two bytes of the line ending:

   ```sh
   printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n\r\n' > uno.txt
   printf 'GET /precio HTTP/1.1\r\nHost: ferreteria.test\r\n' > sin-final.txt
   printf 'GET /precio HTTP/1.1\r\n\r\n' > sin-host.txt
   ```

4. **The prediction.** For each file, write down which code the server is going to answer and whether it’s going to take long.
5. Check with `python3 enviar.py uno.txt`, and do the same with the other two. `enviar.py` doesn’t know HTTP: it sends the file as it is and reads until the server closes. With `uno.txt`, compare when the last byte arrived and when the connection ended. Who should have noticed that the response was already complete, and from which piece of data?

Without Linux: **output A**.

**To pick up later:** keep the three files and the table of predictions.

## 2. Two messages, one connection (40 min)

1. Write `tres.txt`: the requests for `/horario`, `/precio` and `/horario` again, one right after the other. Only the last one carries the header `Connection: close`. Write down how many empty lines there have to be and where.
2. **Before sending it**, work out at which byte the second and the third response are going to start. The output of `uno.txt` helps you measure the heads; the body of `/horario` is `Abre a las 9`.
3. Check with `python3 enviar.py tres.txt --guardar tres.bin`. Then cut at the two places you calculated, replacing `N` with each number:

   ```sh
   tail -c +N tres.bin | head -n 1
   ```

   `tail -c +N` shows from byte N on. What has to appear if you got it right? For the third, try one less as well. Which counting mistake gives that cut?
4. Look at the first terminal. How many connections and how many requests did the server record for `tres.txt`? Now do it with `curl`, which does know HTTP. Predict the two numbers it’s going to show and check:

   ```sh
   curl -sS --noproxy '*' -w ' [conexiones nuevas: %{num_connects}]\n' http://127.0.0.1:8012/precio http://127.0.0.1:8012/horario
   ```

5. Write `lista.txt`, a request for `/lista` with `Connection: close`, and send it. Convert each size to decimal and add up the content. Why does `enviar.py` say that more bytes arrived? Look at how many seconds in the last byte arrived: the server pauses for two tenths of a second after each chunk. Which part of the list would a program have if it stops reading after a tenth of a second without receiving anything?

Without Linux: **output B**.

**To pick up later:** keep your calculations and the line of the server’s log you rely on. You can close the server until part 4.

## 3. A connection to separate (35 min)

1. Run `bash preparar.sh`. It leaves in `trabajo/` a connection with several responses, different for each round number, and it doesn’t use the network. Without Linux: **round 12**, in the saved output.
2. In `trabajo/conexion.txt` mark, by hand or on a copy, where each response starts and ends, and by which rule. The connection closed after the last byte.
3. In `trabajo/respuestas.txt` write one line per response: code, bytes of content that arrived and `completo` (complete) or `incompleto` (incomplete). Don’t count the chunk sizes or the `\r\n` that follows each chunk; the `\n` inside a chunk is content.
4. **Before checking**, write down which line you have most doubts about and why. Run `bash check.sh`. It says what to review (“revisá”), not the answer. It accepts `complete` and `incomplete` as well. If something doesn’t match, go back to the rule you used before changing the number. To try a cut, `conexion.bin` has the same bytes without the `\r\n` written out and works with `tail -c`.
5. Does any line look like the start of a response without being one? Explain which piece of data settles it.

**To pick up later:** keep the marked connection, your lines and the round number.

## 4. Which side is the failure on? (40 min)

With `servidor.py` open, define this function in the second terminal. `--resolve` gives `curl` the address for the name, as if DNS had already answered; `--max-time 3` stops after three seconds, and `-w` shows how many seconds it took to connect:

```sh
pedir() {
    curl -sS -i --noproxy '*' --max-time 3 --resolve "ferreteria.test:$1:127.0.0.1" \
        -w '\n[conexión: %{time_connect} s]\n' "http://ferreteria.test:$1$2"
    echo "[salida: $?]"
}
```

On 8012 there’s the hardware store; on 8013, the counter, which is an intermediary; 8014 doesn’t answer, and on 8015 there’s nobody. 8014 relies on a Linux behaviour: on another system it may give something else.

**Before you start**, `pedir 8012 /precio` has to give 200 and exit code 0. If it gives 7, the server is closed: it closes on its own after 90 minutes. Open it again. If you stop and open another terminal, define `pedir` again.

**The table, before testing.** One row per request and four columns: which moment is reached (name, connection or response), which exit code `curl` is going to give, who answers, if anyone does, and what’s ruled out.

1. `curl -sS -i --noproxy '*' --max-time 3 http://ferreteria.test:8012/precio; echo "[salida: $?]"`, without giving it the address
2. `pedir 8015 /precio`
3. `pedir 8014 /precio`
4. `pedir 8012 /lenta`
5. `pedir 8012 /preciso`
6. `pedir 8012 /cortada`
7. `pedir 8013 /deposito`
8. `pedir 8013 /falla`

Check each row, and look in the other terminal at whether the request arrived and to whom. The server records each request when it finishes handling it: the one for `/lenta` shows up only after 15 seconds. Then answer:

- Two rows exit with the same code, other than 0. Which piece of data separates them? Three others exit with 0: which piece of data separates those?
- Two rows give a 5xx. In each one, which program had the problem? Which line of the log shows it?
- In which row would looking only at the status code make you accept a response that isn’t good?
- If row 1 gives you something other than 6, read the text of the error. With 28 and `Resolving timed out`, your DNS server didn’t answer in time: it’s still a failure of the name. Otherwise, your DNS server may be answering with an address of its own for names that don’t exist. Write it down: who did `curl` connect to?

Without Linux: **output C**.

When you finish, close the server with Ctrl-C.

**To pick up later:** keep the table with the cells you got wrong.

## 5. Iván’s report (30 min)

Both routes do this part the same way, on paper. Fictional case.

At Nora’s practice, the tablet in the waiting room shows the appointments. The tablet asks `turnos.test`, which is the machine `recepcion`. There’s an intermediary there: it answers `/avisos` itself, and for `/hoy` it asks the appointments program, on port 8080 of the machine `archivo` (10.20.8.9), which is on another network of the practice.

Today the tablet doesn’t show the appointments. Iván did these tests between 10:00 and 10:20, repeated each one several times and always got the same. Nobody changed anything during that time. The table sums up the data of the case, written for the class; they aren’t a program’s output.

| | From | What was requested | What came back |
| --- | --- | --- | --- |
| A | the tablet | `http://turnos.test/hoy` | 504, `Server: recepcion`; announces 48 bytes and 48 arrive |
| B | `recepcion` | `http://10.20.8.9:8080/hoy` | `curl` exits with 28; the connection time is 0 |
| C | `recepcion` | `http://10.20.8.9:8099/` | `curl -v` exits with 7, right away, and says `Connection refused`. A capture on `archivo` shows the attempt arriving and the refusal leaving |
| D | `archivo` | `http://127.0.0.1:8080/hoy` | 200; announces 300 bytes and 300 arrive |
| E | `archivo` | `ss -ltn` | Connections are accepted on `0.0.0.0:8080`; there’s nothing on 8099 |
| F | the tablet | `http://turnos.test/avisos` | 200; announces 90 bytes and 60 arrive; `curl` exits with 18 |

This is the report:

1. “A 504 is a network error: the tablet isn’t reaching `recepcion` properly. The waiting room’s wifi needs checking.”
2. “`archivo` is off or doesn’t know how to return packets to `recepcion`: that’s why B gets no answer.”
3. “The appointments program works when it’s asked from its own machine.”
4. “The notices are fine: F gave 200.”
5. “Restarting the appointments program will fix it.”

Hand in:

- a verdict on each point of the report: which test supports it or contradicts it;
- between which two programs `/hoy` breaks and at which moment: name, connection or response;
- which cause explains **all** the tests of `/hoy`, and which causes you rule out with each one;
- the next test you’d do, and what you expect to see depending on where the problem is;
- what you can’t know from this evidence.

**To pick up later:** keep your verdict before opening the solution.

## Saved output for the route without Linux

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and curl 8.5.0. With another version of `curl` the text of an error may change; the exit code doesn’t. The times change on every run. The first part of output A, which repeats the request, was taken out; from output C, the `Content-Type` headers and some empty lines.

**Output A.** With `uno.txt`, `sin-final.txt` and `sin-host.txt`:

```text
--- llegaron 117 bytes
HTTP/1.1 200 OK\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 17\r\n
\r\n
Caño: 4200 pesos
--- último byte: 0.0 s; fin de la conexión: 5.0 s (la cerró el servidor)
```

```text
--- llegaron 153 bytes
HTTP/1.1 408 Request Timeout\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 21\r\n
Connection: close\r\n
\r\n
El pedido no terminó
--- último byte: 5.0 s; fin de la conexión: 5.0 s (la cerró el servidor)
```

```text
--- llegaron 150 bytes
HTTP/1.1 400 Bad Request\r\n
Server: ferreteria\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 22\r\n
Connection: close\r\n
\r\n
No entiendo ese pedido
--- último byte: 0.0 s; fin de la conexión: 0.0 s (la cerró el servidor)
```

**Output B.** With `tres.txt` 360 bytes arrived: the responses in reading 1, in the order of your requests and with `Connection: close` only in the last one. The one for `/lista` is the one in reading 2: 190 bytes arrived, the last one at 0.6 s. The cuts, the server’s log and `curl`:

```text
con 113: HTTP/1.1 200 OK
con 230: HTTP/1.1 200 OK
con 229: sHTTP/1.1 200 OK

[ferreteria] conexión 4: abierta
[ferreteria] conexión 4, pedido 1: GET /horario -> 200
[ferreteria] conexión 4, pedido 2: GET /precio -> 200
[ferreteria] conexión 4, pedido 3: GET /horario -> 200
[ferreteria] conexión 4: la cierra el servidor

Caño: 4200 pesos [conexiones nuevas: 1]
Abre a las 9 [conexiones nuevas: 0]
```

**Round 12**, built with `ronda.py`:

```text
HTTP/1.1 200 OK\r\n
Content-Length: 101\r\n
\r\n
Si la caja muestra esto:\r\n
\r\n
HTTP/1.1 500 Internal Server Error\r\n
Content-Length: 0\r\n
\r\n
avisale a Marta.HTTP/1.1 200 OK\r\n
Content-Length: 10\r\n
\r\n
Cupla: 640HTTP/1.1 204 No Content\r\n
\r\n
HTTP/1.1 200 OK\r\n
Transfer-Encoding: chunked\r\n
\r\n
a\r\n
Codo: 950\n
\r\n
14\r\n
Llave de paso: 7800\n
\r\n
0\r\n
\r\n
HTTP/1.1 200 OK\r\n
Transfer-Encoding: chunked\r\n
\r\n
16\r\n
Cinta de teflón: 900\n
\r\n
a\r\n
Tapa: 310\n
\r\n
```

**Output C.** The eight rows of part 4, in order:

```text
1  curl: (6) Could not resolve host: ferreteria.test
   [salida: 6]

2  curl: (7) Failed to connect to ferreteria.test port 8015 after 0 ms: Couldn't connect to server
   [conexión: 0.000000 s]
   [salida: 7]

3  curl: (28) Connection timed out after 3002 milliseconds
   [conexión: 0.000000 s]
   [salida: 28]

4  curl: (28) Operation timed out after 3002 milliseconds with 0 bytes received
   [conexión: 0.000137 s]
   [salida: 28]

5  HTTP/1.1 404 Not Found
   Server: ferreteria
   Content-Length: 26

   No hay nada con ese nombre
   [conexión: 0.000106 s]
   [salida: 0]

6  curl: (18) transfer closed with 21 bytes remaining to read
   HTTP/1.1 200 OK
   Server: ferreteria
   Content-Length: 40

   Oferta del día: ca
   [conexión: 0.000125 s]
   [salida: 18]

7  HTTP/1.1 502 Bad Gateway
   Server: mostrador
   Content-Length: 48

   El mostrador no pudo hablar con el otro servidor
   [conexión: 0.000077 s]
   [salida: 0]

8  HTTP/1.1 500 Internal Server Error
   Server: ferreteria
   Content-Length: 24
   Via: 1.1 mostrador

   No se pudo leer la lista
   [conexión: 0.000078 s]
   [salida: 0]
```

The server’s log for rows 7 and 8:

```text
[mostrador] conexión 2: abierta
[mostrador] no pudo hablar con el puerto 8015: Connection refused
[mostrador] conexión 2, pedido 1: GET /deposito -> 502
[mostrador] conexión 2: la cerró el cliente
[mostrador] conexión 3: abierta
[ferreteria] conexión 12: abierta
[ferreteria] conexión 12, pedido 1: GET /falla -> 500
[ferreteria] conexión 12: la cierra el servidor
[mostrador] conexión 3, pedido 1: GET /falla -> 500
[mostrador] conexión 3: la cerró el cliente
```

> **Source:** “HTTP messages,” by the MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/), is linked for reading. The options and the exit codes, from the [curl man page](https://curl.se/docs/manpage.html). That `.test` is reserved for testing, from §6.2 of [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). Both are only linked. The lab and the cases are our own.
