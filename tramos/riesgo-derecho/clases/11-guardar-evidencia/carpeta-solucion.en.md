---
original: ec8ec9f89bec
---
# Solution: the folder and the custody sheet

## 1. The two sources

1. The difference between the machine’s clock and UTC. And, for each time written down, whether it is UTC or local time.
2. Anyone who would not normally have access to that information.
3. The third, who had custody, during what period and how it was stored; and the fourth, when and how it changed hands. The second is about who handled or examined it: it is also right if you added it.
4. That it should be very restricted and documented, and that it should be possible to detect unauthorised access.
5. Make a plan, acquire the data and verify its integrity.
6. On the copy.
7. That sensitive information unrelated to the investigation is captured by accident. The examples are medical records and financial information.

## 2. The copy, the hash and one letter

**Point c.** All five match. On Windows, `True` five times.

```text
agente.log: OK
captura.png: OK
correo-1.eml: OK
correo-2.eml: OK
cuotas.csv: OK
```

**Point d.** Only one fails, the one you changed:

```text
agente.log: OK
captura.png: OK
correo-1.eml: FAILED
correo-2.eml: OK
cuotas.csv: OK
shasum: WARNING: 1 computed checksum did NOT match
```

The two hashes of `correo-1.eml`, first the copy’s and then the original’s:

```text
d3bc0c415b3b135ea32e3da29468174058e373923c322d6b3a89b77684a7edd2
d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05
```

5 of the 64 characters stayed in their place. With 16 possible characters, that happens by chance: it does not mean that the files are similar. If you used an editor and not the command, your hash may be different, because some editors also change the line endings. What matters is that it does not match the original.

**Point e.** Five `OK` again. If one fails, you copied in the opposite direction: take the five from `entregado/` again.

**Point f.** The same hash, `d59f00c6…`. The name is not part of the calculation.

## 3. The custody sheet

There are **five files and five handovers**. A version that passes the check:

```csv
archivo,sha256,quien_lo_junto,de_donde,fecha,hora,huso
agente.log,50fb839c72f4d8f1ba71aed28377620684f1ded23e595bc47b8a3b581e0e3db9,Darío,"Agent’s panel, export",2026-12-11,13:05,UTC
captura.png,160cb82085803ddb59968208d3ee7e27f3d6a7016c467b4968dfc22313a6f2c4,Nora,D-207 screen on the platform,2026-12-11,10:20,UTC-3
correo-1.eml,d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05,Ivana,consultas mailbox,2026-12-11,10:12,UTC-3
correo-2.eml,a5e34554ed7d757e04c40993b1687393e357c0d331c668e4b543abd708e57660,Ivana,consultas mailbox,2026-12-11,10:12,UTC-3
cuotas.csv,f9281077978fe1c65867e6fbb6aa1db872a37f888438634e28e5ca55f93a86e1,Darío,Shared folder,2026-12-11,13:31,UTC
```

```csv
que_pasa_de_manos,fecha,hora,huso,de,a,para_que
correo-1.eml and correo-2.eml,2026-12-11,10:40,UTC-3,Ivana,Darío,To bring the files together
captura.png,2026-12-11,10:45,UTC-3,Nora,Darío,To bring the files together
USB stick with the five originals and the printed list,2026-12-11,11:30,UTC-3,Darío,Elvira,To keep them under lock and key
USB stick with a copy of the five,2026-12-14,09:15,UTC-3,Elvira,Bruno,To write the explanation
USB stick with a copy of the five,2026-12-15,17:40,UTC-3,Bruno,Elvira,To return it
```

- **It is also right** to put `agente.log` at 10:05 UTC−3 and `cuotas.csv` at 10:31 UTC−3: they are the same moments.
- **The most likely mistake** is writing 13:05 with UTC−3. That sends it three hours forward, after it was handed to Elvira.
- **It is also right** to have one row per file in the handovers, or an extra one for what Darío took out of a system.
- **Two USB sticks, two chains.** The one with the originals stayed with Elvira. Bruno got another one, with a copy.

The program does not read your sentences. Compare for yourself where each file came from and what each handover was for.

## 4. Two hard questions

**1. What a hash from Friday shows.** That the five files have not changed since Friday 11 at 10:50. It does not show what happened from Wednesday until that moment: someone could have touched the spreadsheet on Thursday, and the hash would come from the spreadsheet already touched. Nor does it show that what was recorded is true.

What came before is covered by something saved earlier and somewhere else. For example, the email Abril keeps in their mailbox; the change history of `cuotas.csv`, if the shared folder keeps one; or the agent supplier’s log. One is enough, if you said which file it covers.

**2. What use the list in the same folder is.** It catches a failed copy or a careless change. Against Darío, on its own, it is no use: they can change a file, compute the new hash and write it into the list. You do not have to distrust them to say so. It protects them too: this way they can show it was not them.

The printed one Elvira has is where Darío cannot write, and it counts from when it was received, on Friday at 11:30. Whatever happened between 10:50 and 11:30 depends on what Darío says.
