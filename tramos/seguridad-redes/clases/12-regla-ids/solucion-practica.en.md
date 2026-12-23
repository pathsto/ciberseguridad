---
original: 8bbc5ddbe9d9
---
# A reference solution

The alerts are from Suricata 7.0.10, the one in Debian 13. If yours says something else, what you saw counts: write it down, with the version, and look for the cause.

## 1. Set up and read the format

- **The port doesn’t decide the protocol.** The page says “the port does not dictate which protocol is used in the communication”. That’s why an `http` rule with port `any` finds HTTP on 8080.
- **There’s no `<-`.** “There is no 'reverse' style direction, i.e. there is no <-.” For what goes from the server to the client you write the server on the left, and combine it with `to_client` in `flow`.
- **The order counts.** “Rule options have a specific ordering and changing their order would change the meaning of the rule.”
- **A whole network except one host:** `[10.0.0.0/24, !10.0.0.5]`. The brackets group and the `!` makes an exception.
- **The example rule.** Action, `alert`. From `$HOME_NET`, any port, to `$EXTERNAL_NET`, any port, in that direction. Established connection, towards the server. It looks for `GET` in the method and `rule` in what is requested. The question: does any of our own hosts request, over HTTP and towards the outside, something that contains “rule”? `$HOME_NET` and `$EXTERNAL_NET` are names defined in the configuration.

**What this doesn’t show:** that the example rule is any use on your network. It’s there to learn the format.

## 2. The test table

| | Source | Destination | Request | Where the text is | Is the answer to the question yes? |
| --- | --- | --- | --- | --- | --- |
| 1 | Work | `pedidos:80` | `/ayuda` | In the response | No: nobody requested it |
| 2 | Work | `pedidos:80` | `/interno/respaldo` | At the start of what is requested | **Yes** |
| 3 | Work | `pedidos:8443` | Can’t be read | Can’t be seen | No: it isn’t unencrypted HTTP. Whether the path was requested over HTTPS is unknown |
| 4 | Work | `archivo:80` | `/interno/respaldo` | At the start of what is requested | No: that server is the right one |
| 5 | Work | `pedidos:8080` | `/interno/respaldo?dia=lunes` | At the start of what is requested | **Yes**, even though the reply was 404 |
| 6 | Work | `pedidos:80` | `/buscar?texto=/interno/respaldo` | After the `?` | No: it searched for that text |

The different one is **3**. The question is about unencrypted HTTP, so the rule has to stay silent. Next to it goes something like: “if someone requested the path over HTTPS, this rule doesn’t say so; look at the log on `pedidos`”.

**What this doesn’t show:** that these six cases are all the ones on the network.

## 3. Your rule

```text
alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"Pedido a la ruta vieja de respaldo"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1000100; rev:1;)
```

It raises alerts on 2 and 5. What silences each of the others:

| Capture | Part |
| --- | --- |
| 1 | `http.uri`: the text is in the response. Also `to_server` and the direction |
| 3 | `http`: Suricata recognizes TLS, not HTTP |
| 4 | `10.12.2.20`: it’s another server |
| 6 | `startswith`: the text is there, but not at the start |

There are other rules that also get the six right. We tested them:

- ports `[80,8080]` instead of `any`: it wouldn’t see another port opened later;
- `$HOME_NET` as the source: on Debian it includes all the private networks, so it also watches the factory’s other networks;
- `alert tcp` with `content:"GET /interno/respaldo"` and `startswith`: it only sees that method, and gave **two** alerts for the same request;
- without `flow`: on these captures it makes no difference, because `http.uri` already forces Suricata to follow the connection and read the request. Writing it makes the intention clear.

The most common mistakes:

- **The last semicolon is missing.** Suricata says `no terminating ";" found`.
- **`http.uri` after the `content`.** With `startswith` right after it, it says `startswith needs a preceding content option`.
- **Without `http.uri` and with `startswith`.** It can be read, and it never raises an alert: it looks at the start of what the client sent, and `GET` is there.
- **An extra `endswith`.** It misses 5, which ends in `?dia=lunes`.

**What this doesn’t show:** that the rule is the best one, or that it will be right with traffic you didn’t test.

## 4. Three candidates

| Rule | Alerts on | How many | What’s in it |
| --- | --- | --- | --- |
| A | 1, 2, 4, 5 and 6 | 5 | Looks for the text anywhere, in any direction and on any server. It’s only silent on the encrypted one |
| B | 2 and 6 | 2 | Misses 5 because of the port and raises an extra alert on 6 |
| C | 2 and 5 | 2 | Gets the six right |

- **Counting isn’t enough.** B and C give two alerts, the expected number, and B is wrong twice: it’s missing one and has one too many. You have to look at **which ones**.
- **A on capture 1.** The source is `10.12.2.20:80`, the server: the text travelled in its response. Reading that alert as “`pedidos` requested the path” would be backwards.
- **The fix for B** is two changes: port `80` to `any` (5 tests it) and adding `startswith` after the `content` (6 tests it). It ends up the same as C.

**What this doesn’t show:** that A is never any use. In the next part it sees something that C doesn’t.

## 5. Two more captures, and the word `drop`

| | Is the answer to the question yes? | C | What it is |
| --- | --- | --- | --- |
| 7 | No: it requests the guide, `/interno/respaldo-guia` | Alert | False positive. `startswith` doesn’t say where the path ends |
| 8 | Yes: it requests the old path | Silent | False negative. The opening is missing, and Suricata didn’t pick up the connection |

In C’s `eve.json` for 8 there isn’t a single `http` event: Suricata never got to read the request as HTTP. Rule A does raise an alert there, because it looks for text in any packet. With the option `stream.midstream=true`, C raised one too.

**What to do about 7.** There’s more than one good decision:

- **Add an exception**, after `startswith`: `content:!"/interno/respaldo-guia"; startswith;`. The `!` requires the text **not** to be there. We tested it: it’s silent on 7 and still raises alerts on 2 and 5. You no longer see anything that starts with that path, including a new page someone names that way.
- **Leave it.** If the guide is opened once a month, reading that alert costs little. What you lose is some attention.

**With `drop`:**

- Reading a copy, `action` says `allowed`. The alert comes out at packet 7 and has `status` 200: the server had already replied.
- With `--simulate-ips` it says `blocked`. It’s decided at packet 4, the request, before any response. That’s why there’s no `status`.

**The note for the factory**, for example: “To block, Suricata has to be inline between the work network and the servers. With today’s rule, whoever opens the guide in capture 7 is left without a page, and if Suricata stops, depending on how it’s configured, it may cut the traffic off or stop watching. First I’d leave it raising alerts for a few weeks, review each one and look at what it would have blocked. Maybe it isn’t needed: removing the old page from `pedidos` solves the problem without a rule.”

**What this doesn’t show:** what would happen truly inline. `--simulate-ips` changes Suricata’s decision about a file; there’s no host waiting on the other side.

## 6. The round and the workshop

**Round 3:** only `d`. `/precios-mayoristas` starts with `/precios`, and the rule asks for nothing more. `a` has the text in the response; `b` comes from another network; `c` has it in the body; in `e` it isn’t at the start; `f` is encrypted. In the other rounds the captures change. If `check.sh` says “ronda: todo coincide”, you read the rule correctly.

**On which requests the workshop’s rule raises an alert:**

| | Alert? | Why |
| --- | --- | --- |
| 1 | Yes | It meets everything. The source is `any`, so it includes the design computer |
| 2 | Yes | It meets everything |
| 3 | No | It goes to 8080, and the rule asks for 80 |
| 4 | No | The method is `GET` |
| 5 | Yes | `/moldes` is in the path, and nothing requires it to be at the start |
| 6 | No | It’s encrypted, and to another port |

**Verdict:**

1. **Wrong.** There are three alerts, but 1 is from the authorized computer and 5 goes to another path. Besides, 3 is missing: it wasn’t allowed and there was no alert. Among the readable requests, two pattern changes weren’t allowed: 2 and 3.
2. **Wrong.** `allowed` says that Suricata didn’t stop the packet. And in this case only the design computer may change a pattern: request 2 came from another one.
3. **Wrong.** The sensor receives a copy, so `drop` stops nothing. And the 200 response shows that the server answered it.
4. **Evidence is missing.** It can’t be read. The server’s log knows.

**The corrected rule**, for example:

```text
alert http [10.14.1.0/24,!10.14.1.5] any -> 10.14.2.9 any (msg:"Molde cambiado desde otro equipo"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/moldes/"; startswith; sid:1000031; rev:2;)
```

The brackets group and the `!` makes an exception: that whole network except the design computer. We tested it with six captures like the ones in the table and it raises alerts on 2 and 3.

**Two more tests**, for example: a `PUT /moldes/15` from `10.14.1.30` that gets a 403, which has to raise an alert because the question is about the request; and a `PUT /planos/7` from `10.14.1.18`, which must not.

**Block tomorrow?** With this rule, no. It would stop the design computer and the changes in 5, which nobody said were wrong, and it would let 3 through. With the corrected one, not right away either: the sensor receives a copy, and it still has to be watched for a while during normal work. The most direct thing is for the server itself to accept changes only from whoever should make them.
