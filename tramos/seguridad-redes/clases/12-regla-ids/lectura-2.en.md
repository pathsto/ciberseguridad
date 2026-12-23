---
original: 0c71a8136990
---
# Testing also what must not raise an alert (8 min)

A rule can be wrong in two ways:

- **False positive**: it raises an alert for something that wasn’t what you were looking for.
- **False negative**: what you were looking for happened and there was no alert.

If you only test it with the case that inspired it, you see neither. A rule that raises an alert for **everything** gets that one right too. That’s why the test table is written **before** running the rule and has two kinds of cases: the ones that have to raise an alert and the similar ones that must not.

> **Source:** the two definitions are a summary of [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), end of §2.2, by Karen Scarfone and Peter Mell, NIST, public domain in the United States. Changes: a summary in our own words and our own cases. The guide talks about malicious activity; here we use them for anything the rule looks for.

## The same text, somewhere else

**Fictional case.** At the rink there’s a page left over from when the system was installed, `/prueba`, that nobody should use. The question is whether someone at the front desk requests it from `turnos` over unencrypted HTTP.

The easiest thing is to look for the text anywhere, in both directions. Look at what happens when the rule is told **where** to look:

| Capture | `content:"/prueba"` | With `http.uri` before it | And with `startswith` after it |
| --- | --- | --- | --- |
| Requests `/prueba` | alert | alert | alert |
| Requests `/prueba?pista=2` | alert | alert | alert |
| Requests `/ayuda`, and the response says “Sacar /prueba” | **alert** | no | no |
| Requests `/fotos/prueba` | **alert** | **alert** | no |

- `http.uri` looks only at what is requested: the path and what comes after the `?`. It doesn’t look at the response, the headers or the body.
- `startswith` goes after a `content` and requires the text to be at the **start** of that place.

The false positives are in bold. The first rule would have looked perfect with the first two rows.

> **Reference only:** [HTTP Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/http-keywords.html), §8.12.3, and [Payload Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/payload-keywords.html), §§8.7.1 and 8.7.4. Paraphrase. The results are from Suricata 7.0.10 with our own captures.

## One similar case for each part

How do you choose the cases that must not raise an alert? Take the request that must, and change **a single thing**. If the rule stays silent, that part is doing its job. If you change three things at once and it stays silent, you don’t know which one silenced it.

| Part of the rule | Case that tests it |
| --- | --- |
| The source network | The same request, from a computer in administration |
| The server | The same request, to another server |
| `http.uri` | Another request, with the text in the response |
| `startswith` | ______ |

Complete the last one before going on.

## What travels encrypted

If the same request travels over HTTPS, the rule raises no alert. It’s not because it ruled the request out: **it can’t read it**. The sensor sees the addresses, the ports and the start of TLS, but not the path.

In the test table it goes as “no alert”, and next to it you write something else: **this rule doesn’t say whether someone requested the page over HTTPS**. For that you have to look where the request is already decrypted, for example in the server’s own log.

> **Source:** on encrypted traffic, SP 800-94, §4.3.3.4, under the same terms. Changes: a summary in our own words.
