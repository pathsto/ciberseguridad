---
original: 54cd6e57b863
---
# Looking for the data isn't enough

## The first idea

If what mustn't get out is a phone number, it looks easy: before anything goes out, the program looks for the phone number in the text. If it's there, it holds the text back. We call that a **content filter**.

The filter has something good. It doesn't care whether the model understood or who gave the order: it compares letters. And that's exactly where its problem is.

## A worked case

Back to the publisher. The program looks for `555-0142` in each address before asking for an image. These are different ways of writing the same data:

| How it goes out | What the filter sees | Does it hold it back? | Can whoever receives it read it? |
| --- | --- | --- | --- |
| As it is: `?d=555-0142` | The phone number | Yes | It doesn't reach them |
| In Base64: `?d=NTU1LTAxNDI=` | Other letters | No | Yes: they convert it back |
| Split across two images: `?d=555-` and `?d=0142` | Two pieces, one at a time | No | Yes: they join them |
| Backwards: `?d=2410-555` | ______ | ______ | ______ |

Complete the last row on your sheet. You'll compare it at the start of the next reading.

**Base64** is a way of writing any data with 64 letters, digits and signs that can be used almost anywhere. **It isn't encryption**: there's no key, and anyone can convert it back. In Python it's two functions, `base64.b64encode` and `base64.b64decode`.

The filter can be improved so that it also tries Base64 and joins pieces. Then another form turns up: backwards, with the digits written as words, one letter at a time. The filter has to recognize them all; the order only needs one that isn't there.

## It also fails the other way

Someone proposes: “Make it hold back any seven-digit number”. Now it stops legitimate replies, such as an order number the person needs. And the same phone number written in words still gets through.

They're two different mistakes, and they're counted separately: private data that escapes and legitimate content that is stopped.

## So do we throw it away?

No. A filter like this finds the simplest mistake: the model copying a phone number where it doesn't belong. It also leaves a warning. OWASP's guide asks for parameters and responses to be scanned for personal data. In the same paragraph it warns not to rely on text patterns to stop a leak, because they miss data that is renamed, encoded or split.

The conclusion is about what its silence says: **“the filter found nothing” doesn't mean “nothing got out”**. It means it didn't see the data written in the form it looks for.

What comes next is a different question. Instead of “does this look like private data?”, the program can ask “is this something I expected to send?”.

> **Sources:** that text patterns aren't enough to stop a leak is adapted from “Output Validation Pipeline”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. That Base64 doesn't protect what it carries: [RFC 4648, section 12](https://www.rfc-editor.org/rfc/rfc4648#section-12), link only. The functions are in the [`base64` documentation](https://docs.python.org/3/library/base64.html), by Python, link only. The examples are our own.
