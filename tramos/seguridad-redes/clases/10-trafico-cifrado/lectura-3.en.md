---
original: c6cc85e24af5
---
# Choose the missing record, not all of them (8 min)

You can already separate what is proven from what is missing. Now you have to decide whether it’s worth getting, and where from.

## Three jumps people make without meaning to

| What you have | What gets written on top | What would decide it |
| --- | --- | --- |
| Many bytes going out | “It uploaded a file” | The log of the program that sent it, or of the server that received it |
| An account in a log | “That person did it” | Who was at the computer: shifts, or the person themselves |
| A size almost equal to a file’s | “It sent that and nothing else” | Which other programs used that connection |

In all three, the first column is a good clue. The mistake is skipping the word “compatible”.

## The data before it is encrypted

A sensor watches from outside. The computer itself is in a different position: it knows which file it sent before it gets encrypted. The log of **one program**, such as the backup program, can give the name, the time and whether the server accepted it. The server that receives it may also know.

To choose between several records, three questions, in this order:

1. **Which claim do I want to decide?** Write it down before looking at options.
2. **Which record answers it?** If it doesn’t answer it, how much it collects doesn’t matter.
3. **Of the ones that answer it, which holds the least data about people?** Fewer computers, fewer fields and fewer days. What isn’t collected can’t leak or be used for something else.

> **Reference only:** programs that watch on the device itself, before encryption, in [§4.1.1 of RFC 8404](https://www.rfc-editor.org/rfc/rfc8404.html#section-4.1.1). Collecting only what is needed, in [§6.1 of RFC 6973](https://www.rfc-editor.org/rfc/rfc6973.html#section-6.1). Paraphrased; the three questions are our own.

## Decrypting in the middle

There is another option: a device that cuts the connection, decrypts it, looks at it and encrypts it again. So that browsers don’t complain, you have to install on every computer a certificate for an authority of your own, the one that signs for all sites.

| | One program’s log | Decrypting in the middle |
| --- | --- | --- |
| What it collects | The chosen fields of that program | Everything that passes: passwords, messages, medical appointments |
| What has to change | One program’s configuration | What every computer trusts |
| If someone gets in there | They see those fields | They can read and change everyone’s traffic |
| Who checks the server | The computer itself | The device in the middle. The computer only checks that device |
| What stays unanswered | What that program doesn’t log | Who was at the keyboard, or whether the file can still be opened |

There are organizations that do it after assessing the risk, sometimes because they need to inspect content. CISA, the United States cybersecurity agency, warns that many of those products did not properly check the server’s certificate, and that the person using the computer doesn’t find out. To answer a question about **one** file on **one** computer, there is almost always something smaller.

> **Reference only:** [HTTPS Interception Weakens TLS Security](https://www.cisa.gov/news-events/alerts/2017/03/16/https-interception-weakens-tls-security), by CISA, from 2017. Paraphrased. The comparison with one program’s log is our own.

## Decide without help

**Fictional case.** At the sign factory, a customer says they never received the sketch. The flow shows 2 MB going out, at the right time, to the delivery service. The manager proposes decrypting the whole factory’s traffic “so it doesn’t happen again”.

Before the check, write down which claim has to be decided, which record answers it and what you would tell the manager.

## To take with you

- Proven: a line shows it. Compatible: a line points to it and allows another explanation. Without evidence: none speaks to it.
- That nothing contradicts an idea doesn’t make it a clue.
- With ECH, the name you see may be the provider’s. With a proxy, the source you see may be the proxy’s.
- First the question, then the record that answers it with the least data about people.
