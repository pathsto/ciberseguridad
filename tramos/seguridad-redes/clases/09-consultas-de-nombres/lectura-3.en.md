---
original: 561f9796dab7
---
# What’s missing and what’s left over (9 min)

So far there was a question and you looked for the connection. Now, the two awkward cases: a connection with no question, and many odd questions with no connection.

## A connection with no question

A flow goes to an address that this host never asked for anywhere in the log. There are at least four explanations, and none of them is unusual:

| What may have happened | What you see in the logs |
| --- | --- |
| **The host’s cache.** It asked earlier and kept the answer while the TTL lasted | Perhaps an older query, outside the period you’re looking at |
| **A built-in address.** The program already has it and doesn’t need to ask | Nothing else |
| **Encrypted DNS with another server.** It asked one outside | A flow to that other server |
| **An incomplete log.** The resolver didn’t write it down, or part of it was lost | Gaps in the log, for every host |

The cache has another consequence: **counting queries isn’t counting visits**. With a TTL of one hour, ten connections can come from a single question.

**Encrypted DNS** protects the question on its way. With DoT and DoQ, two of its forms, the usual port is 853, and it shows in the flows. With DoH it travels over port 443, the same one the web uses: the port alone doesn’t tell them apart. In all three cases, if the server isn’t yours, your log doesn’t have the name. Whoever receives the question does have it: encrypting the path doesn’t hide it from them.

> **For reference only:** the ports of each form, in §§4.2.1 and 4.2.2 of [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf), from NIST. What the server still sees, in [§6.1.4 of RFC 9076](https://www.rfc-editor.org/rfc/rfc9076.html#section-6.1.4). Paraphrase.

## Many odd questions

Two shapes stand out in a query log. Both have boring causes and serious causes:

| Shape | An ordinary cause | A worrying one |
| --- | --- | --- |
| **A burst of names that don’t exist**: many `NXDOMAIN` in a row | A resolver that blocks names and answers that they don’t exist. Or a program that uses random names to test whether the network lies to it: Chromium has that test, which asks for three, but today it’s off by default and only runs if a policy turns it on | A malicious program that makes up names until it hits the one its owner registered. It’s called a *domain generation algorithm* (DGA) |
| **Long names, all different**, under a single domain | An antivirus that looks up each file’s hash, a short code computed from its contents: it writes the hash inside the name | A program that takes data out by writing it, piece by piece, inside the names |

The shape alone doesn’t separate the two columns. Another piece of data helps: which program asked, who owns the domain, whether the other hosts do the same, whether at some point a name did exist and there was a connection.

The last row changes something else. To answer for a new name, the resolver asks that domain’s server. In other words, the name has **already left** the network, even if the host never connects to anyone. That’s why “there are no flows going out” doesn’t prove that no data left.

> **For reference only:** the random names, in the [Chromium source code](https://chromium.googlesource.com/chromium/src/+/main/chrome/browser/intranet_redirect_detector.cc), and that the test is off by default, in [another file of the same project](https://chromium.googlesource.com/chromium/src/+/main/components/omnibox/browser/intranet_redirector_state.cc). The hash lookup, in [Team Cymru’s service](https://hash.cymru.com/docs_dns), which answers `NXDOMAIN` if it doesn’t know the file. The generated names, in [T1568.002](https://attack.mitre.org/techniques/T1568/002/), from MITRE ATT&CK. Data inside queries, in §4.2.4 of SP 800-81r3. Paraphrase.

## A log that talks about people

A list of queried names can reveal which illness worries someone or where they’re looking for a job. You keep it to answer specific questions, for a decided period and with limited access. If one host and ten minutes are enough to answer, there’s no need to open everyone’s day.

> **For reference only:** what the queried name reveals, in [§4.2 of RFC 9076](https://www.rfc-editor.org/rfc/rfc9076.html#section-4.2). Paraphrase.

## To decide without help

**Fictional case.** At the candle workshop, `10.9.1.44` made 200 queries in one hour. They’re names of 50 letters and digits, all different, under `respaldo.example`. It has no outbound flows at all. Someone suggests closing the case: “It didn’t connect to anyone.”

Before the check, write down what you’d answer and which piece of data you’d look for first. The answer is at the end of the practice solution.

## To take away

- A query proves that a question was asked. To say there was a connection you need a later flow, from the same host, to the address received.
- An address belongs to whoever had it **at that time**. First convert everything to UTC.
- A missing query has several explanations: cache, a built-in address, encrypted DNS or an incomplete log.
- The shape of a series says where to look, not what caused it. And a queried name can already carry data out.
