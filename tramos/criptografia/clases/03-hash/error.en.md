---
original: c9531d2d7495
---
# The stained glass instructions

Fictional case. The stained glass workshop sends these instructions to the workshops that download its templates. The templates and `HUELLAS.txt`, with the full SHA-256 of each one, are in the same folder, and a single account publishes them. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command or a step from your practice and what you expect it to give. For the correct ones, write what supports them.

Writing the command and what you expect is enough. If you want to run it, rename `trabajo/` and set up another round with `bash preparar.sh`.

> **How to check our templates**
>
> 1. If the connection drops and a template comes down incomplete, the check with the list in the same folder will show it.
> 2. A match doesn’t say the measurements are right: a wrong template has a hash too.
> 3. If every line of the check says `OK`, nobody has changed any template since we published them.
> 4. A new list isn’t made with MD5, because people already know how to make two different files with the same hash.
> 5. The hashes you wrote down on paper on Monday still work even if someone changes the whole folder on Tuesday.
> 6. To compare over the phone, the first 6 digits are enough: nobody will manage another template that starts the same.
> 7. Anyone who downloads a template can compute the same hash as us, without asking us for any password.
> 8. From May the list will be on another page, edited with the same account: that way it’s safe.
> 9. A `FAILED` means that the file and the list don’t correspond, and doesn’t say which one changed.

Whoever receives the instructions will follow them to the letter: whatever you don’t correct, they’ll do.
