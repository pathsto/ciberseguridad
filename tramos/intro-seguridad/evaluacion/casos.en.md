---
original: 4a4ad347b51a
---

# Cases to check yourself in Introduction to Security

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw from class 1 to class 7. No case says which class applies. Choosing it is part of the work.

## How to use them

1. **Answer.** Pick a case (A or B) and answer it **without notes, without searching and without help**: in writing, out loud while recording yourself, or explaining it to another person. Keep what you answered.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Compare and tick.** Read “To compare”, which also has the new fact for question 5, and tick the [checklist](lista.md) with your sentence next to each box.
4. **Another day, the variant.** Without looking at your earlier answers, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. It measures the same things with a different situation: don't expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has the same five questions, one per criterion of the checklist. In the fifth, several people propose different measures and you have to choose the one that deals with the problem. First you decide and predict what a record will show; then, in “To compare”, you look at the new fact and check.

---

## Case A · The gym's bookings

A neighbourhood gym takes class bookings through a web page. Each member logs in with their email and password and can open the receipt for their bookings, with name, time and phone number. The page has the HTTPS padlock.

On Monday, Lu logs in with Lu's own account, opens the receipt for Lu's booking, and the page shows another member's receipt. Lu reports it at the front desk. The rest of the bookings work and nobody missed a class.

At Tuesday's meeting:

- The owner says: “I think it was Rafa, who left angry in March. Rafa built the page and had the password to the admin panel.” Nobody has checked whether that account is still active or what the panel logs.
- The receptionist proposes forcing every member to change their password.
- The developer who maintains the page proposes that the receipt service check, on every request, that the requested booking belongs to the session's account, and deny it when that cannot be confirmed.
- The accountant proposes paying for a more expensive certificate for the padlock.
- A member who came to the meeting says: “I'd make the page ask us for the password again before showing any receipt.”
- A trainer offers: “Tonight I'll log in with the accounts of a couple of members I know and see how far it goes.” The gym has not commissioned anything from the trainer in writing.

1. **What is protected.** What is the affected asset? Which property was affected, and with what fact from the case? Separate what is on record from what is not.
2. **Who could and what is on record.** What do you have on Rafa: a motive, an opportunity, or evidence linking Rafa to the problem? What record would be needed, and what other explanation is still open?
3. **Risk and what to do.** Estimate likelihood and impact with criteria from the case, without percentages. Choose a risk response for this week and write down the residual risk.
4. **Within the permission.** Would you accept the trainer's offer? Compare what the trainer proposes with what the trainer was asked to do. What does Article 153 bis say, and what does the path require?
5. **The control that applies.** Of the measures proposed at the meeting, which one deals with this problem, and how far does it reach? Why do the others not? You ask the page's provider for a record of how it decides which receipt to deliver. Before reading “To compare”, write down what you expect it to say if your choice is right.

### To compare (A)

**The provider's record.** “The service that builds the receipt delivers it to any logged-in session that asks for it, without checking who made the booking. Lu's account authenticated with Lu's password. Rafa's account on the panel is still active; the panel log shows no changes to the receipt service since February.” Were you right? Explain the match or the difference and what this record does not show.

- **What is protected.** The asset is the information in other members' bookings (name, time, phone), not the page or the padlock. Confidentiality was affected: it is on record that Lu saw someone else's receipt. It is not on record how many receipts were seen or who else saw them. Availability was not affected: bookings still work. Class 1.
- **Who could and what is on record.** Leaving angry is at most a possible motive; having built the page and holding the panel password is an opportunity nobody checked. Neither links Rafa to the problem. You would need a log that links that account to a change in the service. The explanation of a mistake in how the service was built, with nobody touching it later, is still open. Class 2.
- **Risk and what to do.** High likelihood: it happened to a member using their own account, without doing anything unusual. Impact: other people's contact details exposed; no class is cancelled. A reasonable response: reduce, by asking for the service to be fixed, and meanwhile avoid, by removing the phone number from the receipt or no longer showing it online, at the price of members having to ask at the front desk. Residual risk: what has already been seen cannot be undone, and the fix may leave another receipt unchecked. Classes 1 and 3.
- **Within the permission.** No. The trainer has no commission, and logging in with other people's accounts is not covered by any permission in the case. Article 153 bis speaks of access without due authorization or exceeding the authorization held; you do not need to declare a crime in order to stop. The path requires written authorization to practise on systems that are not yours, stating who commissions it, what, until when and what is left out. The right thing is to leave a written query for the owner. Class 4.
- **The control that applies.** It is broken access control, and what deals with it is the developer's proposal: the service that delivers the information has to check the permission on every private request and deny by default. Changing passwords does not help, because authentication worked: Lu logged in as Lu. Asking for the password again does not help either: that is authentication too, it would confirm once more that Lu is Lu, and the service would still deliver the other member's receipt. The certificate does not help, because TLS protects the path, and the other member's receipt was delivered by the server itself. The record matches that choice. It does not show that nobody else saw other people's receipts, nor does it fully rule out Rafa: it says what the panel logs, not what happened outside it. How far it reaches: the fix covers the receipt; other private pages on the site need their own check. Classes 5, 6 and 7.

---

## Case A2 · Variant (another day)

A school's parents' association buys supplies from an online shop. To log in to the account, the shop asks for the password and a one-time code from an app on the treasurer's phone. On Thursday night, the treasurer received an email imitating the shop: “Your order is delayed, please confirm your details.” The treasurer followed the link and typed the password and the code into that page. The page had a padlock. On Friday an order for 30 boxes of felt-tip pens appears in the account, and nobody in the association recognizes it. It has not been paid for or shipped yet.

The shop sends an extract from its log: the order was placed on Thursday at 21:14 from the treasurer's user, in a session started at 21:02 with a valid password and code, from a device that account had never used.

At the meeting:

- One parent says: “It was the treasurer. The log says the order came from the treasurer's user.”
- A pupil's grandparent, who helps out at the association, says: “I'd change the password, ask the shop to cut off anything left open, and check that nobody touched the email or the phone used to recover the account.”
- Another parent says: “Nothing could have been taken on that page: it had the padlock, just like the shop.”
- A third parent, who works in IT, proposes raising the account's minimum password length to 20 characters.
- The secretary proposes asking the shop to review how it decides who sees each invoice.

The committee commissioned the parent who works in IT, in writing, to review the shop account's settings together with the treasurer on Saturday. That parent offers to do something else as well: “I'll log in to the association's email with the password the treasurer gave me last year, to see whether they touched that too.” The commission does not mention the email.

1. **What is protected.** Which assets are at stake? Which property was affected, and with what fact? Separate what is on record from what is not.
2. **Who could and what is on record.** What do you have on the treasurer: a motive, an opportunity, or evidence linking the treasurer to the order? What record would be needed, and what other explanation is still open?
3. **Risk and what to do.** Estimate likelihood and impact with criteria from the case. Choose a risk response and write down the residual risk.
4. **Within the permission.** Would you accept the parent's offer? Compare what is proposed with what that parent was asked to do. What does Article 153 bis say, and what does the path require?
5. **The control that applies.** Of the measures mentioned at the meeting, which one deals with this problem, and how far does it reach? Why do the others not? You ask the shop what changed in the account after the 21:02 session. Before reading “To compare”, write down what you expect to find if your choice is right.

### To compare (A2)

**The shop's reply.** “At 21:20, from that same session, the account's recovery email was replaced with another one. The session is still open. We cancelled the order.” Were you right? Explain the match or the difference and what this reply does not show.

- **What is protected.** Assets: the shop account, which can buy in the association's name, and its password, which is now in the hands of whoever built the fake page. The integrity of the orders was affected: there is one nobody in the association authorized. So was the confidentiality of the password: it is on record that the treasurer typed it into that page. It is not on record who was behind it or what else was done in the account. Classes 1 and 5.
- **Who could and what is on record.** This time there is evidence: the log links the order to the treasurer's user. But it links the account, not the person. The treasurer typed the password and the code into someone else's page, and the session started from a device the account had never used: anyone who had those details that night had the same opportunity. To attribute the order to a person you would need more than the user: for example, which device the treasurer uses and what the shop logs about that other device. Class 2.
- **Risk and what to do.** High likelihood of another use while the password is still the one typed into the fake page and the session is still open. Impact: purchases in the association's name and, if someone touches the recovery settings, losing the account. A reasonable response: reduce, by replacing the password, asking for sessions to be closed and checking the recovery contacts, and avoid the immediate harm by asking that the order not be paid for or shipped. Residual risk: whatever was seen or done in the account while the session was open, and an access method that can be fooled the same way again. Classes 3 and 5.
- **Within the permission.** In part. Reviewing the shop account with the treasurer on Saturday is covered: the committee commissioned it in writing, and the object, the action and the time frame match. The email is not: it is another object, and the treasurer having shared the password a year ago is not permission to log in now. You accept the shop review and leave a written query for the committee and the treasurer about the email. Article 153 bis speaks of access without due authorization or exceeding the authorization held: having a commission does not cover what is left out of it. The path requires written authorization with a scope. Class 4.
- **The control that applies.** It is a credential problem, and what deals with it is the grandparent's proposal: replace the password (and any other account that repeats it), ask for open sessions to be closed, and check the recovery contacts and methods. Raising the length does not help: the password was not guessed, it was typed into the fake page, and a 20-character one is handed over just the same. The fake page's padlock only says the connection was encrypted up to the server with that name, which was not the shop's: it does not assess the honesty of whoever is on the other side. Reviewing who sees each invoice is authorization, and here the shop received a valid password and code. The reply matches that choice: the session was still open and someone touched the recovery settings, so changing only the password was not enough. It does not show who was behind it, and it says nothing about the association's email. How far it reaches: a code typed by hand does not resist the deception of a site that impersonates another; if the shop offers a method that binds the proof to its domain, that stops it from happening again the same way. Classes 5, 6 and 7.

---

## Case B · The practice's appointments

A psychology practice takes appointments through a form on its page. The form asks for a name, a phone number and the reason for the consultation. The page has HTTPS, and the browser verifies the identity of the practice's server.

Ema asked for an appointment over a bar's wifi. The next day, the waiter said to Ema: “I saw you were booking with the psychologist.” Ema writes to the practice: Ema wants to be assured that, from a network like the bar's, nobody can find out what Ema asked about or that Ema made the request at all.

At the practice's meeting:

- The secretary says: “I think the bar owner watches whatever goes through that wifi. The neighbours have already complained about the owner.”
- The receptionist says: “I'd tell Ema that what was written can't be seen, but that Ema connected to us maybe can. If that matters, better not to book from other people's networks.”
- One of the psychologists says: “The page has the padlock; with that, nobody at the bar can find out anything about what Ema does on it.”
- The person who maintains the page proposes encrypting the database where the forms are stored.

The director commissioned a technician, in writing, to check what can be seen on a wifi network when the appointment form is sent, using a router and a phone belonging to the practice and test data, on Thursday. The technician offers: “On Thursday I'll set up the network with the practice's router, send a test appointment from the practice's phone and look at what can be seen from that network.”

1. **What is protected.** What is the asset? Which property is Ema worried about? Separate what is on record from what is not.
2. **Who could and what is on record.** What do you have on the bar owner: a motive, an opportunity, or evidence linking the owner to what the waiter said? What record would be needed, and what other explanation is still open?
3. **Risk and what to do.** Estimate likelihood and impact with criteria from the case. Choose a risk response and write down the residual risk.
4. **Within the permission.** Would you accept the technician's offer? Compare what is proposed with what the technician was asked to do. What does Article 153 bis say, and what does the path require?
5. **The control that applies.** Of what was said at the meeting, which one deals with Ema's requirement, and how far does it reach? Why do the others not? Before reading “To compare”, write down what you expect the technician to see from the test network and what you expect them not to see.

### To compare (B)

**The technician's report, within the commission.** “From the test network you can see the server's IP address, port 443, the time of each submission and its size. The page path and the form fields cannot be seen: they travel inside TLS. That IP address is shared by many sites hosted with the same provider. But the practice's site name can be seen too, in two places: the phone used the name service (DNS) offered by the network, and the query for that name travelled unencrypted; and when starting TLS the phone sent the name in the clear, because the server does not use ECH, the extension that encrypts it.” Were you right? Explain the match or the difference and what this report does not show.

- **What is protected.** The asset is the information in the request (the reason, the name, the phone number) and also the fact that Ema asked for an appointment at that practice. Ema is worried about confidentiality. It is on record that the waiter said they knew Ema was booking. It is not on record how the waiter knew, or that the waiter saw the reason. Classes 1 and 6.
- **Who could and what is on record.** The bar owner runs the network: the owner has the opportunity to look at what goes through it. The neighbours' complaints do not link the owner to this event. Nothing links what the waiter said to anything observed on the network. It is still open that the waiter saw the phone's screen, or overheard something. You would need to know what the bar's network logs and who looks at it. Class 2.
- **Risk and what to do.** For the reason for the consultation, low likelihood while the channel is properly configured. For the fact that Ema connected to the practice, high likelihood if someone looks, because which site the phone connects to is visible to whoever runs the network. High impact for Ema: it would be known that Ema sees a psychologist. A reasonable response: do not promise more than the channel covers, and say so on the page; avoiding the remaining risk is each patient's decision, by not using other people's networks to book, at the price of convenience. Residual risk: on any network, whoever runs it can see which address the phone connects to and, while the name travels in the clear, which site; with mobile data the observer changes, it does not disappear. Classes 3 and 6.
- **Within the permission.** Yes, as proposed. The commission is in writing, and the object (a network and a phone belonging to the practice, with test data), the action (looking at what can be seen) and the time frame (Thursday) match. It does not touch other people's networks, devices or data. If the technician later proposed running the test on the bar's wifi or with real appointments, that would be left out and would need a query. Article 153 bis speaks of access without due authorization or exceeding the authorization held; nothing is exceeded here. The path requires written authorization with a scope, and it is there. Class 4.
- **The control that applies.** The requirement is about the channel, and the answer is “in part”. The receptionist gets it right: HTTPS covers the path and the form fields, so Ema's reason, name and phone number cannot be seen from the bar; it does not cover which server the phone connects to, and the time and size of the submissions can leave clues. The psychologist promises too much. Encrypting the database protects the forms stored on the server, which is another place: it does not change what can be seen on the bar's network. A reasonable prediction was “the IP address, the port, the time and the sizes can be seen; the path and the fields cannot”. The report corrects it on one point: a shared address does not by itself identify the practice, but the site name does, and it travels in the clear in the DNS query and when TLS starts. So from the network you can tell that the phone connected to the practice even though the address belongs to many sites. If the phone used encrypted DNS, the query would no longer be visible; the name sent when TLS starts would stay in the clear as long as the server does not use ECH. It does not show that the bar owner looked or how the waiter knew, and a test network is not the bar's: another phone may look up names in another way. Classes 5, 6 and 7.

---

## Case B2 · Variant (another day)

A book club has a page where each member publishes reviews. The page shows each review in a paragraph, exactly as its author wrote it, to everyone who visits. The site has HTTPS.

On Tuesday, several members report that when they opened a review the page behaved strangely: a window nobody asked for opened, with a message the club did not write. The page's log shows that the review was published on Monday from Paz's account. Paz says yes, Paz published it, and copied the text from another site.

At the meeting:

- The president says: “Paz did it on purpose. Paz is always complaining about the club.”
- The treasurer proposes making everyone change their password.
- The secretary says: “We have HTTPS. I think the problem is in each person's computer.”
- The person who maintains the page proposes applying output encoding for HTML text when putting each review into its paragraph.
- A member who is a librarian says: “I wouldn't accept any more reviews with text copied from other sites. Each of us should write our own.”
- A member who studies programming offers to publish tonight, on the page everyone uses, test reviews with different pieces of code “to see which one runs”. Nobody asked for this.

1. **What is protected.** Which assets are at stake? Which property was or could be affected? Separate what is on record from what is not.
2. **Who could and what is on record.** What do you have on Paz: a motive, an opportunity, or evidence linking Paz to what happened? What record would be needed, and what other explanation is still open?
3. **Risk and what to do.** Estimate likelihood and impact with criteria from the case. Choose a risk response and write down the residual risk.
4. **Within the permission.** Would you accept the member's offer? Compare what is proposed with what that member was asked to do. What does Article 153 bis say, and what does the path require?
5. **The control that applies.** Of the proposed measures, which one deals with this problem, and how far does it reach? Why do the others not? You ask the person who maintains the page to show you how a review's paragraph is built. Before reading “To compare”, write down what you expect to find if your choice is right.

### To compare (B2)

**What the person who maintains the page shows.** “The text of the review is put into the paragraph exactly as it arrives, without output encoding for HTML text. In a test copy, with the encoding, the same review shows up as text and no window opens.” Were you right? Explain the match or the difference and what this test does not show.

- **What is protected.** Assets: the club's page, which has to show reviews as text, and the people who read it, because the harm falls on them. The integrity of the page was affected: it shows something the club did not write. It is on record that the browser did something nobody asked for when that review was opened. It is not on record what else that code did, or that it took any data. Classes 1 and 7.
- **Who could and what is on record.** This time there is evidence linking Paz to the review: the log says it came from Paz's account, and Paz says so too. What is not on record is the intent. Complaining about the club is at most a possible motive, and it does not say that Paz knew what the copied text did. That Paz pasted it without knowing is still open. To speak of intent you would need other evidence, for example that the code was not in the original text on the other site. Class 2.
- **Risk and what to do.** High likelihood: it happens to whoever opens that review. Impact: the harm falls on the reader, and we do not yet know what the code does. A reasonable response: avoid for now, by taking that review off the page, and reduce, by asking for output encoding. Residual risk: whatever the code already did in the browsers of those who opened it, and other places on the page where members' texts are shown without being checked. Classes 3 and 7.
- **Within the permission.** No. Nobody asked for it, and publishing code on the page everyone uses affects other people. Article 153 bis speaks of access without due authorization or exceeding the authorization held. The path requires written authorization, with a scope; a test like that is done on a copy, not on everyone's page. Class 4.
- **The control that applies.** It is a case of cross-site scripting: the review reaches the browser as part of the page and not as text. What deals with it is the proposal of the person who maintains the page: output encoding for HTML text in the paragraph. Refusing copied text does not fix it: the problem is not where the text came from but how the page puts it in; a review typed by hand with the same characters does the same, and the page has no way of knowing whether a text was copied. Changing passwords does not fix the page: nothing in the case says a credential failed, and the review came from its author's account. HTTPS protects the path, and the code comes from the very content the server delivers. The test matches that choice. It does not show what happened on each member's computer or that Paz did it on purpose. How far it reaches: the recipe applies to text in a paragraph; if the review were used in a link or with formatting, the use has changed. Classes 5, 6 and 7.

---

> Fictional cases written for Paths To, under the same licence as the rest of the material (CC BY-SA 4.0).
