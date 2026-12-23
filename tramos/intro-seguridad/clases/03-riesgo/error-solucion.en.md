---
original: 431138a5f7ad
---
# What was left unchecked

**Fictional case.** The errors are in notes 2 and 3.

## Note 2: losing a path is not the same as losing an access

Go back to the complete map and cover only purchasing. Orders keeps the till, which still has the stamp and the card. Delivery keeps the card. The correct total is zero additional losses.

In note 4 there is a loss. Without the card, the till loses a requirement of its only path. Purchasing still has the stamp, so it works to recover both orders and delivery.

## Note 3: the card is not enough for the till

Cover the stamp. In the first pass, purchasing and the till fall: for the till you need the card **and** the stamp. In the next pass, orders falls because neither of its two paths is left. That is three additional losses. Correct the report: without the stamp, orders cannot be recovered either.

Note 6 does hold up. For delivery, the card alone is a complete path. Purchasing does not need to work.

## How to check the notes about files

In note 1, look for the repaired path in the record: it is not listed. Compare its current hash with the closing one, which is still the reference for that list.

In note 5, extract each of the other two lists from the chosen package with `tar -xOzf`, each one to a new trial name. Check that the extractions finished correctly. The extracted hashes match the closing and differ from those in the later record. The lists you kept in the store do match that record.
