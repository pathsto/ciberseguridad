---
original: c0040e5f4a52
---
# Predict a rejection and fix its cause

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to keep. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and write it down:

- **With Linux:** the virtual machine from the Architecture stage, or another Linux with Python 3.10 or later, Bash, `openssl` 3 and `curl`. You do everything.
- **Without Linux:** you read the same scripts, write the same predictions and, where it says “check,” use the saved output at the end. Next to each result write “read,” not “run.”

Don’t open the saved output before writing your prediction.

**The rule of this practice:** verification is never turned off, not even for a test. If a client rejects, the job is to find the cause.

Everything happens on `127.0.0.1`, with names ending in `.test`, which are reserved for testing. The client doesn’t ask any DNS.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

**A short glossary.** There’s a single lab for both languages, so its files and messages stay in Spanish. These are the ones you’ll need to read:

| In the lab | Meaning |
| --- | --- |
| `autoridad.sh`, `emitir.sh`, `mirar.py` | authority, issue, watch |
| `club`, `ajena` | the club’s authority, someone else’s authority |
| `bueno`, `nombre`, `vencido`, `ajeno`, `doble` | good, name, expired, someone else’s, double |
| `reservas`, `turnos` | bookings, time slots |
| `--confia` | trusts |
| `ACEPTADO`, `RECHAZADO` | accepted, rejected |
| `no se mandó` | wasn’t sent |
| `llegó el pedido`, `no llegó ningún pedido; el cliente avisó` | the request arrived; no request arrived, the client gave notice |
| `a la vista`, `datos cifrados`, `aviso` | in view, encrypted data, alert |
| `nombres que se leen`, `ninguno` | names that can be read, none |
| `la respuesta del servidor no se lee` | the server’s response can’t be read |
| `Emitido … firmado por` | issued … signed by |

## 1. What travels encrypted (40 min)

The first thing you’ll see working comes in point 6. Up to there it’s preparation.

1. **From memory**, draw the TLS 1.3 handshake: who sends each message and in what order. Then open [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html#section-2), §2, and read figure 1 with its legend and the three phases that follow. You don’t need to read the rest. Make a list of the messages that are in view and another of the ones that are encrypted. Which signs in the figure say so?
2. Get the lab. With Internet, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository. Go into `ciberseguridad/tramos/redes/labs/13-tls-aceptar-o-rechazar` in three terminals.
3. **Read `autoridad.sh` before running it**, and `emitir.sh` too, which is the one that signs. Look for which files they create, where they’re left and who can read them. That’s enough for now: in part 2 you read them in detail. Then run `bash autoridad.sh` and copy into **all three terminals** the `export TLS13=…` line that it shows.
4. In the first terminal, `python3 servidor.py`. It has to say “listo” (ready). Leave it in view.
5. **The prediction.** `mirar.py` sits between the client and the server, passes the bytes along and notes down what it can read without keys. If you ask for `reservas.remo.test`, which `.test` names will it read in each direction? Will it see the certificate? And the response?
6. In the second terminal, `python3 mirar.py`, which waits for up to 5 minutes. In the third, the client, towards `mirar.py`’s port:

   ```sh
   python3 cliente.py 8129 reservas.remo.test
   ```

   Mark in `mirar.py`’s output how far what’s in view goes, and compare it with your list.
7. `mirar.py` serves a single connection and ends. You’re going to run it again, this time with `--tls12` at the end of the client’s command. Before opening it, write down what changes. On which line does the certificate appear? What still can’t be read in either version?

Without Linux: **output A**.

**To pick up later:** keep your lists and both outputs. You can close the server with Ctrl-C. Keep the `export TLS13=…` line too. The certificates stay in the temporary folder, which may be deleted when the machine restarts: if that happens, run `autoridad.sh` again.

## 2. Reading the certificates (25 min)

1. Now read `emitir.sh` in full. For signing we use P-384 for now. It is not post-quantum: it will have to be replaced. Answer with the line that shows it: who creates the server’s private key? Which key is used to sign? Who decides which name ends up written? Does the signing request carry the private key?
2. There are five server certificates: `bueno`, `nombre`, `vencido`, `ajeno` and `doble`. Look at each one with this command, changing `bueno`:

   ```sh
   openssl x509 -in "$TLS13/bueno.crt" -noout -subject -issuer -dates -ext subjectAltName
   ```

3. Make a table with one row per certificate and three columns: authority, date and name. In each cell write “passes” or “fails” for a client that asks for `reservas.remo.test`, trusts only `club.crt` and has your machine’s clock.
4. **The prediction.** Add a fourth column: which error the client will show. In the `doble` row, say too what it won’t show you.

Without Linux: **output B**.

**To pick up later:** keep the table with the predictions. Don’t correct it afterwards: mark next to it what changed.

## 3. Five servers and one client (30 min)

With `servidor.py` open, ports 8130 to 8134 have `bueno`, `nombre`, `vencido`, `ajeno` and `doble`, in that order. If you closed it, open it again with `python3 servidor.py`. It closes on its own after 4 hours. If you changed terminals, copy the `export TLS13=…` line again.

1. Run the client against all five and compare with your table:

   ```sh
   python3 cliente.py 8130 reservas.remo.test
   ```

2. Look at the first terminal. In each rejection, did an HTTP request arrive? Was there a TCP connection?
3. **Change one thing at a time.** Before each command, predict what it gives and why:

   ```sh
   python3 cliente.py 8131 turnos.remo.test
   python3 cliente.py 8134 turnos.remo.test
   python3 cliente.py 8130 127.0.0.1
   python3 cliente.py 8133 reservas.remo.test --confia ajena.crt
   python3 cliente.py 8130 reservas.remo.test --confia ajena.crt
   ```

4. Try another client. Predict `curl`’s exit code for 8130, 8132 and 8134:

   ```sh
   curl -sS --noproxy '*' --cacert "$TLS13/club.crt" --resolve reservas.remo.test:8132:127.0.0.1 https://reservas.remo.test:8132/reservas; echo "[salida: $?]"
   ```

   For the others, change the port **in both places**. Is the exit code enough to know which of the three checks failed? On 8134, does `curl` name the same failure as `cliente.py`? What does that tell you about fixing only what the error names?
5. The server on 8133 has the right name and its dates are fine. What’s the only thing that sets it apart from the one you expected? What would have happened to the request if the client didn’t check it? Answer with what you saw: there’s no need to turn anything off.

Without Linux: **output C**.

**To pick up later:** keep the results next to each prediction.

## 4. Fixing the cause (35 min)

The club decided that all five servers have to serve `reservas.remo.test`. Nobody knows who runs the “Otra autoridad” (the other authority): it turned up on the 8133 server and there’s no paperwork explaining it.

**Before issuing**, the server has to be open with the old certificates. Check it: `python3 cliente.py 8132 reservas.remo.test` has to say that it has expired. If it says “No hubo conexión TCP” (there was no TCP connection), open the server now, before going on. And don’t stop between points 1 and 2.

1. Start with `vencido`. Issue a new one, without dates so that it’s valid from now:

   ```sh
   bash emitir.sh vencido reservas.remo.test club
   ```

   **Predict** what the client will say against 8132 if you touch nothing else. Check it. Look at the file’s dates too, with the command from part 2. Who’s right, the file or the client?
2. Close the server with Ctrl-C, open it again and repeat the request.
3. Fix `nombre`, `ajeno` and `doble`. For each one, first write the cause, what you change and which option you discarded. `doble` has to keep serving `turnos.remo.test` as well: `emitir.sh` accepts several names separated by commas.
4. Restart the server and check all five with `reservas.remo.test`, and `doble` with `turnos.remo.test` too. They all have to give “ACEPTADO” **without having touched `cliente.py` or used `--confia`**.
5. Someone suggests another fix for 8133: adding `ajena.crt` to every client’s list. What else would those clients start accepting?
6. Close the server and delete the test keys. First look at what’s inside:

   ```sh
   ls "$TLS13"
   rm -r -- "${TLS13:?}"
   ```

Without Linux: compare points 1 and 2 with **output D**. For point 3, write the commands you’d use; you’ll compare them with the solution after saving your result. Point 5 is answered in the same way, and you skip 4 and 6.

**To pick up later:** keep your four decisions: cause, change and discarded option.

## 5. Six cases to decide (15 min)

1. Run `bash preparar.sh`. It leaves six cases in `trabajo/`, different for each round number. This program **calculates** with the rules of the class: it opens no connections and looks at no real certificates. Without Linux: **round 13**, in the saved output.
2. In `trabajo/respuestas.txt` write one line per case: the letter and `accepts`, or the letter and **all** the checks that fail: `name`, `date`, `authority`.
3. **Before checking**, write down which case you’re least sure about and why. Run `bash check.sh`. It says what to review, not the answer. It also accepts `acepta`, `nombre`, `fecha` and `autoridad`.

**To pick up later:** keep your lines and the round number.

## 6. The radio station’s report (30 min)

Both routes do this part in the same way, on paper. Fictional case.

A community radio station has a server, `antena`, at 198.51.100.7. On 1 December 2026 the station launched the address `https://programas.radio.test`, served by the same server. That day, Tamara issued a new certificate and saved it on `antena`, in place of the previous one. It’s the only certificate file the web server uses. Two machines have never been able to get into the new address. Today is 10 December. Both machines have the right time and use a client that reports only the first failure it finds. The table sums up the facts of the case, written for the class; it isn’t output from a program.

| | Where | What was done | Result |
| --- | --- | --- | --- |
| A | `cabina` | Ask for `programas.radio.test`; the connection goes to 198.51.100.7 | Rejected: the certificate isn’t for that name |
| B | `cabina` | Ask for `vivo.radio.test`; the connection goes to the same address | Accepted |
| C | `movil` | Ask for `programas.radio.test`; the connection goes to the same address | Rejected: unknown authority |
| D | `antena` | Look at the certificate file | For `programas.radio.test` and `vivo.radio.test`; valid from 1 December 2026 to 1 December 2027; signed by the “Autoridad de la radio” |
| E | `antena` | Look at the web server | It’s been open since 3 November; it wasn’t restarted and didn’t reread its configuration |
| F | `cabina` and `movil` | Look at the list of authorities | `cabina` has the “Autoridad de la radio”; `movil` doesn’t |

This is Tamara’s report:

1. “The certificate I issued is wrong: another one has to be issued with the name `programas.radio.test`.”
2. “On `movil` the name is fine, because the error is a different one.”
3. “The server is showing a certificate that isn’t the one in the file.”
4. “DNS is sending `programas.radio.test` to the wrong machine.”
5. “While we look into it, let’s turn verification off on `cabina`: the connection is still encrypted.”

Hand in:

- a verdict on each point: which test supports or contradicts it;
- the cause of each rejection and the fix, in order;
- what each client will say **after each fix**, and where you’d check it from;
- what you can’t know from this evidence.

**To pick up later:** keep your verdict before opening the solution.

## Saved output for the route without Linux

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3, OpenSSL 3.0.13 and curl 8.5.0. With other versions the sizes change and the wording of an error may change. The lines that repeat were taken out: “conexión TCP: abierta” (TCP connection: open), which appears in all of them, and in the rejections “pedido HTTP: no se mandó” (HTTP request: not sent). The file, the port or the command number was added at the start of some lines.

**Output A.** What `mirar.py` noted down, first with TLS 1.3 and then with `--tls12`. In both the client accepted:

```text
cliente  -> servidor    512 bytes  handshake, a la vista: ClientHello
servidor -> cliente     122 bytes  handshake, a la vista: ServerHello
servidor -> cliente       1 bytes  ChangeCipherSpec
servidor -> cliente      23 bytes  datos cifrados
servidor -> cliente     554 bytes  datos cifrados
servidor -> cliente     129 bytes  datos cifrados
servidor -> cliente      69 bytes  datos cifrados
cliente  -> servidor      1 bytes  ChangeCipherSpec
cliente  -> servidor     69 bytes  datos cifrados
servidor -> cliente     250 bytes  datos cifrados
cliente  -> servidor     88 bytes  datos cifrados
servidor -> cliente     250 bytes  datos cifrados
servidor -> cliente     139 bytes  datos cifrados
cliente  -> servidor     19 bytes  datos cifrados
nombres que se leen, cliente -> servidor: reservas.remo.test
nombres que se leen, servidor -> cliente: ninguno
la respuesta del servidor no se lee
```

```text
cliente  -> servidor    210 bytes  handshake, a la vista: ClientHello
servidor -> cliente      65 bytes  handshake, a la vista: ServerHello
servidor -> cliente     534 bytes  handshake, a la vista: Certificate
servidor -> cliente     147 bytes  handshake, a la vista: ServerKeyExchange
servidor -> cliente       4 bytes  handshake, a la vista: ServerHelloDone
cliente  -> servidor     37 bytes  handshake, a la vista: ClientKeyExchange
cliente  -> servidor      1 bytes  ChangeCipherSpec
cliente  -> servidor     40 bytes  handshake, cifrado
servidor -> cliente     186 bytes  handshake, a la vista: NewSessionTicket
servidor -> cliente       1 bytes  ChangeCipherSpec
servidor -> cliente      40 bytes  handshake, cifrado
cliente  -> servidor     95 bytes  datos cifrados
servidor -> cliente     146 bytes  datos cifrados
cliente  -> servidor     26 bytes  aviso
nombres que se leen, cliente -> servidor: reservas.remo.test
nombres que se leen, servidor -> cliente: reservas.remo.test
la respuesta del servidor no se lee
```

**Output B.** The five certificates. In all of them, `subject` says `CN = servidor de prueba` (test server):

```text
bueno.crt    issuer=CN = Autoridad de prueba del club
             notBefore=Dec 23 17:19:33 2026 GMT
             notAfter=Dec 20 17:19:33 2036 GMT
             DNS:reservas.remo.test
nombre.crt   issuer=CN = Autoridad de prueba del club
             notBefore=Dec 23 17:19:33 2026 GMT
             notAfter=Dec 20 17:19:33 2036 GMT
             DNS:turnos.remo.test
vencido.crt  issuer=CN = Autoridad de prueba del club
             notBefore=Jan  1 00:00:00 2024 GMT
             notAfter=Mar 31 23:59:59 2024 GMT
             DNS:reservas.remo.test
ajeno.crt    issuer=CN = Otra autoridad de prueba
             notBefore=Dec 23 17:19:33 2026 GMT
             notAfter=Dec 20 17:19:33 2036 GMT
             DNS:reservas.remo.test
doble.crt    issuer=CN = Autoridad de prueba del club
             notBefore=Jan  1 00:00:00 2024 GMT
             notAfter=Mar 31 23:59:59 2024 GMT
             DNS:turnos.remo.test
```

**Output C.** The five servers, with `reservas.remo.test`:

```text
8130  ACEPTADO con TLSv1.3
      pedido HTTP: HTTP/1.1 200 OK
      Bote 4: libre a las 10
8131  RECHAZADO: error 62, Hostname mismatch, certificate is not valid for 'reservas.remo.test'.
8132  RECHAZADO: error 10, certificate has expired
8133  RECHAZADO: error 20, unable to get local issuer certificate
8134  RECHAZADO: error 62, Hostname mismatch, certificate is not valid for 'reservas.remo.test'.
```

The server’s log for those five requests:

```text
[bueno] llegó el pedido «GET /reservas HTTP/1.1» -> 200
[nombre] no llegó ningún pedido; el cliente avisó: SSLV3_ALERT_BAD_CERTIFICATE
[vencido] no llegó ningún pedido; el cliente avisó: SSLV3_ALERT_CERTIFICATE_EXPIRED
[ajeno] no llegó ningún pedido; el cliente avisó: TLSV1_ALERT_UNKNOWN_CA
[doble] no llegó ningún pedido; el cliente avisó: SSLV3_ALERT_BAD_CERTIFICATE
```

The five commands from point 3, in order:

```text
1  ACEPTADO con TLSv1.3
2  RECHAZADO: error 10, certificate has expired
3  RECHAZADO: error 64, IP address mismatch, certificate is not valid for '127.0.0.1'.
4  ACEPTADO con TLSv1.3
5  RECHAZADO: error 20, unable to get local issuer certificate
```

And `curl`, with 8130, 8132 and 8134, without the lines of help it adds afterwards:

```text
Bote 4: libre a las 10
[salida: 0]
curl: (60) SSL certificate problem: certificate has expired
[salida: 60]
curl: (60) SSL certificate problem: certificate has expired
[salida: 60]
```

**Output D.** Point 1, with the server not restarted, and after restarting it:

```text
Emitido vencido.crt para reservas.remo.test, firmado por club
RECHAZADO: error 10, certificate has expired

ACEPTADO con TLSv1.3
```

**Round 13**, built with `casos.py`. Each case says: what the client asks for, what its clock says, who it trusts, who the certificate names, valid from, valid until and who signed it:

```text
Caso A
  el cliente pide           Reservas.Remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   reservas.remo.test
  vale desde                2026-05-10 09:00
  vale hasta                2026-07-27 09:00
  lo firmó                  Autoridad del club

Caso B
  el cliente pide           reservas.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   reservas.remo.test
  vale desde                2026-06-15 09:00
  vale hasta                2026-09-13 09:00
  lo firmó                  Autoridad del club

Caso C
  el cliente pide           fotos.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   fotos.remo.test
  vale desde                2026-05-01 09:00
  vale hasta                2026-07-19 09:00
  lo firmó                  Otra autoridad

Caso D
  el cliente pide           reservas.sur.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   *.remo.test
  vale desde                2026-04-23 09:00
  vale hasta                2026-08-02 09:00
  lo firmó                  Autoridad del club

Caso E
  el cliente pide           reservas.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   turnos.remo.test
  vale desde                2026-05-22 09:00
  vale hasta                2026-06-14 07:00
  lo firmó                  Autoridad del club

Caso F
  el cliente pide           reservas.remo.test
  su reloj dice             2026-06-14 09:00
  confía en                 Autoridad del club
  el certificado nombra a   turnos.remo.test, reservas.remo.test
  vale desde                2026-04-19 09:00
  vale hasta                2026-07-30 09:00
  lo firmó                  Autoridad del club
```

> **Source:** the handshake messages are read in §2 of [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html). The scripts’ options, in the [openssl-req](https://docs.openssl.org/3.5/man1/openssl-req/) and [openssl-ca](https://docs.openssl.org/3.5/man1/openssl-ca/) manuals. `curl`’s, in [SSL CA Certificates](https://curl.se/docs/sslcerts.html). That `.test` is reserved for testing, in §6.2 of [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). All of them are only linked. The lab and the cases are our own.
