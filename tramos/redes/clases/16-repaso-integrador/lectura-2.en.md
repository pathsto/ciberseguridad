---
original: 00e74a624168
---
# One test at a time

## Four steps

1. **What I saw, from where, and from where it does work.** The exact message. A machine where it works is worth as much as one where it fails: what the two share is almost ruled out.
2. **Two causes.** If you write down only one, you’ll look for tests that prove it right.
3. **A test that gives a different result with each one.** Write both results **before** you do it. If you expect the same with both, don’t do it: it won’t tell you anything.
4. **One change and the same request.** The same machine, the same name, the same port. If you change two things at once and it works, you don’t know which one was needed.

## A worked case

Fictional case. An orchestra uploads recordings from `atril` (music stand) to `archivo` (archive). Text files arrive. Recordings start and then stall, with no error.

**Two causes:**

- **A.** Large packets don’t fit on one stretch of the path, and the notice that they are too big doesn’t come back.
- **B.** The program that receives them hangs after a while and stops reading.

| Test | With A | With B | Does it separate them? |
| --- | --- | --- | --- |
| upload another recording | it stalls | it stalls | no |
| an ordinary `ping` to `archivo` | it answers | it answers | no |
| `Recv-Q` for that connection, on `archivo` | zero or nearly: the large packets don’t arrive | high and still: they arrived and nobody reads them | yes |

They look at `Recv-Q` with `ss -tn` on `archivo`, while the upload is stalled: 0. That weakens B and supports A. To go further with A, a `ping` with DF and the size of the large packets: if it doesn’t get through and a smaller one does, there’s the stretch.

The 0 doesn’t prove A. It rules out that there was data waiting for that program **at that moment**. There could be another cause nobody wrote down.

## The message stays the same

This is when most time is lost. You changed something, repeated the request and it says the same. There are three explanations:

- the change had nothing to do with it;
- the change was necessary and **further along there is another fault** that gives the same message;
- the change was never applied: the program didn’t read the file again, or someone is answering with a stored copy.

“No reply” lends itself to the second, because many different faults end that way. To choose among the three, the message isn’t enough. See whether the request now gets **further** than before: a capture where it comes into the router and where it goes out, or on the destination machine, shows it.

And the change, does it stay? It depends on whether it has a reason of its own. If the plan or the permission table says it has to be that way, it stays, even if you see no difference. If you did it to try something, undo it before going on. What you don’t want is a network left full of changes nobody can explain.

## Once it works

“It works” means that one request worked, from that machine, along one path. Before you close the matter:

- repeat it from every network that has to be able to do it, and over IPv4 and IPv6 separately;
- check that what wasn’t supposed to get through still doesn’t;
- write down what was wrong, how you knew and what was left untested.

## To complete

Fictional case. A chess club moved its page to another server. From the club, `torneos.ajedrez.test` still gives the previous address.

| Test | Cause A: your resolver is keeping a copy | Cause B: nobody changed the record in the zone |
| --- | --- | --- |
| ask your resolver again, 20 seconds later | the previous address, with a TTL 20 lower | … |
| ask the authoritative server for that zone | … | … |

Fill in the three cells. Which of the two tests separates the causes? Think carefully about the first one: your resolver keeps copies in both cases.

> **Source:** that the notice about a large packet can get lost was covered in class 5; what `Recv-Q` counts, in class 8, and what an authoritative server answers, in class 11. The method, the tables and the cases are our own.
