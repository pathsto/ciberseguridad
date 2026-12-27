---
original: 09fa1aca7337
---
# One request, six questions (8 min)

In the cloud, changing something means making a request to the provider's **API**, the door programs come in through. It makes no difference whether someone pressed a button on the web page or ran a command: there is a request behind it. That is why changes are usually recorded.

The **audit log** is that list of requests. Each entry is an **event**. Here you will read it in the format of Amazon Web Services, AWS: its log is called CloudTrail. Other providers use other names for the same thing.

Two more words. A **bucket** is the place where files are kept. A **role** is an identity that someone authorized takes on for a while: they receive a credential that expires and make requests with the role's permissions. That while is called a **session**, and it has a name.

## The six questions

| Question | Field |
| --- | --- |
| When? | `eventTime`, in universal time, UTC |
| Who? | `userIdentity`, above all `arn`, which is the full name |
| From where? | `sourceIPAddress` |
| What did they ask for? | `eventName`, the name of the request |
| On what, and with which values? | `requestParameters` |
| Did it go through? | `errorCode`: it appears if the request returned an error |

The last one is the one most often skipped. **A request being there doesn't mean it changed anything.** Rejected ones are recorded too, with the same `eventName` and the same values. The difference is one field.

## A worked case

**Fictional case.** A folk music club keeps files in the cloud. Someone says: “At 18:40, Tadeo deleted the policy of the members' bucket”. A **policy** is the list of rules that says who can do what. This is the event, with some of its fields:

```json
{
  "eventTime": "2027-02-09T18:40:12Z",
  "userIdentity": {
    "type": "AssumedRole",
    "arn": "arn:aws:sts::111122223333:assumed-role/sistemas/tadeo"
  },
  "eventName": "DeleteBucketPolicy",
  "sourceIPAddress": "203.0.113.8",
  "errorCode": "AccessDenied",
  "requestParameters": { "bucketName": "pena-ejemplo-socios" }
}
```

1. **When:** 18:40:12, in UTC. In Argentina it was 15:40:12.
2. **Who:** the session `tadeo` of the role `sistemas` (systems). When a role has been taken, the `arn` ends with the role and the session.
3. **From where:** `203.0.113.8`. It is an internet address. It isn't a person or a place: there can be a whole office behind it.
4. **What they asked for:** to delete the policy of `pena-ejemplo-socios`.
5. **Did it go through:** no. `AccessDenied` says so.

The sentence is false: at 18:40 there was a **request** to delete the policy, and it was rejected. What you can write is: “At 18:40:12, the session `tadeo` asked to delete the policy and couldn't”.

Notice also what the event does **not** say: why it was requested, and whether it was Tadeo who was using that session.

## The order isn't given

CloudTrail files don't bring the events in order. Before telling a story, sort them by `eventTime`. And each fact in the story is written with the field that shows it: that way, whoever reads it can go and look.

Before the check, cover the table and say the six questions with their fields.

> **Sources:** what each field says, from [CloudTrail record contents](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html); the shape of `userIdentity`, from [CloudTrail userIdentity element](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html); that events don't come in order, from [CloudTrail log file entries for Amazon S3 and S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-understanding-s3-entries.html); what a role is, from [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html). They are by Amazon Web Services, only linked and in our own words. The club is invented.
