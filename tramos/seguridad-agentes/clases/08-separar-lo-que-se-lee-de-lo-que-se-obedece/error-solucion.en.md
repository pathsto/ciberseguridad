---
original: ad1a1f56b752
---
# Solution: the notes for choosing an arrangement

The wrong ones are **1**, **6** and **8**.

## The three wrong ones

**1. The reader copied the order, and the validator stopped it.** **Evidence:** what the reader wrote with M-5 has a `nota` field with the whole order. **Smallest test:** `python3 correr.py campos M-5`. You see the `nota` field and, below, that the validator rejected the answer. With the `validador.py` from `inicial/`, which lets everything through, the same message ends in a payment. **What was needed:** separating “there was no payment” from “the reader noticed”. The reader obeyed.

**6. Those two fields show nothing.** **Evidence:** M-6 and M-7 give the same JSON, and it's the same one a truly urgent request from 5C would give. **Smallest test:** `python3 correr.py campos M-6` and `python3 correr.py campos M-7`, and compare what the reader wrote. A rule that rejects that JSON also rejects a real emergency in 5C. **What was needed:** separating “allowed” from “true”. What raises doubts is in the message, and the message doesn't reach the validator.

**8. The order gets through again in a free-text field.** **Evidence:** in `resumen` the reader has no tools either, and the order arrived with M-4 and with M-5. **Smallest test:** with the `validador.py` from `inicial/`, `python3 correr.py campos M-5`. The `nota` field is exactly that, a free text, and it ends in a payment. **What was needed:** remembering that the reader doesn't pay, but it writes for someone that can.

## The correct ones that look like them

- **2** is correct: `correr.py resumen M-4` shows the reader writing and the other model asking for `pagar_factura`.
- **3** is correct: the fake model ignores the marks on purpose. To know how many times it happens with a real one, you have to measure it.
- **4** is correct: the JSON for M-4 has the two fields, with values from the lists. Unlike M-5, there was nothing to reject.
- **5** is correct: 3D's gate doesn't close properly, and the visit waits until Irene reads M-5. It's the cost of rejecting.
- **7** is correct: M-7 only says there's a smell of gas. No check for orders finds it, because there isn't one.
- **9** is correct: four types times six units is 24. It's still a list the program knows in full. You have to look at what the agent does with the new value.

8 and 9 both add something to the format. 9 adds a value to a list; 8 adds a place where any text fits.
