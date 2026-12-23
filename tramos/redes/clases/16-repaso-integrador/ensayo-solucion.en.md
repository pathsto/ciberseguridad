---
original: 35b3b7331164
---
# One answer for the rehearsal

You don’t need to have used these words. See whether you said the idea. The output is from `diagnostico.py`.

**1. The capture.** `guardia` asks to open a connection and gets a RST. The SYN carried no ACK, so the RST goes with `seq 0` and with `ack` 1000 + 1, because the SYN occupies one number. The note is wrong: the request went to `10.160.10.1`, which is **`r1`**, not `camas`. The TTL of 64 fits with that: nobody subtracted from it. Most likely nobody on `r1` is listening on 7700. About `camas` we know nothing, because nobody ever asked it. *(Class 8; who `10.160.10.1` is, class 4)*

**2. The first fault.** No reply, and nothing went by on `camas`:

```text
10.160.20.14, puerto 7700: sin respuesta
(no pasó nada por ahí)
```

Two causes: `r1` drops the request, or `camas` receives it and its reply is lost. Capturing on `camas` separates them: with the first there’s nothing to see, with the second you see the SYN come in. There’s nothing to see. On `r1` there’s a rule that accepts exactly that request, and **before it** another that drops everything going to `10.160.20.0/24`. The first one that matches decides.

Repair: remove the one that drops, or move it below the one that accepts. Widening the one that accepts is no use, and neither is changing the policy. *(Class 14)*

**3. The second fault.** Connection refused:

```text
10.160.20.14, puerto 7700: conexión rechazada
```

The request no longer gets lost: a RST came back. To find out whether it reached `camas` and who sent it, the capture on `camas`:

```text
IP (ttl 63) 10.160.10.21.41000 > 10.160.20.14.7700: Flags [S], seq 1000, length 0
IP (ttl 64) 10.160.20.14.7700 > 10.160.10.21.41000: Flags [R.], seq 0, ack 1001, length 0
```

`camas` sent it. Most likely nobody is listening at that address and port: the program is off or it’s listening on another address. It could also be a filter on `camas` itself. `mostrar $R camas` settles it: it has no rules, and it says `escucha 127.0.0.1:7700` (listens): it only serves requests made from the same machine. On a real machine you’d look with `ss -ltn`, and at the rules with `nft list ruleset`.

Repair: `escucha 10.160.20.14:7700 http`. `0.0.0.0:7700` and `*:7700` are also valid. Afterwards it opens, and the checker has nothing to report: *(Class 8)*

```text
200 OK. Contestó 10.160.20.14
refugio: se cumplen todas las filas y no pasa nada de más.
```

**4. The change.** It still opens, and nothing that gets through changes. The request matches the rule that accepts it earlier, and the replies match the first one. What that line now drops was already being dropped by the policy. The checker answers the same. If in point 2 you moved that rule down, you already had it there: it’s the same answer. *(Class 14)*

**5. Your project.** There’s no single answer. Make sure you named a decision, the reason and a result that would make you change it. *(Class 15)*

**Follow-up questions.**

- The table doesn’t allow `ping`, so it doesn’t answer whether the page works or not. It gives the same with either of the two causes. *(Class 5)*
- That everything else is still closed, for example another port on `camas`; that it works from another machine on `puerta`, and that it still works after a restart. *(Class 15)*
- Because in the capture taken on `camas` you can see it go out. With `guardia`’s alone it would be an inference from the TTL: the router could have sent it, with `camas`’s address. *(Classes 8 and 15)*

## List for comparing

| What | Did you say it? Copy the sentence |
| --- | --- |
| Whose address answered, in point 1 | |
| Where `seq 0` and `ack 1001` come from | |
| Two causes for the silence and a test that separates them | |
| What you expected, **before** each command | |
| Why the rule that accepts never got looked at | |
| That “refused” was progress, and why | |
| A test of who sent the second RST | |
| The prediction in point 4 and its reason, **before** testing | |
| A decision of your own and what would change it | |
| The answer to a follow-up question, with its reason | |

The empty rows tell you what to rehearse again.

## Repeating it with another case

You need a network that fails for a reason you don’t know. **With someone else:** have them copy your repaired `trabajo/refugio.txt`, change two values in the `camas` block or in the rules on `r1` and not tell you which. You start with the request. **Without anyone else:** change just one yourself, chosen with a die, and write down the exact message and what would be seen on `camas` before you run anything: 1 or 2, the prefix of `camas`, to `/16`; 3 or 4, its default route, to `10.160.20.2`; 5 or 6, the port in the rule, to 7701. If you get the message right and the capture wrong, carry on from there.

With your project built, the closest thing to the final practice is to break two things on your virtual machine, on a copy, chosen with a die or by someone else, if you like.

With another case, use only the rows of the list that apply to it: the ones about `seq 0` and the RST, for example, don’t apply if none came back. When none of the rows that apply is left empty, the oral is done. You decide. All the material is our own.
