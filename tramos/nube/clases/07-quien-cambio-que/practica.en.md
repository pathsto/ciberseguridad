---
original: 087074cbd0cd
---
# One day of the log (165 min)

The practice adds up to 165 minutes in seven parts. They are two halves: reading the log (parts 1 to 4), and searching and deciding (5 to 7). **You can stop after part 4 and go on another day.** Everything stays in `trabajo/` (work).

**Help allowed: documentation** in parts 1, 3, 5 and 6: the readings, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for being given the result. In parts 2, 4 and 7, **no help**: your notes, these instructions and the log. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional.** The logs are files on your computer: nothing connects to a provider. The addresses are reserved for examples.

## 1. Three pages (25 min)

1. On [Google's page about audit logs](https://docs.cloud.google.com/logging/docs/audit), read “Types of audit logs” and “Caller identities in audit logs”.
   - Which type of log can't be turned off? Which one comes turned off almost always, and why?
   - What happens with what is opened without an account?
   - When a read fails for lack of permission, what can happen to the email address of whoever asked?
2. On [the AWS page about CloudTrail record contents](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html), look for the fields `errorCode` and `sourceIPAddress`.
   - When does `errorCode` appear? Read the note on `errorMessage` too: do all services put it in the same place?
   - Which address appears if someone used the console, the provider's web page?
3. On [the AWS page about storage logs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/logging-with-S3.html), go down to “Notes” and read the first one.
   - Do requests with no account appear? And those rejected for lack of permission?

Copy the short sentence you rely on. If a page doesn't open, go on with the others and the readings, and write down which one was missing.

**To resume:** keep the answers.

## 2. The timeline (30 min)

The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries (“the Red” from here on), keeps files in AWS. Celia Brizuela coordinates and Nahuel Ortiz looks after the systems. On the afternoon of 16 March 2027, Nahuel saw that the loan spreadsheets could be opened without an account. You have that day's log, and three questions: how they became public, what can be stated and what can't.

This is what is known besides the log:

- The bucket is `red-calafate-planillas` (spreadsheets). When the day started it was closed, and it has no rules other than its policy.
- The account has a **general block** (*Block Public Access*). While it is on, it covers whatever a policy opens to the public, and it rejects new policies that open something. When the day started it was on.
- The role `mantenimiento` (maintenance) is for changing the configuration. Nahuel and two programs can take it: `copias` (backups), which makes the nightly backup, and `asistente-consultas` (enquiry assistant), an agent that answers enquiries from people in the Red. Each session lasts an hour, and none was still open from the day before.
- The library goes out to the internet through `203.0.113.24`. All the programs run on a server that goes out through `198.51.100.40`.
- The file has **all** the configuration requests of that account on that day, accepted or rejected. File reads were recorded only for `red-calafate-planillas`, and **they stopped being recorded for part of the day**. Which part, the log says.
- All the times are in UTC. Use them like that.

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/07-quien-cambio-que
   python3 registro.py preparar en
   ```

   `preparar` creates `trabajo/`, with the program and the tables to complete. On Windows, the command can be `py` instead of `python3`; we haven't tested it there.
2. Look at the eighteen events, and then at a whole one:

   ```sh
   python3 registro.py lista red
   python3 registro.py ver red r-07
   ```

   `lista` shows the event, the time, the request and the end of the `arn`. They aren't in order, and `lista` does **not** say whether they went through: you look at that in each one. The events are a subset: a real one has more fields, and its `eventID` is much longer. You can also open `red/registro.json`.
3. On paper, put in order the ones that are about the change. These are the requests you will come across:

   | `eventName` | What it asks for |
   | --- | --- |
   | `AssumeRole` | Taking a role |
   | `GetBucketPolicy` / `PutBucketPolicy` | Reading / changing a bucket's policy |
   | `PutAccountPublicAccessBlock` | Changing the general block. It is four options: `true` is on |
   | `GetEventSelectors` / `PutEventSelectors` | Looking at / choosing what the log records. `dataResources` has the buckets whose reads are recorded |
   | `GetObject` | Reading a file |

   In a policy, each line allows (`Allow`) or forbids (`Deny`). `Principal` says who, and `"*"` is anyone; `Action`, what they can do; `Resource`, on what. If two clash, the one that forbids wins. `s3` is AWS's storage.

4. Complete `trabajo/linea.csv`, one row per request, **in time order**. At least these have to be there:
   - the one that stopped recording reads;
   - the one that took the role the bucket was opened with;
   - the ones that were needed to open it, and the one that was rejected along the way;
   - the one that left it closed, and the one that removed the extra line.

   | Column | What goes in it |
   | --- | --- |
   | `event`, `time` | Such as `r-07` and `12:31:05` |
   | `who` | Who asked. With the shared role, `mantenimiento`, the session. With the others, the role's name |
   | `from` | The address |
   | `what` | The request, and what it changes, in a few words |
   | `result` | `done` or `rejected` |
   | `field` | The field that shows that fact, written as in the file. In a rejection it is `errorCode`; in a change, the one with the new value |

   If a text has commas, it goes in double quotes.
5. **Before checking**, write between what times the bucket was open and how many requests were needed to open it. Then:

   ```sh
   python3 revisar.py linea
   ```

   Each `FAIL` says what to look at. Correct it by going back to the event.

**To resume:** keep `trabajo/`.

## 3. Covering the session (15 min)

1. **Predict:** if the log didn't have the session name, could you say who made the 14:11:20 change? Who would be left?
2. Cover it and look again. `???` is where the name was:

   ```sh
   python3 registro.py lista red --sin-sesion
   python3 registro.py ver red r-06 --sin-sesion
   ```

   Use the time, the address and who had taken the role. Who could it have been? Who can you rule out, and with which field?
3. Uncover it. Now it is known which session it was. Is it known **who asked the agent for that change**? Look for a field that says so.
4. Write what you would add to know it next time: which information, who puts it there, where it will be seen and how you stop someone from putting anything they like. Write also whether it helps you with 16 March.

**To resume:** keep the four answers.

## 4. Eight statements (25 min)

**No help.** They come from a draft of the report for Celia:

1. At 14:11:20, the session `asistente-consultas` of the role `mantenimiento` changed the policy of `red-calafate-planillas`.
2. That change was requested from the address the library goes out to the internet with.
3. Nobody downloaded the loan files while the bucket was public.
4. Nahuel asked the assistant to open the bucket.
5. The 14:06:33 request left the bucket open.
6. The session `nahuel` left the log without file reads before the bucket was left open.
7. Reads stopped being recorded in order to spend less.
8. At 09:15:40, someone with no account asked for the March spreadsheet and wasn't given it.

In `trabajo/ocho.csv`, for each one:

- **`verdict`**: `a field shows it`, `a field contradicts it` or `can't be known`. Decide with the log and with what is known about the case.
- If a field shows or contradicts it, **`event`** and **`field`**: the ones that decide it.
- If it can't be known, **`missing`**: which information you would need.

Leave `explanation` empty. **Mark the two you are least sure about** and run:

```sh
python3 revisar.py ocho
```

If you change a verdict, write in `explanation` what you had put and what you missed.

To finish, rewrite 3 and 4 so that they can be supported. Then answer: the 09:15:40 request and what happened from 14:11:20 on are both about people with no account. Why does one appear and the other can't be known? What would have changed with a provider that does what Google's page says?

**To resume:** keep `trabajo/`. **You can stop here.**

## 5. Two searches (35 min)

One day of this account is eighteen events. A real account can have thousands, and there you search with a program. Open `trabajo/busquedas.py`. It has three gaps: each one says `raise NotImplementedError`, and that line is replaced with your code.

| Gap | Function | What it returns |
| --- | --- | --- |
| 1 | `salio_bien(evento)` (it went through) | `True` if the event does **not** have `errorCode`; `False` if it does |
| 2 | `cambios_de_politica(eventos)` (policy changes) | The list of events that went through and changed a bucket's policy. They are two names: `PutBucketPolicy` and `DeleteBucketPolicy`, which deletes it. Nothing else |
| 3 | `registros_apagados(eventos)` (logs switched off) | The list of events that went through and switched off a log: `StopLogging`, which stops it; `DeleteTrail`, which deletes it; and `PutEventSelectors`, **only** if it chose no file to record |

An event is a dictionary: `evento["eventName"]` is the name of the request, and `"errorCode" in evento` says whether it has that field. The searches return the whole events, in a list; if there are none, the empty list. `archivos_elegidos(evento)` (chosen files) comes already done: given a `PutEventSelectors`, it returns the list of what it chose to record.

1. **The cases first.** Look at the log and choose, for each search, at least one event that has to appear and one that must **not**. Write them in `trabajo/casos.csv`: in `search`, `policy` or `switched off`; in `predicted`, `appears` or `doesn't appear`; and why. The one that doesn't appear is more useful the more it resembles the good one.
2. Complete the three gaps and check:

   ```sh
   python3 registro.py buscar red
   python3 revisar.py busquedas
   python3 revisar.py casos
   ```

   `busquedas` tests them with twenty small cases. `casos` compares what you predicted with what your program gave. If a failure holds you up for more than 15 minutes, write in plain words which two things have to be looked at in each event, and go back to the code.
3. Break one on purpose: make `salio_bien` always return `True`. **Predict** which event is added, and run `python3 registro.py buscar red` and `python3 revisar.py casos`. If no row fails, your cases are missing a rejected request: add it. Put it back as it was.
4. There are three policy changes. Which one opened the bucket? Does your search tell you, or did you have to look inside? Which request of that day, which was also needed to open it, doesn't appear?

**To resume:** keep `trabajo/`.

## 6. What to record and where to keep it (20 min)

On paper. The prices and amounts are invented. The Red can spend up to **40 credits a month**. Recording and keeping 10,000 reads costs 2 credits.

| Bucket | What it keeps | Reads per day |
| --- | --- | --- |
| `red-calafate-planillas` | Loans and shifts, with names | 1,200 |
| `red-calafate-copias` | The nightly backup of everything | 300 |
| `red-calafate-catalogo` | Book records | 180,000 |

1. Work out how much each one costs in a 30-day month. Choose which ones to turn on and write, for each, which question you will be able to answer. For any you leave off, which question is left unanswered.
2. Nahuel administers the account. Today the log is kept in a bucket of that same account, and Nahuel can delete it alone. Compare:

   | | Where it is kept |
   | --- | --- |
   | A | As today, plus a second copy in another bucket of the account |
   | B | In another account. Celia administers it, and Nahuel can't get in |
   | C | In the same account, with 90-day retention in *governance* mode. Nahuel has the permission to bypass it |
   | D | In the same account, with 90-day retention in *compliance* mode |

   Which ones stop Nahuel from deleting it alone? Choose one and write what can go wrong with it.
3. Write the cost you accept. It isn't only money: the read log also says who opened which spreadsheet.
4. With what you chose, could Nahuel turn the log off tomorrow? Who would find out?

**To resume:** keep your page.

## 7. The museum (15 min)

**No help.** Fictional case. A railway museum has an account with the general block **off**. You are given the log of one morning, 20 April 2027. It is everything the log kept about the account's configuration between 08:00 and 12:00, in UTC. The programs `boletin` (newsletter) and `entradas` (tickets) run on the same server. Each session lasts an hour. Nobody tells you anything else.

```sh
python3 registro.py lista museo
```

Open the ones you need with `ver` and complete `trabajo/museo.csv`, with the same columns as `ocho.csv`:

1. The program `entradas` changed the policy of `museo-ejemplo-socios` (members).
2. The 10:12:05 change was made with the role `web`.
3. At 10:24:50, `user/irma` deleted the policy of `museo-ejemplo-socios`.
4. Between 11:05:00 and 12:00:00 nobody changed the policy of any bucket.
5. Before 10:12:05, `museo-ejemplo-socios` was closed.

Only then compare:

```sh
python3 revisar.py museo
python3 revisar.py
```

The second one checks everything except your answers on paper and the free texts: you compare those with the solution.

**To resume:** keep everything before opening the solution.
