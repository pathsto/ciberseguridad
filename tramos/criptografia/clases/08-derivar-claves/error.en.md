---
original: 5eabc72d5865
---
# The guide for whoever comes next

Fictional case. The person who set up the train's keys leaves this guide for whoever comes next. The program uses HKDF to derive one key per sheet, from a secret of 32 random bytes that is only in the office. There's one salt for everything, and the info carries the name of the sheet. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it. It can be a lab command or a calculation on paper, with what you expect it to give. For the correct ones, write what supports them.

> **Guide to the train's keys**
>
> 1. Both keys come from the same secret, and even so the workshop, which has only the boiler one, can't compute the passenger one.
> 2. The salt is written in the program, where anyone can see it. There's no need to hide it or to generate a different one for each sheet.
> 3. If the boiler key leaks, we derive it again and re-encrypt the sheet with the new key that HKDF gives us.
> 4. To add the ticket office sheet there's no need to store another key: an info that no other sheet uses is enough.
> 5. If someone takes the secret, all the sheets have to be treated as exposed, including the ones we add later with that same secret.
> 6. Next year we'll replace the secret with a phrase we can all remember: HKDF turns it into a 32-byte key, impossible to guess.
> 7. If two sheets ended up with the same info by mistake, the program would go on encrypting and opening both without showing any message.
> 8. We tested that each sheet opens with its key, and both opened: that shows the keys are separated.
> 9. The derived keys aren't stored in the office. As long as the secret, the salt and the infos are there, they're computed again when needed.

Whoever gets the guide will follow it to the letter: whatever you don't correct, they'll do.
