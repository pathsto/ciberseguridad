---
original: 99ecf1a432d3
---
# Who is “who” (7 min)

`userIdentity` answers which identity the request was made with. It doesn't answer which person was behind it. Sometimes that is the same thing and sometimes it isn't.

## A role used by several

When several share a role, all their requests come out with the role's name. What tells them apart is the session name, `roleSessionName`: whoever takes the role chooses it, and it goes at the end of the `arn`.

| In the `arn` | What is known |
| --- | --- |
| `assumed-role/sistemas/tadeo` | The role and the session name |
| `assumed-role/sistemas/sesion`, if they all use `sesion` | The role. It could have been any of those who take it |

Taking a role is also a request: `AssumeRole`. Its event says who took it, with which session name and from where. That is why it helps to read them in pairs: first the `AssumeRole` and then what that session did.

There is another item that can link them: `accessKeyId`, the identifier of the credential used. AWS warns that, for security, it can be missing or empty. In the practice it is empty.

## When an agent makes the request

An agent that changes things in the cloud adds a step. A person writes to it, and the agent makes the request with its own identity. The log sees the agent. It doesn't see the person, unless someone has made that information travel along.

AWS has a field for that, `sourceIdentity`, the **source identity**. It is written when the role is taken, and from then on it appears in every request of that session, and it can't be changed. Two cautions:

- It has to be set up, and it works from then on: it doesn't fill in what has already happened.
- AWS doesn't control what is written there. If whoever takes the role can put anything, the field says what they chose to put. The accepted values have to be limited.

Another option is for each of the agent's tasks to use a session name with the number of the enquiry, and for the agent to keep, separately, who made each enquiry. In that case you need both logs.

## How far the sentence goes

With all that, compare three sentences about the same event:

1. “The session `asistente` of the role `sistemas` requested it.” `userIdentity.arn` shows it.
2. “The agent did it.” It relies on the `AssumeRole` that opened that session: you have to go and see who took it.
3. “Tadeo asked the agent for it.” You complete this one: which field shows it, or what is missing?

Write your answer to the third before going on. The check starts there.

> **Sources:** the session name in requests, `accessKeyId` and the field `sourceIdentity`, from [CloudTrail userIdentity element](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html); what the session name is for, from [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html); that the source identity can't be changed, that it stays for the whole session and that AWS doesn't control its value, from [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html). They are by Amazon Web Services, only linked. The examples are invented.
