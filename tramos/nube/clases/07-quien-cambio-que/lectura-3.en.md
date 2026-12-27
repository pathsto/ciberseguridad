---
original: ca3bce903ce9
---
# What the log doesn't say (8 min)

A log shows what someone decided to record. Before saying “it didn't happen”, you have to know whether it would have been written down.

## Changes are recorded; reads, often not

Google separates its logs by type. Two matter here:

- **Admin activity logs** record configuration changes. They are always written: they can't be turned off.
- **Data access logs** record, among other things, reads. Except in one service, BigQuery, they come turned off, because there can be a great many and they are charged for.

Something similar happens in AWS. File reads are *data events*: a CloudTrail log doesn't keep them if nobody asked for it, and they have a separate cost.

## What is public, depending on the provider

Someone with no account opens a public file. Is it recorded?

- **In Google**, resources that can be opened without an account don't generate audit logs.
- **In AWS**, if the read log of that bucket is on, yes: requests with no account do appear. There is no person in `userIdentity`; `accountId` says `anonymous`.

The same question has two answers. You have to look at the page of the provider you use, and not remember the other one's. Both also have other usage logs, apart from the audit log.

## Three verdicts

Faced with each statement, there are three ways out:

| Verdict | When |
| --- | --- |
| **A field shows it** | You can point to the event and the field that say that, and not something smaller |
| **A field contradicts it** | You can point to one that says something else |
| **It can't be known from this** | No field says it or denies it. Write which information you would need |

The third is not “it's false” or “it's likely”. “There are no reads recorded” is a fact. “Nobody read it” is another sentence, and it needs reads to have been recorded at the time.

An absence proves something only if two things hold: that request would have been recorded, and you have the complete log for that stretch of time.

## Making sure it is still there tomorrow

Whoever administers the account can, in general, turn the log off or delete its files. Turning it off is also a request, and you can search for it. For what is already saved there are two ways:

- **Another account**, administered by another person. AWS recommends it: a separate account for the logs.
- **A retention period** that doesn't allow deleting before a date. In AWS there are two modes. In *governance*, someone with a special permission bypasses it. In *compliance*, nobody deletes that file before the date, not even whoever administers the account; the only way out is closing the whole account.

Both take care of what has already been saved. Neither stops someone from turning off what was going to be saved: for that you need an alert.

## A case to decide

**Fictional case.** A mutual society opened a bucket by mistake on Monday, from 10 to 12. Its log records changes; reads, it doesn't. Someone writes in the report: “There was no improper access”. Write down which verdict you give it and which sentence you would replace it with.

## To take away

- A request being there doesn't mean it went through: look at `errorCode`.
- The identity is what the request was made with, not who was behind it.
- Silence only proves something if that request would have been recorded.
- “It can't be known” is a complete answer when it says which information is missing.

> **Sources:** the types of log and what happens with what is opened without an account, from [Cloud Audit Logs overview](https://docs.cloud.google.com/logging/docs/audit), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, translation and our own examples. By Amazon Web Services and only linked: reads being off if nobody asks for them, and their cost, from [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html); requests with no account, from [Logging options for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/logging-with-S3.html); `anonymous`, from [Identifying Amazon S3 requests using CloudTrail](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-request-identification.html); the separate account and who can turn the log off, from [Security best practices in AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html); the two retention modes, from [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html). The mutual society is invented.
