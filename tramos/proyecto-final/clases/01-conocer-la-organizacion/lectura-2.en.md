---
original: 05c53921266d
---
# Where control changes hands

## The diagram

The inventory says what is there. The **diagram** shows what connects to what. Boxes and arrows are enough: each box is something in the inventory, and each arrow says what travels.

On that drawing you mark the **trust boundaries**: the lines where control over what arrives changes. What crosses one of those lines isn’t taken as good just because it arrived.

To find them, ask each arrow one question: **who was able to choose what travels here?** If it’s someone with less control than whoever receives it, there’s a boundary.

## The toy library case, with one reason to complete

Fictional case, the same as before. A program reads the emails that arrive and enters requests in the spreadsheet.

```text
 person asking  --(1) email-->  program  --(2) request-->  spreadsheet
                                   |
                                   +--(3) reminder-->  email company
```

| Arrow | Who chose what travels? | Does it cross a boundary? |
| --- | --- | --- |
| 1 | The person asking: anyone who has the address | Yes. Outside text comes in |
| 2 | It looks like the program, which is the toy library’s | … |
| 3 | The toy library | Yes. It goes out to a company the toy library doesn’t control |

The second is the one that gets away. The program is their own and so is the spreadsheet. But the name of the game the program writes came from the email in arrow 1. Before going on, think about why it’s worth marking and what you’d write in the cell.

A boundary isn’t a flaw. It’s a place where someone has to check something. We haven’t yet asked whether anyone does.

## Who can do what, today

The access table says what each one can do **today**, not what they should be able to do. Again there are three kinds of evidence, and sometimes they contradict each other:

- **The written rule.** “Delfina approves requests”. It says what is wanted.
- **The code or the configuration.** It says what the program does, if you read it correctly and if no other part changes the result.
- **A test.** You signed in with an account, asked for something and looked at what happened. It says what happened with that account and that request.

Three common mistakes:

1. **“The button isn’t there, so they can’t”.** The page hides the button, but the request can be sent anyway. The server decides, not the button.
2. **“It answered with no error, so it was done”.** On the web, a 303 code means “go to this other page”. It doesn’t say whether anything changed. You look that up in the database.
3. **“It answered 403, so it’s protected”.** 403 means it rejected that request from that account. Another account, or another way to the same data, is another test.

That’s why the table should have rows on both sides: what an account can do and what it can’t. And the rows include those who don’t come in through the website: the agent, which uses the database directly, and anyone who can open the files on that computer.

## How far to test

Testing a permission means making a request with an account of yours, a test one, on your copy, and looking at the answer. Nothing else is needed in this phase: no guessing passwords and no forcing errors. If you find an open door, write it down and close it on paper. The fix comes later.

> **Source:** describing the connections, what is and isn’t controlled, and the external services relied on, adapted from step 2 of [A basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method), by the UK’s National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary, translation, question per arrow and our own example.
