---
original: 725c1d96a952
---
# What starts inside

## A filter that looks in one direction only

Fictional case. A workshop makes kites, and on one of its hosts, `agente`, an AI agent works. It reads the messages from people ordering kites and answers with a quote. The router has a stateful filter: it drops everything that starts outside and lets back in the replies to what starts inside.

A message arrives, written to trick the agent. It asks it to send the customer list to an internet address. If the agent obeys, what does the router do? Nothing: that connection **starts inside**.

An agent can take someone else’s text as an order, and OWASP’s guide on the subject says that today there is no reliable way to prevent it. What can be done is to shrink what that host reaches. Deciding where what leaves a network may go is called **egress filtering**.

The criterion is the same as for what comes in: drop everything except what was allowed on purpose. NIST’s firewall guide recommends it **for both directions**.

## By name or by address

The router sees packets: address and port. It doesn’t know that `198.51.100.20` is, today, the service that drafts quotes. To decide by name, you need something that receives the name: a **proxy**, an intermediary that makes the connection for the client.

With HTTPS, the program sends the proxy a request called `CONNECT`:

```text
CONNECT api.modelo.example:443 HTTP/1.1
Host: api.modelo.example:443
```

The destination is only a name and a port. If the proxy accepts, it looks up the address, opens the connection and from then on copies what goes and what comes, without interpreting it. That is a **tunnel**. Inside it, the program and the server speak TLS, which encrypts. So:

| The proxy knows | The proxy doesn’t know |
| --- | --- |
| which host asked, and when | which page or which operation it asked for |
| the name and the port it asked for | which text or which file it sent |
| which address it connected to and how many bytes went through | which account it logged in with |

That’s enough to have a list of allowed **names and ports**, and to log what happens.

## The proxy doesn’t force anyone

That a program uses the proxy is a setting. Another program may not have it, or may ignore it, and connect directly. What forces it is the router. For the `agente` host it leaves two paths and drops the rest:

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        iifname "agente" ip daddr 192.168.50.2 tcp dport 3128 accept    # al proxy
        iifname "agente" ip daddr 192.168.50.3 udp dport 53 accept      # al DNS del taller
        iifname "agente" ip daddr 192.168.50.3 tcp dport 53 accept      # al DNS del taller
    }
}
```

The comments say “to the proxy” and “to the workshop’s DNS.” `iifname` is the interface the packet comes in on, `daddr` the destination address and `dport` the destination port. The table is `inet`, which sees IPv4 and IPv6: whatever tries to leave over IPv6 falls to the policy, `drop`. It’s an example to read. It shows only the rules for this host, which is on a subnet of its own: if it shared a subnet with others, what it says to them wouldn’t go through the router.

The other path is the **DNS server**, the one that answers what address a name has. The program uses it to find the proxy. It has to be the workshop’s and not just any: in reading 3 you’ll see why.

## The worked case

The workshop’s proxy has this list: `api.modelo.example` on port 443 and `correo.barriletes.example` on 443.

| Request from the `agente` host | Who decides | Result |
| --- | --- | --- |
| to the proxy, `CONNECT correo.barriletes.example:443` | proxy | goes through: name and port are there |
| to the proxy, `CONNECT correo.barriletes.example:25` | proxy | no: the name is there, the port isn’t |
| to the proxy, `CONNECT otro.example:443` | proxy | no: the name isn’t there |
| directly to `198.51.100.20`, TCP 443 | router | no: it goes neither to the proxy nor to the DNS server, even if today it’s the model’s address |
| directly to `203.0.113.9`, UDP 53 | router | no: it’s a DNS server, but not the workshop’s |

They are two controls, and each one stops something the other doesn’t see. Without the router’s rule, the proxy’s list is dodged by going directly. Without the list, the router lets you reach the proxy and, through the proxy, anywhere.

Before the check, cover the table and say who decides in each row.

> **Source:** that there is no reliable prevention today and that it’s worth limiting what the model can do and reach, from [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: paraphrase. Deny by default in both directions and the outbound proxy, from §§2.1.5 and 4 of NIST’s [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), public domain. `CONNECT`, from §9.3.6 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), which is only linked. The case, the rules and the tables are our own.
