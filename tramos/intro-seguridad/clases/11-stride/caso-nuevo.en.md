---
original: 6cdaee921d18
---
**Help allowed:** None. New sheet, by hand, with the readings and the previous rows closed.

# Court bookings at La Volea

## A system you have not seen (40 min)

**Fictional case.** La Volea rents out padel courts. This is its diagram:

- **Entities:** E1 Player, E2 Employee, E3 Owner, E4 Luz Norte (the company that runs the lights).
- **Processes:** P1 Bookings, open to anyone. P2 Administration, with an account.
- **Data stores:** D1 Schedule, D2 Prices.

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 → P1 | Name, phone number, court and time |
| F2 | P1 → E1 | Prices; taken times, with name and phone number of whoever booked |
| F3 | P1 → D1 | The booking |
| F4 | D1 → P1 | Bookings |
| F5 | D2 → P1 | Prices |
| F6 | E2 → P2 | Password and cancellations |
| F7 | E3 → P2 | Password and new prices |
| F8 | P2 → D1 | Cancellations |
| F9 | D1 → P2 | The day's bookings |
| F10 | P2 → D2 | New prices |
| F11 | P2 → E2 | The day's bookings |
| F12 | P2 → E4 | Times with lights |
| F13 | E4 → P2 | Each night's consumption |

The owner tells you:

> The page shows who booked each time, with the phone number. Nobody hacked anything: we set it up that way so people can swap slots.
>
> The three employees log in with the same account, “mostrador”, which I gave them. It is for canceling. On Saturday a paid booking turned up canceled. The system says “mostrador, 18:40”. All three say it was not them.
>
> That account cannot touch the prices. On Tuesday I tested it myself from the “mostrador” account and it did not let me.
>
> Luz Norte sends us the consumption over the internet, with TLS. We know it is them because the message starts with the company's name.
>
> On Sunday the page was down all morning. People played anyway, because every night we print the next day's schedule. As for booking, nobody could.
>
> I do not know whether someone can change the schedule without going through the programs.

Hand in a list of threats the owner can review without asking you anything. It has to use all six categories at least once. Add a five-line note that separates what already happened, what could happen and what is not known.

Before opening the reference, note in how many rows you expect a “Yes”. Then compare and explain each difference.

**To pick up later:** keep your version and the corrected one. In what you hand in you will say which criterion made you hesitate.
