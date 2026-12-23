---
original: 2a1e1be0ac96
---
# The second copy

## Opening (4 min)

**Fictional case.** Something new is added to the print shop's complaint. The customer had ticked “blue cover”. Those two words appear in a copy the shop kept. On the network manager's sheet there are six lines of numbers. He insists he never saw the form.

Draw two possible routes for those two words. In one, the manager reads the order; in the other, he correctly guesses the kind of job without reading it. Circle the point where you would look for a difference. Keep both drawings without settling the complaint yet.

## A test with two witnesses (8 min)

A music school's office takes bookings through a web page. This second case is fictional too. There is a single connection between the browser and the booking server. The browser is the program the person booking a slot uses; the server is the program that receives the request. In between there is a network. We want to decide **which witness can attest to the instrument's name**.

The test sheet says:

| Witness | Part it keeps |
| --- | --- |
| Network device, on the path | Source address, destination address, time and amount of data |
| Booking application, at the destination | Arrival time and form with the field “instrument: cello” |

1. First we locate the word we are looking for. “Cello” is part of what a person wanted to communicate: the **content**. Finding the time of that booking is not enough.
2. Then we locate the observation point. In this case the application received the field. We can state that the value reached that program. Whether a person read it would be a different matter.
3. Finally we examine the other sheet. The data that describe the exchange are **metadata**. The network device kept some of them. The sheet does not include the field. That leaves unproven that it read it, but it does not prove that reading it would have been impossible either: maybe it noted down only a part.

Draw the browser, the path and the server in three columns. Copy each piece of data into the column that backs it. At the foot of the middle column write two sentences: one you could stand by if the device only noted down times, and another that would require knowing how the request was sent. In your drawing, cross out any arrow that implies handing the manager something that only appears at the destination.

Now imagine that the cello is the only instrument booked in the early morning hours. The time could steer a guess even if nobody on the path read the field. Next to the drawing, mark what additional data you used to make that inference and what would happen if night slots were opened for piano. Go back to the two original sheets: the guess changed, but neither sheet gained a field.

> **Source:** Electronic Frontier Foundation, [Why Communication Metadata Matters](https://ssd.eff.org/module/why-metadata-matters), original English edition; the class card links its official Spanish translation, [Por qué los metadatos son importantes](https://ssd.eff.org/es/module/por-qu%C3%A9-los-metadatos-son-importantes), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptation: summary and our own teaching cases.
