---
original: 9d022144f5d3
---
# Tomás’s notes

Fictional case. Tomás finished setting up the music school’s network and left these notes for whoever maintains it. They’re tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a calculation by hand or one line of Python, with what you expect it to give. For the correct ones, write what supports them.

> **Notes for maintaining the network**
>
> 1. With /26, `192.168.40.130` and `192.168.40.180` are on the same network, because both fall between `.128` and `.191`.
> 2. With /22, `10.4.8.20` and `10.4.11.20` are on different networks, because the third number changes.
> 3. A /27 network has 32 addresses, but with the router in place there are 29 left for the machines.
> 4. A machine can be given `10.4.9.255/22`, even though it ends in 255: it isn’t its network’s broadcast address.
> 5. If the computer concludes that the printer is on its network, the printer concludes the same about the computer.
> 6. Two machines with different prefixes can deliver packets to each other directly in both directions: that’s the case of `10.4.1.5/24` and `10.4.1.9/28`.
> 7. If the addresses from `.96` to `.159` are free in a block, and no others, a /26 network fits there.
> 8. A plan that leaves gaps between networks can be just as valid as one that puts them side by side.
> 9. Being plugged into the same switch isn’t enough for two machines to deliver packets to each other directly.

Whoever receives these notes is going to add machines by following them to the letter.
