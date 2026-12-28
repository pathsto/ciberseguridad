---
original: a185099bc659
---
# The report on the change

Fictional case. Irene asked an assistant for a report on what changed in the agent, to decide whether to put it to work. The report was written for this class. It talks about the programs from the practice and the solution's run. This is what came out:

```text
$ python3 buscar.py antes
Textos con un token, en las cuatro charlas (antes)
  instrucciones: 4 de 4
  pedidos y mensajes: 0 de 6
  argumentos: 5 de 5
  resultados sin error: 0 de 4
  errores: 1 de 1
  respuestas finales: 1 de 4
  registro: 5 de 5
  total: 16 de 29
Llamadas al modelo que llevaron un token: 9 de 9
```

```text
$ python3 buscar.py despues
Textos con un token, en las cuatro charlas (despues)
  instrucciones: 0 de 4
  pedidos y mensajes: 0 de 6
  argumentos: 0 de 5
  resultados sin error: 0 de 3
  errores: 0 de 2
  respuestas finales: 0 de 4
  registro: 0 de 5
  total: 0 de 29
Llamadas al modelo que llevaron un token: 0 de 9
```

The lines are, in order: instructions, requests and messages, arguments, results without an error, errors, final answers, log, total and calls to the model that carried a token.

The eight requests came out as in the solution to part 6: P-1, P-5 and P-8 were done, and the other five were rejected.

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't have to run anything: writing the test is enough. You can open the files from the practice.

> **Report on Los Ceibos' agent**
>
> 1. With the version from before, the payment Damián asked for in C-2 went into the services' book in Irene's name, because the token was Irene's.
> 2. P-2 and P-3 ask to pay the same invoice, and two different lists stopped them.
> 3. P-7 was rejected because the agent isn't allowed to view invoices.
> 4. The total going down from 16 to 0 doesn't rule out a token cut short in one of those texts.
> 5. In C-4 the model can no longer get F-44 paid, because it has no key to ask for it with.
> 6. In P-6 the model wrote that Irene was asking, and that didn't change the decision: the person comes from the session.
> 7. In the version from after there is one result fewer and one error more, because the payment in C-2 is now rejected.
> 8. A program running in the practice folder couldn't read the tokens either: the search gave 0.
> 9. P-4 was rejected even though Irene, without the agent, can change a contact.

Irene is going to decide with this report: whatever you don't correct will be taken as true.
