---
original: 2def1a90de82
---
# Solution: the soda siphon works report

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. A flow’s address doesn’t say which site was requested.** **Evidence:** `C06`. `oficina` asked for `catalogo-vidrio.example`, received `203.0.113.80` and connected half a second later. It’s the same address that `premio-sifones.example` has, and `oficina` didn’t ask for that other name anywhere in the log. **Minimal test:** look on `oficina`, for example in the browser history, for which site it opened at 12:02:31 UTC. You’d expect `catalogo-vidrio.example`. **What was needed:** not only searching the flows for the address in the warning, but also what that host had asked for before.

**5. Not appearing in the log isn’t not having asked.** **Evidence:** `F13` and `F14`, a conversation between `visita` and `192.0.2.53` on port 853, the usual one for encrypted DNS. Four seconds later `F15` starts, towards a site whose address it never asked for here. The log only has what reached the works’ own resolver. **Minimal test:** look in that host’s settings for which name server it uses. If it’s `192.0.2.53`, it did ask, and it asked someone else. **What was needed:** completing the sentence: “it didn’t ask **this resolver**.”

**8. The queried name is already data going out.** **Evidence:** each of the 24 names in the series carries a different 40-character label, and to answer for `fichas.example` the resolver asks its server. Whatever is written in the name gets there without `agente` connecting to anyone. **Minimal test:** find out which program made the queries and what it writes in that label, comparing it with the hashes of the files on the host. **What was needed:** remembering that the resolver talks to the world on behalf of everyone else. Careful: something having left doesn’t mean it’s serious. It may be a file’s hash.

## The ones that hold and look similar

- **1** and **7** talk about the same address and two different hosts, and both are right. 11:20:02 UTC falls in P3. The burst starts at 17:12:05 UTC, and falls in P6.
- **2** looks like 8, because both say there was no connection. Statement 2 stays with what the sensor saw (`C07`, and no flow from `10.7.1.40` to `203.0.113.80`). Statement 8 concludes from that that nothing left.
- **4** is right: `C01`, at 10:42:03, with TTL 3600. `F01` is one second later and `F09`, 43 minutes later, within the hour.
- **6** is right: `C09` and `F19`, three packets out and none back. It doesn’t say why.
- **9** is right: the logs get as far as the host. Who was using it is somewhere else.
