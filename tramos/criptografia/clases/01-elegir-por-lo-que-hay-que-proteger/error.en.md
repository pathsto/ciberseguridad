---
original: dad11381f2cf
---
# The guide for the cooperative

Fictional case. A supplier hands the seaweed cooperative this guide, to hang up in the office. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** (what can be done, by whom and with which data) and **the minimal test** that shows it: a short case or a few lines of `huella.py` or `marca.py`. For the correct ones, write what supports them.

> **What we use and why**
>
> 1. The tide report goes in Base64 so that it fits in the message. Anyone can read it back, and it doesn't matter, because it's public.
> 2. The documents for the accountant go with authenticated encryption. The accountant and Delia have the key. If someone changes the file along the way, opening it gives an error.
> 3. The tide table's hash is written on the board, where only Delia writes. If a download arrives cut short, the hash doesn't match.
> 4. The hash of the weights is kept next to the weights, in the shared folder. That way, if someone in the folder changes a weight, it always shows.
> 5. If a shift carries a correct MAC, the office made it. The screens have the key only for checking, so it didn't come from either of them.
> 6. Someone on the wifi without the shifts' key can't make one the screens will accept. That they see the shifts isn't a problem: they're in plain view.
> 7. The batch certificates are signed with the office's private key. The public one is given to any buyer, and it can't be used to sign.
> 8. If a certificate's signature is correct, the moisture it lists is the one the batch had. That's why there's no need to measure it again.
> 9. The programs use published algorithms and a maintained library. Another company knowing which ones they are doesn't force any change.

Whatever you don't correct stays hanging in the office.
