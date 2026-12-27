---
original: 009a1ecbeb42
---
# Solution: the workshop's report

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. The log didn't stop.** Event t-01 has `errorCode: AccessDenied`: there was a request to stop it and it was rejected. Besides, there are events after that time. **Written properly:** “At 10:34:02, the session `galeria` asked to stop the log and was rejected”. **What it took:** looking at `errorCode` and not only at `eventName`. **Smallest proof:** `python3 registro.py ver taller t-01`, which has this line:

```text
  "errorCode": "AccessDenied",
```

**5. It can't be known.** Reads of the photos were not being recorded: only t-04 selects them, at 15:20:00. No request appearing is what you would see with zero visits and with a thousand. **Written properly:** “Between 09:04:40 and 15:20:00 reads of the photos were not recorded: we don't know who opened them”. **What it took:** asking whether that request would have been written down. **Smallest proof:** `python3 registro.py ver taller t-04`. The photos bucket is in `dataResources`, and no earlier event selects it. The list of what is known about the log says so too.

**7. It was the session `galeria`, not Lucio's.** The `arn` of t-08 ends in `publicar/galeria`, and t-05 shows that the program `galeria` took that session. The role belongs to both. **Written properly:** “The session `galeria`, taken by the program of the same name, requested it”. Whether Lucio asked the program for it can't be known either. **What it took:** reading the `arn` to the end and looking for who opened that session. **Smallest proof:** `python3 registro.py ver taller t-08`, which has this line:

```text
    "arn": "arn:aws:sts::777788889999:assumed-role/publicar/galeria",
```

## The ones that hold

- **1:** t-02 has no `errorCode`. The `arn` ends in `publicar/lucio`. It speaks about the session, and nothing beyond it.
- **2** looks like 3: a request that appears and didn't go through. This one says it properly. The `errorCode` of t-08 supports it.
- **4:** t-06 has `accountId: anonymous` and `errorCode: AccessDenied`. Reads of that bucket were being recorded.
- **6:** t-07 and t-05, by `eventName` and `sourceIPAddress`: `203.0.113.50` and `198.51.100.60`.
- **8** is about the same event as 4. There is an address and no name; an address is not a person.
- **9:** the values of `dataResources` in t-04 name both buckets, and it has no `errorCode`.

The difference between 4 and 5 is the one that matters most: both speak about someone with no account, and only one is about a bucket whose reads were being recorded.
