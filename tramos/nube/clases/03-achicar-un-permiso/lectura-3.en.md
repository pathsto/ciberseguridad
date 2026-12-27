---
original: e29a3312bd15
---
# A table that can lose (7 min)

You wrote the new policy, ran the table and everything came out fine. What do you know?

It depends on the table. If it only has “allowed” rows, the old policy passes it too: with permission for everything, nothing fails. The “rejected” rows are the ones that notice too much permission.

## Testing the test

You test an alarm by setting it off. It's the same with the table: **open the policy on purpose, in a copy, and see whether any row fails.** One change at a time:

| What you open | Which row notices |
| --- | --- |
| The action: `s3:*` instead of the names | One that asks for another action in the **same** place, such as deleting |
| The resource: the whole storage | One that asks for the same action in **another** place |
| The slash: `turnos*` | One about the neighbour that starts the same way |
| The condition: it's removed | One that asks for the list with no prefix, or with another one |

Each opening needs its row. A table that only tests “read the records” never finds out that the appointments can now be deleted. If you open something and no row fails, the table has a gap: **add the missing row**, and test again.

It also works the other way round: take away a permission the task needs and check that an “allowed” row fails.

Afterwards, the table is kept next to the policy and run every time someone changes it. Six months from now, someone in a hurry will put in a wildcard. The table warns you if there is someone to run it.

## What the table doesn't say

- **Nothing about the requests that aren't there.** Ten rows that are fine are ten requests that are fine.
- **Nothing about what a well-fitted permission still lets you do.** “Save in `turnos/`” includes saving an empty file on top of a good one. There are other defences for that, such as keeping versions.
- **Nothing about the real cloud, if you use a study evaluator.** The one in this class reads a single policy. The provider puts several together.

## Changing without breaking

1. Keep the old policy, with its date, so you can compare.
2. Make the change when you can watch it, and not right before the program runs.
3. Run the whole task once, **including what happens only now and then**. If the program restores backups, restore one in a test location.
4. Look at the rejections of the first few days. Each one is a question: is it missing from the task, or was it not supposed to happen?
5. If something fails and the task needs it, add **that** action on **that** resource, and its row. Going back to the old policy fixes the emergency and reopens everything else: if you do it, write down until when.

## To take away

- The permission comes from the written task. The log asks questions.
- It is cut down on three sides: action by name, resource with its slash and, if needed, a condition.
- The table has two sides, and it is tested by opening the policy on purpose.
- “All fine” is about the rows you wrote.

> **Sources**, linked only: testing a policy before using it, from [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html); versions and other defences against overwriting a file, from [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). They are by Amazon Web Services. The openings, the five steps and the examples are our own.
