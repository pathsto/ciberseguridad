---
original: e22576597be2
---
# The refuge’s report

**Help allowed:** no help. You can use a calculator.

**Fictional case.** A mountain refuge is thinking about changing its bookings program. This card is **everything that’s known**, and there are no other dependencies:

1. It uses four services: Bookings, from supplier L; Billing, from M; Email, from N; and Backups, from O.
2. To use Bookings you have to sign in each time with N’s account, the same one as for Email. Billing takes from Bookings the list of who has to pay: without it, it doesn’t bill. Backups keeps everything on O’s own servers.
3. L charges 300 per month. From month 1 it’s going to charge 380. Another supplier does the same for 320, and moving costs 1200, once, before month 1. There are no other costs and the prices stay fixed.
4. Two years ago, the refuge paid L 900 to adapt the program. It isn’t refunded.
5. L’s screen shows, for each booking: person, date, deposit and food allergies. The JSON export brings person, date and deposit.
6. The refuge turned the export into CSV and read it back. Both files have 150 bookings and the deposits add up to 4500.
7. The new supplier says it takes CSV files. Nobody has tested it.

Someone wrote this report. **Three of the nine statements are wrong:** the card contradicts them.

> **What happens if we change**
>
> 1. If N stops working, Bookings and Billing stop as well as Email.
> 2. If O stops working, the other three services can still be used.
> 3. If M stops working, Bookings stops too, because the two are connected.
> 4. In month 20, leaving and staying add up to the same.
> 5. If the refuge is going to use the program for 18 months, counted from the price rise, it costs less to stay.
> 6. Counting the 900 for the adaptation, it’s only worth leaving from month 36.
> 7. When going from JSON to CSV, neither the number of bookings nor the sum of the deposits changed.
> 8. With the CSV, the new supplier would have everything L’s screen shows today.
> 9. With what’s on the card, it still isn’t known whether the new supplier can read that CSV.

For each statement, decide whether it holds. For each wrong one, write **the line of the card that refutes it** and **the shortest calculation or comparison** that shows it. Then correct it with the smallest possible change. For the others, note which lines support them.
