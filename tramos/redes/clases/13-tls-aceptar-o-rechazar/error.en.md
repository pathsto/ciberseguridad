---
original: 0c5ed4127bcd
---
# The guide for the next person in charge

Fictional case. The person who looked after the rowing club’s servers is moving away and leaves this guide. The servers are like the ones in the lab: they use TLS 1.3 without ECH, they read their certificate once, when they open, and the clients always check authority, date and name. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a lab command and what you expect it to give. No test needs verification to be turned off. For the correct ones, write what supports them.

Writing the command and what you expect is enough. If you want to run it, set everything up again with `bash autoridad.sh`, copy the `export` line and open the server.

> **Guide to looking after the club’s servers**
>
> 1. Someone who copies the wifi’s packets can read the name the tablet asked for, but not the certificate the server answered with.
> 2. A certificate for `*.remo.test` works for `turnos.remo.test` and not for `hoy.turnos.remo.test`.
> 3. If the client reports that the name doesn’t match, the date and the authority are already fine: correcting the name is enough.
> 4. The same certificate can be accepted by one machine and rejected by another at the same moment, without anyone touching the server.
> 5. After replacing the certificate file, the proof that it’s right is seeing the new dates with `openssl x509`.
> 6. When a client rejects the certificate, the server receives no HTTP request, even though the TCP connection opened.
> 7. Whoever copies the `reservas` certificate can’t pass themselves off as that server, because they lack the private key needed to complete the handshake.
> 8. In a rush, a client without verification can be used: the channel is still encrypted, and only our server reads the request.
> 9. Before adding an authority to the clients’ list you have to know whose it is, because they’ll accept what it signs for any name.

Whoever receives the guide will follow it to the letter: what you don’t correct, they’ll do.
