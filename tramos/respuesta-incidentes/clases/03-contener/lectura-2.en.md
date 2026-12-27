---
original: f8bef77cba4b
---
# The one that is enough, not the biggest (8 min)

With the damage in front of you, you feel like unplugging everything, or like touching nothing until you understand. Both can be a mistake.

## First, two questions

1. **Is the damage going on now?**
2. **What is still to be damaged: could it be repaired?**

| | It can be repaired | It can't be repaired |
| --- | --- | --- |
| **It goes on** | Collect what the measure is going to take away, and then stop it | **Stop it first.** What is lost gets noted |
| **It is over** | Collect calmly. If you are going to cut something, say what you gain | The same |

A file that went out to the internet doesn't come back. A programme time changed in a draft does. That is why **waiting to collect evidence isn't valid when the damage goes on and can't be repaired**: someone else pays for every minute of evidence.

Some tasks take seconds, such as getting the list of connections. If someone gets it while another person cuts, better. What isn't valid is for the cut to wait for it.

## Then, where the damage passes through

A measure stops the damage only if it cuts **the path** the damage takes:

- **an agent's steps:** pause it;
- **an account someone is using:** suspend it;
- **a connection from the machine to the internet:** cut outbound traffic;
- **the network, in any direction:** isolate;
- **the machine itself:** a program that works on files on that disk doesn't need the network.

If the damage goes on after the measure, the path was another one. It doesn't mean you have to do more of the same.

## And among the ones that are enough, the one that costs least

NIST asks you to think beforehand about what each measure does to the work. Its example is taking a critical system out of service for hours to copy its disk. CISA, the United States cybersecurity agency, names three things to compare: which services go down, how long the measure lasts and how much it stops, and what it does to the evidence.

If two measures stop the same thing, choose the one that leaves fewer people without work and takes fewer traces.

## Two guides that don't agree

RFC 3227 asks you not to shut down until you have finished collecting evidence. The guide by PagerDuty, a company that handles outage alerts, says to stop the attack as quickly as you can, by whatever means, and mentions shutting down the servers.

They are looking at different things. The RFC is about how to collect evidence; PagerDuty, about an attack under way. The table above says when each one weighs more.

The RFC adds a warning: disconnecting a machine may trigger a program that wipes traces when it notices it has lost the network. Cutting is still right if the damage can't be repaired, but afterwards you have to look at what is happening inside.

## To complete

**Fictional case.** Three things are happening in a print shop:

| What is happening | Measure | Why that one |
| --- | --- | --- |
| An agent publishes one wrong price a minute | Pause it | The damage is its steps |
| Someone logs in with the manager's account and deletes orders that have no copy | Suspend that account | The damage comes in there, and the orders don't come back |
| The till computer is copying sales to another computer in the same shop. Someone suggests cutting its outbound internet traffic | Isolate it | … |

Complete the last reason on your sheet, in one sentence. The answer is at the end of the practice solution.

> **Source:** the effect of each measure on the work and the example of the critical system, from §3.1.3 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) by NIST, public domain in the United States. Stopping it as quickly as possible, from [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: paraphrase. **Link only:** what CISA compares, from “Containment”, page 14 of its [Playbooks](https://www.cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf); not shutting down before finishing and the warning about disconnecting, from §2.2 of [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), by Brezinski and Killalea. The two questions, the paths and the print shop are our own.
