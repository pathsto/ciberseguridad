---
original: 0598435c8e93
---
# The guide for adding another application

Fictional case. The federation is going to add one more application, `remos`, and someone asked an assistant for a guide. `remos` will check ID tokens with a function like the one you completed in the lab, and its API has the same name as the application. The guide was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command from the lab and what you expect it to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for `remos`**
>
> 1. Anyone can see the provider’s public key; what matters is that `remos` doesn’t take it from the token itself.
> 2. If reading a token shows the right issuer and the right audience, the provider made it.
> 3. A provider can sign with the same key for two organisations: that’s why the issuer is compared even if the signature passes.
> 4. `remos` makes up the nonce for each sign-in attempt, and then compares it with the one in the token.
> 5. A token without an expiry doesn’t pass if PyJWT is given the algorithm, the issuer and the audience.
> 6. An audience written as a list, with `remos` as the only name, is worth the same as one written as text.
> 7. If the provider closes someone’s account a minute after issuing their token, `remos` still accepts it in that same sign-in attempt, as long as it hasn’t expired.
> 8. An access token signed by the provider and addressed to `remos` also works for opening the session.
> 9. A token passing every check doesn’t say whether that person can delete other people’s bookings.

Whoever builds `remos` will follow the guide to the letter: whatever you don’t correct, they’ll do.
