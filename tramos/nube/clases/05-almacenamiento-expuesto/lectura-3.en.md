---
original: 5ba50c14283c
---
# A link that opens on its own, and two defences that aren't enough (8 min)

Sometimes you have to pass a private file to someone with no account, just once. Opening the bucket for that is too much. For that case there is the **signed URL** (AWS calls it a *presigned URL*).

## What it carries inside

Someone who already has permission makes a link with four things: which file, until when, which key it was signed with, and the **signature**.

In this class the signature is an **HMAC**: a code calculated from a text and a secret. Without the secret you can't make one that matches, and if one letter of the text changes, the code is another one. Each provider has its own format; the idea is the same.

When someone opens the link, the service asks three questions:

1. Is the key it was signed with still in force?
2. Does the signature match what the link says? If someone changed the file or the date, it doesn't.
3. Has it expired?

Notice what it does **not** ask: who you are.

## What follows from that

- **Whoever has it gets in.** If it is forwarded, it works just the same. The link doesn't know who it was for.
- **The general block doesn't stop it.** It doesn't open the file to the public: it is a request with the permission of whoever signed it. Google says so on its page.
- **It stops working when it expires or when the key is retired.** Retiring the key cuts **all** the links signed with it, including the ones that were fine. It is also cut if you delete the file or if whoever signed it loses the permission: the link can do what its signer can do.

So it should last only as long as needed, be for a single file and be sent through a channel you control. In a chat of a hundred people, a hundred people have it.

## Two defences that aren't enough here

**Encrypting the disk.** It protects you if someone takes the disk or reads it without going through the service. But the service has the key, and it decrypts the file for whoever the rules let through. If the rules let anyone through, it reaches anyone, readable. That is how the encryption S3 comes with works. The exception: if the file is encrypted with a key from AWS's key service, KMS, the request also needs permission on that key. What stops it there is that permission, which is another rule, not the encrypted disk.

**Closing ports on your network.** A request from someone outside doesn't go through your network. It goes from the computer of whoever is asking to the provider's servers. Your firewall looks after your machines and never finds out.

Both are useful for other things. An open bucket is closed where it was opened: in the policy, in the list or with the block.

## A case to decide

**Fictional case.** An accounting firm sends a client a signed URL to her balance sheet. It expires at 18:00. At 15:00, she pastes it in the company's group chat. Write down who can open it at 16:00 and what you would do if you found out at that time. The check starts there.

## To take away

- Look at the policy, the list and the block. If one opens it, that is enough; a `Deny` wins.
- “Anyone with an account” is anyone.
- The block covers, it doesn't delete: ask what happens if it is turned off.
- A signed URL is a key: it opens for whoever has it, until it expires or the key is retired.
- Encrypting the disk and closing ports don't change who the rules let through.

> **Sources:** what a signed URL is, who can use it and when it stops working, from [Signed URLs](https://docs.cloud.google.com/storage/docs/access-control/signed-urls); that the block doesn't stop it, from [Public access prevention](https://docs.cloud.google.com/storage/docs/public-access-prevention). They are by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, translation and our own examples. That the link can do what its signer can do, from [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html); the encryption the service does, from [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/serv-side-encryption.html); the permission on the KMS key, from [Using server-side encryption with AWS KMS keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html). They are by Amazon Web Services, only linked. The accounting firm is invented.
