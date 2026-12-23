---
original: 69ebf747f112
---
# Solution: the flaw in the receipts

First compare your table from part 2 by its reasons, not only by its actions.

## Part 1. The texts

1. A clear and detailed description, and how it was discovered, so it can be repeated. INCIBE-CERT does the publishing, and it also coordinates with the product’s owner. Its list of actions that aren’t allowed includes sharing the flaw with third parties.
2. To prompt an action, above all by those who have the program installed. It might not be needed if there are few of them and the vendor tells each one. The same text says that, if the flaw could put lives in danger, it may be prudent to wait until fewer systems are left unfixed, as long as nobody is using it. If you noted that, it’s valid too. Both ideas come back in part 6.
3. There has already been contact; whoever reported it has tried several times; there’s been no answer for at least two weeks; and the agreed date has passed or, if there was no date, six weeks since the last reply. Then the guide offers publishing, with a copy to the vendor a few days before, or looking for a coordinator.
4. That the agreement no longer has any effect in practice. Everyone has to be ready to publish whatever advice there is at that moment.
5. OWASP says the details come out 30 days after the fix. Project Zero’s page says they come out on day 90, whether the fix came out on day 47, on day 90 or never. To know which rule Project Zero has today, its own page is the one that counts. OWASP is still useful for comparing the three ways.

If a page had changed when you opened it, what it says that day is what counts. Note the date.

## Part 2. The eight events

| No. | Day | An answer that holds up | Also possible | What doesn’t hold up |
|---|---|---|---|---|
| 1 | 0 | **Wait** until day 10. She told whoever can fix it and was given a short deadline | — | Publishing: nobody has had time to read the report |
| 2 | 12 | **Insist.** The promised time has passed and Renata has written only once | Asking for a coordinator now, if she thinks nobody reads that address | Publishing everything: an unanswered email may be lost |
| 3 | 20 | **Wait** until 75. They repeated the flaw, gave a date and she accepted it | Proposing a warning with the measure to Fabián, if you say why it’s worth the clue it gives | Publishing everything: someone is working on it and nobody is using it, as far as is known |
| 4 | 62 | **Ask a coordinator for help.** She has already insisted twice | Insisting through another route, such as the company’s phone. Waiting until 75, which is the agreed date, if she says what she’ll do that day. A warning with the measure, if you tell Fabián first and say why the silence outweighs the agreed date | Publishing everything: the agreed date hasn’t come and there are no signs of use |
| 5 | 75 | **Wait** until 110. There’s a reason, something to test and news every week | Asking for a shorter date, or a coordinator, because there have already been 55 days of silence. A warning with the measure, because turning off receipts protects from today | Waiting without a date |
| 6 | 82 | **Publish a warning without details**, on the forum, and tell Fabián right away | Adding the coordinator to reach more libraries, without delaying the warning. Publishing everything, if you say what the libraries gain from the steps and who else you’re giving them to | Waiting until 110: there are readers who are already being deceived |
| 7 | 96 | **Publish a warning without details**: “Install 4.3; it corrects what we described on day 82” | Insisting that Fabián say so in the notes. Publishing everything, because there’s a fix and the attacker already knows the flaw | Waiting in silence: with “improvements to receipts” nobody knows it’s urgent |
| 8 | 120 | **Publish everything.** There’s been a fix for 24 days, 240 of 300 have it and the other 60 have been written to | Waiting two more weeks, with a date, and using that time to reach the 60 | Waiting “until all of them have it”: that may never happen |

**The changes most worth looking at:**

- **From 5 to 6.** The agreement ran until 110, and it held while nobody was using the flaw. The calls and the receipts opened at night change that. A warning saying “turn off ‘Online receipts’” lets each library protect itself that afternoon.
- **The warning has a cost.** It names the feature, and with that someone else may find the flaw. On day 82 it’s still worth it, because it’s already being used and there’s something to do. On day 20 that balance is more debatable, and besides, Renata has just agreed not to publish until 75. That’s why the warning is proposed to Fabián there. If you published it without his agreement, your answer has to say which fact justifies breaking it that same day, and the row brings no new one.
- **On day 62 there’s no single answer.** The fact is the silence. The CERT/CC card wouldn’t yet call this vendor non-responsive, because the agreed date hasn’t passed. That doesn’t prevent asking for help.

The ones left exposed are hardly ever Renata or Fabián: they’re the readers, who know nothing about this conversation.

## Part 3. The fixed deadline

1. **Day 89.** The report would give day 90. The sign, 82 + 7 = 89, comes first.
2. **7 days:** 96 − 89.
3. **Day 90**, 6 days before the fix.
4. **Day 60**, 36 days before the fix. The sign on day 82 comes later and no longer changes anything.
5. The differences:

| Days | The rule | Case by case | Who each one protects |
|---|---|---|---|
| 12 and 62 | Doesn’t publish. It says nothing about insisting or asking for help | Insist, coordinator | Moving sooner helps the readers. The rule doesn’t forbid it: it only sets the end |
| 82 | Publishes nothing until 89 | A warning with the measure | Warning that day protects the readers of the libraries that read the forum. The 7 days protect the vendor’s work |
| 89 | Publishes everything, without a fix | Not the details yet | The rule gives libraries a way to check their own case. Waiting avoids giving the steps to other attackers |
| 96 and 120 | Already published | A warning on 96; the steps only on 120 | Waiting gave 240 libraries time to install 4.3 before the steps came out. The 60 that are behind are left exposed when everything is published on 120; waiting two more weeks, with a date, gives them another chance. The rule doesn’t depend on nobody easing off |

6. The rule publishes on day 90. Case by case, from day 40 I’d insist, from 62 I’d look for a coordinator and, once 75 has passed, publishing is already an option; the guide asks for a copy to be sent to the vendor first. Here the rule protects the libraries better from an endless wait, and it doesn’t depend on Renata feeling like insisting.
7. **In favour of the fixed deadline:** “The vendor knew from the first day what date it had, the same as everyone else. Nobody has to guess whether an excuse is good. Without a date, the one who pays for the delay is whoever uses the program, and they don’t even find out”.
   **In favour of case by case:** “On day 89 the fix was a week away and Fabián was sending news. Publishing the steps that day gave more to attackers than to 300 small libraries, for whom knowing what to turn off was enough”.

Both can be sustained. What doesn’t hold up is “the fixed deadline is irresponsible” or “waiting is a cover-up”: neither says who it leaves exposed or on what fact.

## Part 4. One possible report

> **Subject:** flaw in online receipts, version 4.2
>
> Hello. I found a flaw on 1 March at 4 p.m., on a copy of version 4.2 installed on my computer, with made-up readers and no connection to any library.
>
> **What happens:** a receipt opens without signing in, and changing the number in the address shows someone else’s, with name, phone number and book. I expected it to ask me to sign in.
>
> **How to repeat it on a copy of your own:**
> 1. With “Online receipts” turned on, create two readers and a loan for each. On my copy they were 1 and 2.
> 2. While signed in, open receipt 1 and copy the address.
> 3. Sign out and open that address: the receipt shows just the same.
> 4. Change the 1 to 2: the other reader’s appears.
>
> **In the meantime:** on my copy, turning off “Online receipts”, in Settings, makes the address say “not available”.
>
> **What I didn’t test:** other versions, whether data can be changed as well as seen, or any library in use.
>
> **Contact:** renata@correo.example. Can you confirm that you were able to repeat it? I’d like to agree a date for making it known.

**What gets missed most:**

- **“It happens at the club’s library too”.** The notes say “didn’t look”. In the report it goes as something not tested.
- **The option has to be on.** Without that, the vendor follows the steps and sees nothing.
- **Steps 3 and 4 are two similar problems.** One shows the receipt without signing in; the other, someone else’s. If you put only one, half is missing.

If you already plan to publish on a fixed date, this is the place to say so, without threatening: “I usually make the details known after 90 days; if you need something else, let’s talk”.

## Part 5. The municipal library

1. **She does:** close the page; write down the day, the time, the page’s address and which button she clicked; tell the library. **She doesn’t:** try again, change the number, copy the data, take a photo or look for that person.
2. “I’m not going to test it: that library isn’t mine and nobody authorized me. With the time and the button I clicked, they can look at it in their log”.
3. “Hello. Today, 31 March, at 6:10 p.m., I renewed a book on your page and clicked ‘View my receipt’. Someone else’s appeared, with personal data. I closed the page; I copied nothing and didn’t test again. I don’t know the cause or whether it happens to more people. I suggest that whoever runs the system look at it soon, and consider turning that feature off in the meantime. My contact is renata@correo.example. Can you confirm this reached you?”

   The time is an example. What’s needed is for it to be there. If you noted the address and it has a loan number in it, that number may lead to someone’s data: send it only to whoever runs the system, not to an address that anyone reads.
4. She doesn’t know which program or which version they use. She also saw something different: here she clicked her own button, while signed in, and didn’t change any number. It may be the same flaw or another. She can mention that she knows of a similar one only if she doesn’t give the details, which are still private.

## Part 6. The pumps

**One answer:** “I don’t publish the details today. What decides it is that 14 cooperatives use it and all 14 already know: publishing today doesn’t let anyone protect themselves better, and it gives the steps to whoever wants to switch on the pump that’s left, with houses below. I write to the vendor to confirm that the visit on day 110 still stands. On 110, if it’s installed, I decide with them what to make known; it may be useful to people who make similar programs, and it no longer exposes anyone. I change sooner if someone tries to use it: I tell the cooperative and the vendor right away. If 110 is moved without a reason, I ask a coordinator for help”.

The 90 days and the finished fix are what stands out most, but neither says who gains from publishing today. **The question that decides is who can do something with the details in these ten days**, and the case names nobody.

You may prefer the fixed deadline here too, because a rule with exceptions loses strength. Then you have to write who it leaves exposed. Project Zero’s own page allows rare exceptions, to avoid large-scale harm that waiting would help prevent; 14 cooperatives perhaps don’t fit there, and that’s an argument too. What isn’t enough is “that’s what serious people do”.
