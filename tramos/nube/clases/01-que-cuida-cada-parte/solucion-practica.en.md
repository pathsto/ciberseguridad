---
original: eca8bd13ef99
---
# Solution: four services, twelve situations

Your words may be different. What you compare is the task, whose it is and what supports it. The sources are named like this: **MS** is Microsoft's page; **NIST**, SP 800-145; **C1 to C5**, the summary of what was contracted.

## 1. The two sources

1. Data, endpoints (the devices people get in from), accounts and access management.
2. Customer data, configurations and settings, and identities and users.
3. That the page is illustrative guidance: it doesn't give legal conclusions or change the terms of an agreement.
4. In IaaS: “has control over operating systems, storage, and deployed applications”. For PaaS and SaaS it says that the customer doesn't manage or control the operating systems.
5. Microsoft names Azure Disk Storage, a disk for virtual machines, under IaaS, and Azure Storage under PaaS. NIST names storage among the things contracted in IaaS. **It isn't that one of them is wrong:** “storage” can be a disk for your machine or a service that comes already set up. The class uses the second.

## 2. The table

| Task | Virtual machine (IaaS) | Managed database (PaaS) | Storage (PaaS) | Email (SaaS) | Microsoft's row |
| --- | --- | --- | --- | --- | --- |
| Updates the operating system | **Us** | Provider | Provider | Provider | Operating system |
| Configures access | Us | Us | Us | Us | Identities and users; configurations and settings |
| Looks after the data | Us | Us | Us | Us | Customer data |
| Answers for the building | Provider | Provider | Provider | Provider | Physical datacenter, hosts and network |

**Only one row changes:** the operating system. In the full table others change, such as applications and network controls. Access and data never change: that is why “now the provider takes care of it” leaves exactly those two undone.

No line from C1 to C4 contradicts the table.

## 3 and 4. The twelve decisions

| No. | Task | Whose? | Row and source | We check | We ask for |
| --- | --- | --- | --- | --- | --- |
| 1 | Close public access to that copy | **Us** | Access, storage. MS: configurations and settings. C3 | The settings, and that its address no longer opens in a window without a session | Whether there is a record of who downloaded it, when the dashboard doesn't show it |
| 2 | Replace the disk | **Provider** | Building, storage. MS: physical hosts. C3 | That the files open. It says nothing about the disk | Confirmation of the change, and what they did with the disk they removed |
| 3 | Close the account | **Us** | Access, email. MS: accounts. C4 | The list of accounts, and that this one no longer gets in | Nothing |
| 4 | Install the fix | **Us** | Operating system, virtual machine. MS: operating system, IaaS. NIST: IaaS. C1 | The list of pending updates, inside the machine | Nothing |
| 5 | Install the fix | **Provider** | Operating system, database. MS: operating system, PaaS. C2 | Nothing, or what the dashboard reports | Which version is running and since what date |
| 6 | The contract is missing | **Question** | C3 doesn't mention what is deleted, and C5 warns there is more | Nothing else: the dashboard has already been checked | The question below |
| 7 | Provide a healthy machine. Install the system, the program and its configuration on the new machine | **Both** | Building: provider. Operating system, virtual machine: us. C1 | That the catalogue opens and searches properly | Confirmation that the machine was replaced |
| 8 | Close the door and review who went through | **Provider** | Building. MS: physical datacenter | Nothing | What they reviewed, what they found and whether it affected our machines |
| 9 | Remove that permission | **Us** | Access, database. MS: access management. C2 | Its permissions. And with the agent's identity: loans are rejected and the catalogue can still be read | Nothing |
| 10 | Install the fix. Limit where connections come from | **Both** | Operating system, database: provider. Access, database: us. C2 | The list of addresses, and that it doesn't connect from another one | Which version is running and since what date |
| 11 | Decide whether to keep it, and delete it or note what it is for | **Us** | Data, storage. MS: data | Who opens it, if known, and that it is gone if it is deleted | Nothing. Or whether it remains in the provider's copies after deleting it |
| 12 | The contract is missing | **Question** | C4 doesn't mention the logs, and C5 warns there is more | The last 30 days, which aren't enough | The question below |

That makes five for us, three for the provider, two for both and two questions.

### The two questions

- **6:** “For the file storage we contracted, how long do you keep what is deleted, and how do we ask for it back?”.
- **12:** “For the email we contracted, how long do you keep an account's sign-ins, and how do we ask for September's?”.

Any question counts if it names the service, the event and a period, or whether it is included.

**What if you put “us” in 6, because the data is ours?** It is true that deciding whether there was another copy was the Network's task. But what has to be achieved is something else: knowing whether the provider still has it. That doesn't come from any row. **And if you put “provider” in 12?** It may have them and it may not be obliged to hand them over: the case doesn't tell you.

### Where it is easy to hesitate

- **1 and 9 aren't the provider's**, even though the storage and the database are. It offers the permission; the Network chooses who gets it.
- **2 and 5 aren't ours**, even though our data is inside. We have no way to change a disk or get into that system.
- **4 and 5 are the same fix** and have different owners. What changes is the type of service.
- **7:** if instead of “operating system” you put “data”, “access” or Microsoft's “applications” row for the Network's part, that also counts. What doesn't count is “both” without saying what each one does.
- **11 isn't about access.** The spreadsheet is already private. The question is whether it has to exist.
- **5 and 10:** if you put the dashboard under “We check”, it counts if you made clear that it is what the provider reports.

Asking for something extra isn't wrong, if you say what for. What needs correcting is treating as checked something you were only told.

## 5. The car service cooperative

- **a, the provider's.** The virtual machine is IaaS, and the table would say “cooperative”. But the contract says something else, and the contract counts. The fixes are from 10 February: they had to be there on 2 March, and failing that, on 6 April. The cooperative can **check** it on the machine, because it can get in there. It has to **ask** for them to be installed and why they are missing. If you put “both” because complaining is up to the cooperative, that also counts.
- **b, the cooperative's.** The program is its own. In the full table it is “applications”, which in IaaS is the customer's, and the contract only talks about the operating system. It is **checked** with two test accounts: neither should see the other's trips. There is nothing to ask for.
- **c, the cooperative's.** It is access. It is **checked** with the machine's list of accounts and by seeing that Ramón's no longer gets in. There is nothing to ask for.
- **d.** The contract backs **one** part: the operating system fixes. It doesn't back “your machine's security”, which also includes **b** and **c**. And being promised doesn't show that it was done: **a** shows that it wasn't.

A possible message:

> As of 15 April, our virtual machine is missing operating system fixes published on 10 February. Under the contract, they had to be installed on 2 March. What day will you install them, and why wasn't it done in March or April? Also: does the management include anything beyond those fixes? If so, where is it written?

> **Sources:** [Microsoft](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and NIST, [SP 800-145](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf), public domain in the United States. Changes: paraphrase and application to invented cases. Why to ask what was done with the disk: data can sometimes be recovered from a broken one, §4.7 of [SP 800-144](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-144.pdf), page 31.
