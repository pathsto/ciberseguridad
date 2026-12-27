---
original: c2194ad7766e
---
# Solution: one day of the log

Your words and your program can be different. What you compare is the event, the field and how far each sentence goes. The outputs are from this lab, with the program below.

## 1. The three pages

1. **Google.** Admin activity logs can't be turned off: “you can't configure, exclude, or disable them”. Data access logs come turned off, except in BigQuery, because they “can generate large volumes of data”. What is opened without an account doesn't generate logs: “don't generate audit logs”. And if a read fails for lack of permission, the email address of whoever asked may come redacted, unless it is a service account.
2. **AWS, the fields.** `errorCode` appears if the request returns an error. The note warns that some services put the error inside `responseElements`: a search that looks only at `errorCode` would take those as having gone through. With the console, the address is that of whoever uses it, not that of the web page's server.
3. **AWS, the storage.** Requests rejected for lack of permission appear, and so do those from people with no account: “requests that are made by anonymous users”. Those with an invalid credential don't.

## 2. The timeline

| Event | Time | Who | From | What | Result | Field |
| --- | --- | --- | --- | --- | --- | --- |
| r-01 | 12:38:20 | session `nahuel` | 203.0.113.24 | Leaves the log without file reads | done | `dataResources`, empty |
| r-05 | 14:02:11 | `role/asistente-consultas` | 198.51.100.40 | Takes the role `mantenimiento` | done | `roleArn` and `roleSessionName` |
| r-10 | 14:06:33 | session `asistente-consultas` | 198.51.100.40 | Asks to open `prestamos/` (loans) to anyone | **rejected** | `errorCode` |
| r-02 | 14:09:47 | session `asistente-consultas` | 198.51.100.40 | Turns the general block off | done | `PublicAccessBlockConfiguration` |
| r-06 | 14:11:20 | session `asistente-consultas` | 198.51.100.40 | Puts the same policy. **It becomes public** | done | `bucketPolicy`, line `ConsultaDePrestamos` |
| r-04 | 17:02:10 | session `nahuel` | 203.0.113.24 | Turns the general block on. **It is no longer public** | done | `PublicAccessBlockConfiguration` |
| r-14 | 17:06:45 | session `nahuel` | 203.0.113.24 | Removes the extra line | done | `bucketPolicy` |

Those seven can't be missing. r-07 and r-17, where Nahuel takes the role, are useful too, and so is r-08, at 17:20:15, where reads are recorded again.

It was public from 14:11:20 to 17:02:10. That is 2 hours, 50 minutes and 50 seconds. **Two** changes were needed: turning the block off and putting the policy. If you also counted taking the role, it is three requests. At 14:06:33 the policy alone was tried, and the `errorMessage` says why it didn't go through: the block doesn't allow public policies.

The most common mistake is writing 14:06:33 as the time it was opened: the `eventName` and the policy are the same as at 14:11:20. One field changes. The other is closing it at 17:06:45. That is when the line was removed, and the block was already covering it.

## 3. The session

1 and 2. Without the session name, the `arn` of r-06 ends in `mantenimiento/???`. **Two** are left: `copias` took the role at 13:58:40 and `asistente-consultas`, at 14:02:11. Both sessions were still open and go out through the same address. `eventTime` rules out Nahuel: the 12:31:05 session lasted an hour. `sourceIPAddress` points the same way: r-06 went out from the server and not from the library. On its own it isn't enough, because Nahuel could have logged in to the server. `catalogo-web` (web catalogue) is ruled out by the `errorCode` of r-12: it asked for the role and wasn't given it.

3. No. With the session in sight it is known that it was the agent, because r-05 shows that the agent took it. No field says who wrote to it, or whether anyone did.

4. There is more than one good answer. For example:

| What | Who puts it there | Where it is seen | How it is protected |
| --- | --- | --- | --- |
| `sourceIdentity`, with the person who made the enquiry | The agent's program, when taking the role | In `sessionContext`, in every request of that session | Limiting which values the role accepts. The program takes the value from whoever is logged in to the chat, not from what the person writes |
| One session per task, with the enquiry number as its name | The agent's program | At the end of the `arn` | Keeping, separately, which person made each enquiry. Without that other log, the number says nothing |

A role of its own for the agent separates the agent from `copias`, and doesn't say who asked it for something. It is a good measure for another question. **None of this helps with 16 March:** it wasn't recorded that day. For that you would have to look elsewhere, such as the agent's enquiry history, if it exists.

And a question the log raises without answering it: whether an agent that answers enquiries needs to be able to take a role that turns the general block off.

## 4. The eight statements

| | Verdict | Event and field, or what is missing |
| --- | --- | --- |
| 1 | A field shows it | r-06: `userIdentity.arn`, `eventName`, `requestParameters`, and it has no `errorCode` |
| 2 | A field contradicts it | r-06: `sourceIPAddress` is `198.51.100.40`, the server's |
| 3 | **Can't be known** | The reads between 14:11:20 and 17:02:10. They hadn't been recorded since 12:38:20 |
| 4 | **Can't be known** | The enquiries the assistant received, and from whom |
| 5 | A field contradicts it | r-10: `errorCode` says `AccessDenied` |
| 6 | A field shows it | r-01: `dataResources` empty, the `arn`, and an `eventTime` earlier than that of r-06 |
| 7 | **Can't be known** | The reason. Whoever did it can say, or a note or a written request |
| 8 | A field shows it | r-11: `accountId` is `anonymous` and `errorCode`, `AccessDenied` |

- **Number 3** is the hardest. It isn't false: perhaps nobody downloaded them. It isn't likely or unlikely either: there is nothing to say it with. **You can write:** “The bucket was public for 2 hours and 50 minutes. During that time reads were not being recorded, so we don't know whether anyone downloaded anything”. With people's data, that sentence means carrying on as if it had happened.
- **Number 4** may sound reasonable. **You can write:** “The assistant's session changed it; the log doesn't say who asked it to”.
- **Numbers 6 and 7** are about the same request. That it was made can be seen; what for, it can't. You can't write that it was to hide something either.

**The comparison.** The 09:15:40 request appears because reads of that bucket were being recorded at that time, and AWS also records those of someone with no account. From 12:38:20 they were no longer recorded, and they came back at 17:20:15. If they hadn't been turned off, the log would show whether there were downloads. With a provider that does what Google's page says, turning them on isn't enough: what is opened without an account doesn't generate an audit log.

## 5. The two searches

Gap 1:

```python
    return "errorCode" not in evento
```

Gap 2:

```python
    nombres = ("PutBucketPolicy", "DeleteBucketPolicy")
    return [e for e in eventos if e["eventName"] in nombres and salio_bien(e)]
```

Gap 3:

```python
    encontrados = []
    for e in eventos:
        if not salio_bien(e):
            continue
        if e["eventName"] in ("StopLogging", "DeleteTrail"):
            encontrados.append(e)
        elif e["eventName"] == "PutEventSelectors" and not archivos_elegidos(e):
            encontrados.append(e)
    return encontrados
```

With that, `python3 registro.py buscar red` gives:

```text
cambios_de_politica: 3
  r-16  13:20:10  PutBucketPolicy             assumed-role/mantenimiento/nahuel
  r-06  14:11:20  PutBucketPolicy             assumed-role/mantenimiento/asistente-consultas
  r-14  17:06:45  PutBucketPolicy             assumed-role/mantenimiento/nahuel
registros_apagados: 1
  r-01  12:38:20  PutEventSelectors           assumed-role/mantenimiento/nahuel
```

```text
The two searches (gaps 1 to 3)
fine   the 20 cases give what they have to give
```

**The cases.** The most useful ones are the similar ones:

| Search | Appears | Doesn't appear |
| --- | --- | --- |
| `policy` | r-06 | r-10, the same request rejected; r-15, which only reads the policy |
| `switched off` | r-01 | r-08, the same `eventName`, which turns reads on; r-13, which only looks |

A `GetObject` is also a case that must not appear, and it is valid. It teaches less, because almost any search would leave it out.

**With `salio_bien` broken**, r-10 is added, and the report would say that the policy changed four times.

**What the searches don't say.** Of the three changes, the one that opened the bucket is r-06, and to know it you have to look inside: a line with `"Principal": "*"` and `Allow`. r-16 is about another bucket and forbids deleting. And r-02 is missing, the one that turned the block off: it isn't a policy change and it was needed too. Whoever watches only policies sees half. They don't look for changes in the access lists either, or for the other ways of cutting a log down, such as no longer recording only the reads, or choosing fewer buckets.

## 6. What to record and where

**The cost per month:**

| Bucket | Reads in 30 days | Credits |
| --- | --- | --- |
| `red-calafate-planillas` | 36,000 | 7.20 |
| `red-calafate-copias` | 9,000 | 1.80 |
| `red-calafate-catalogo` | 5,400,000 | 1,080 |

**A choice that holds up:** spreadsheets and backups, for 9 credits. The spreadsheets have people's data, and the backups have it too. With that you can answer “who opened this?”. The catalogue alone goes over the limit, and it is book records; who read a record is left unanswered. Turning on only the spreadsheets fits within the limit, and leaves a copy of the same data unwatched: it is valid if you say so.

**Where to keep it.** **B** and **D** stop Nahuel from deleting it alone. **A** doesn't: Nahuel administers both buckets. **C** doesn't either: Nahuel has the permission to bypass the retention. Between B and D you can choose either:

- **B:** Celia can delete it. If Celia loses access, nobody can read it. You have to check that the logs arrive.
- **D:** after 90 days it can be deleted. Until then nobody can, not even if something was saved by mistake, and it is paid for all the same. The way out AWS names is closing the whole account.

The two can be used together.

**The cost.** The 9 credits, one more account to look after or 90 days without being able to delete, and another list with names: who opened each spreadsheet. You have to decide who can read it.

**Tomorrow** Nahuel can turn the log off with any of the four. What is saved stays; what follows isn't recorded. The request to turn it off can appear: that is why you need an alert, with the search from gap 3, that reaches Celia.

## 7. The museum

| | Verdict | Event and field, or what is missing |
| --- | --- | --- |
| 1 | **Can't be known** | Both programs took the role with the session name `web` (m-04 and m-02), and go out through the same address. Something that tells them apart is missing |
| 2 | A field shows it | m-05: `sessionIssuer.userName` is `web`, and it is also in the `arn` |
| 3 | A field contradicts it | m-01: `errorCode` says `AccessDenied` |
| 4 | **Can't be known** | At 11:05:00, `StopLogging` stopped the log (m-03). What was requested afterwards is missing |
| 5 | **Can't be known** | The policy there was before. The log shows the change, not the earlier state |

- **Number 1** isn't solved by looking at the session, as in part 3: the name is there, and it is the same for both. `entradas` having taken the role last doesn't make it any more certain.
- **Number 4** is like number 3 about the spreadsheets: the silence starts just when recording stops.
- **Number 5** is the most tempting, because there is an event that opens it. It could have been open from before with another policy. In the Red's case it was known to be closed because the case said so, not the log.
