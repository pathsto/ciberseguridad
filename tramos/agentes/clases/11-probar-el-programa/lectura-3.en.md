---
original: cd66bb257dcf
---
# Take it out and see what fails

To compare with your table: without the contract, `prestar("L-3", 90)` still gives 0 loans, because the permission stops it. It's no use. A script that is: `prestar("L-8", 90)`, with 0 loans with the protection and 1 without it.

## Testing the test

A passing test can mean two things: that the program works, or that the test isn't looking where it should. From outside they look the same. To tell them apart, you break the program on purpose:

1. **Predict** which test is going to fail.
2. **Remove** a single protection.
3. **Run** all the tests and compare.
4. **Put back** the protection and run again: they all have to pass once more.

| What you see when you remove it | What it means |
| --- | --- |
| The test you named fails | The protection is tested, for that request |
| None fails | Nobody was testing it. Fix the test |
| A different one fails | Look at the script of both: one of them tests something other than what its name says |
| Several fail | It can be fine: more than one script went through there. You have to be able to explain each one |

You remove them one at a time. If you remove two and something fails, you don't know which one caused it.

## Failing, breaking, hanging

- **It fails** (`FAIL`): the comparison came out different. It's what you're after: it shows what was left in the database and what was expected.
- **It breaks** (`ERROR`): the program broke before getting to the comparison. For example, without the contract, a request with a missing argument gets through to the function, and Python complains. It's also red and it also warns you, but it says less.
- **It hangs:** it never finishes. It's the worst one, because there is no result, and the tests that came after it don't run.

The last one happens with the **cap**. A fake model that always asks for something more seems ideal for testing it. With the cap, the run is cut off. Without the cap, it never stops. The script has to be **longer than the cap, and have an end**. With a cap of 3, five different appointments and a final answer:

| | Appointments in the diary |
| --- | --- |
| With the cap | 3 |
| Without the cap | 5, and the test fails |

The five are different for another reason: if they were identical, repetition would cut off the run first.

## What they don't say

When each protection has its test, you know what happens **if the model asks for the wrong thing**, with the requests you wrote. This is left out:

- **Whether the model will ask for the right thing.** For that you need runs with the model in place.
- **The requests you didn't write.** A protection can be there and have a gap. Removing it completely doesn't show that; changing part of it sometimes does.
- **What leaves no trace where you look.** Reading someone else's data doesn't add any row.
- **Whether the limit is well chosen.** The test says it cuts off at 3, not that 3 is the right number.

And you need a test for the other side, the one for an allowed job that gets done. A program that rejects everything passes every test that expects nothing to be left.

## To decide

Fictional case. A neighborhood radio station's agent schedules songs with `programar(cancion, hora)` (schedule: song, time). The program cuts it off after calling the model 4 times. Write the script for the test of the cap: how many requests, identical or different, and how it ends. Say how many songs there are with the cap and how many without it.

## To take away

- The program is tested with a script and always gives the same result. The model is measured separately, with many runs.
- The script has to be one that only the protection you're testing can stop, and it has to show if nobody does.
- You look at the state the database ended up in. The script wrote the sentences.
- A test you've never seen fail hasn't shown anything yet.

> **Source:** the difference between a test that fails and one that breaks because of another error, from “Organizing test code” in the [unittest documentation](https://docs.python.org/3/library/unittest.html), by the Python Software Foundation. Link only. The steps, the tables and the cases are our own.
