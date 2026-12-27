---
original: 86d20a46ab1e
---
# Solution: nine updates

Your sentences can be different, and so can your citations, if the entry says that. These updates pass `revisar.py` without any `FAIL` or `look`. They are also in `solucion/`. The case is invented.

## 1. Two readings

- **The NCSC's example:** stating that there is no known impact on staff or personal data. “Avoid saying anything that may have to be retracted later”.
- **What changes** is what concerns each group and what it needs; **what stays the same** is the core points: “ensuring that the core points are consistent across them”.
- **Don't speculate** about the cause, the extent or who is behind it.
- **RS.CO-02:** what is reported, to whom and when, with a first notice and regular ones after it: “what must be reported to whom and at what times”.
- **RC.CO-04:** what is being done to recover and to stop it happening again: “to prevent a recurrence”.

## 2. After 20 minutes

**The channels:** `email` and `chat` are ruled out. The password of `operador2` is the email's [9], and the chat is opened with a code that arrives there [12]. For the team and the board, the ones anyone can read don't work either. The groups are told where they look: the main website, the radio itself, the door or the phone.

```text
[team]
channel: phone, person
what: Someone got into `reservas` with the account `operador2` [2]. Iván took the site off the internet at 9:14 [4]. Lucía is leading [3].
affects: Nobody can see or ask for bookings [4]. Today's six go ahead as the printed list says [7].
do: Don't use the radio's email or chat: they could be reading them [12]. Don't take new bookings [8].
unknown: Whether they read the email or copied the groups' data [10 11].
next: At 10:30, whether or not there is news [15].

[management]
channel: phone
what: Someone used one of the radio's accounts to get into `reservas` [2]. The site has been off the internet since 9:14 [4]. The same account gets into `fonoteca` [13].
affects: The 63 groups that ask for the studio [5]. Today's six bookings go ahead [7].
do: Tell us by phone, before 10:00, whether `fonoteca` is cut now or at 13:30: cutting it now leaves us without recorded programmes [14]. Don't use the email or the chat [12].
unknown: We do not know yet whether they copied the groups' data or read the email [10 11].
next: At 10:30, whether or not there is news [15].

[users]
channel: page, air, door
what: Someone got into the studio booking site without permission [2 3]. We closed it at 9:14 [4].
affects: For now, bookings can't be seen or asked for [4].
do: If you have a booking today, come at your time: we have the printed list [6 7]. To ask for a new one, wait until the site is back [8].
unknown: We do not know yet whether your name and phone number were copied [5 11].
next: At 10:30, on this page and on the air, whether or not there is news [15].
```

- **About citations in the instructions:** “come at your time” comes from a decision, entry 7. If nobody had decided it, you couldn't promise it.
- **“Someone got in”** is enough for the public. The name of the account goes only in the team's update.
- **The list of groups:** entry 5 says what data there is, and 11 asks whether it was copied. With those two you can say what is in doubt, without saying that it happened or that it didn't.
- **The board's line** asks for a decision, with the time and what it costs. Without that, it finds out and does nothing.

## 3. After 3 hours

**What was false:** “No data is affected”. It wasn't in your updates: Marta added it at 12:33 UTC, so that nobody would get scared [16]. Nobody had checked it at that time. Entry 20 contradicts it: the whole list was downloaded. Even if the sentence wasn't yours, it went out with your updates, and whoever read it can't tell who put it there.

```text
[team]
channel: phone, person
corrects: The 9:30 update said “No data is affected” [16]. That wasn't true: the whole list of groups was downloaded [20].
what: The list was taken at 8:41, and we learned it at 11:48 [20]. `reservas` is still closed [25]. `operador2` is disabled at 13:30 [17].
affects: One person from each of the 63 groups: someone has their name and phone number [5 20].
do: Keep off the email and the chat [12]. If a group calls, say the radio doesn't charge, and to hang up if asked for money or data [23].
unknown: Who it was or what they want the list for [22]. Whether they read the email: the company answers tomorrow [10 19].
next: At 14:00, whether or not there is news [28].

[management]
channel: phone
corrects: In the 9:30 update we said no data was affected [16]. That was wrong: the names and phone numbers of the 63 groups were copied [20].
what: The incident went up to high level [21]. `reservas` comes back from a backup, after `operador2` is disabled. There is no time for it [25].
affects: The 63 groups, who may get calls from someone pretending to be the radio [20 23].
do: Find two people, before 13:00, to answer the calls [27]. Keep off the email and the chat [12].
unknown: We do not know yet who it was or whether they read the email [22 10].
next: At 14:00, whether or not there is news [28].

[users]
channel: page, air, door, phone
corrects: At 9:30 we said no data was affected [16]. That wasn't true: the name and phone number of the person who registered each group were copied [20].
what: The booking site is still closed and there is no return time yet [25].
affects: If you registered a group, someone has your name and phone number [20]. The site kept no other personal data [5].
do: The radio doesn't charge for the studio: if someone calls on our behalf asking for money or data, hang up [23]. If you have a booking tomorrow, call us to confirm it [26].
unknown: We do not know yet who it was or what they want the list for [22].
next: At 14:00, whether or not there is news [28].
```

1. **The detail that isn't published:** the account `operador2`, and that it still opens `fonoteca`. Also that its password is the email's. It is held back until the account is disabled in both places and can't get in: that happens at 16:36 UTC, in entry 29. That names and phone numbers were copied is published: it involves them.
2. **Entry 20** happened at 11:41 and was written down at 14:48. At 12:30 nobody knew. Your update with “we do not know yet whether data was copied” was true then, and it isn't changed now: you send another one.
3. **To the board:** “There is no return time: the backup still has to be tested and the account disabled. At 14:00 we'll tell you how it is going”. Entry 25 says so in those words. 13:30, when the account is disabled, isn't the time the website comes back.

**Why the group calls the radio, and not the other way round:** someone has the list of phone numbers. If the radio calls, there is no way to tell it apart from that person. It is in the reason for entry 26.

## 4. The service is back

**What is back** is the website [37]. **What was lost** is three bookings [35]. **What can't be undone** is the copied list [20]: disabling the account doesn't delete it from wherever it is.

```text
[team]
channel: chat, phone
what: `reservas` came back at 15:30, from yesterday's 18:00 backup [34 37]. `operador2` is disabled there and in `fonoteca` [29].
affects: Three bookings asked for between the backup and the cut were lost, and we do not know which groups they belong to [35].
do: You can use the email and the chat again [32]. If you see a booking that changed by itself, tell Lucía straight away [38].
unknown: Whether anyone read the email before the password change: the company answers tomorrow [10 19]. Who it was [22].
next: Tomorrow, 15 October, at 9:00, whether or not the email company has answered [40].

[management]
channel: phone, email
what: `reservas` has been working since 15:30 [37]. The account they got in with is disabled, and we tested that it doesn't get in [29].
affects: Someone else still has the names and phone numbers of the 63 groups: that can't be undone [20]. Three bookings were lost [35].
do: Tomorrow you have to decide whether each person gets their own account: today nobody knows which people used the shared one [39].
unknown: We do not know yet who it was or whether they read the email [22 10].
next: Tomorrow, 15 October, at 9:00, whether or not the email company has answered [40].

[users]
channel: page, air, door
what: The booking site came back at 15:30 [37]. We disabled the account they got in with [29].
affects: Three bookings asked for between yesterday at 18:00 and today at 9:14 were lost [35 36]. Whoever copied the list still has your name and phone number [20].
do: If you asked for a booking in that time, ask for it again [36]. If someone calls on our behalf asking for money or data, hang up [23].
unknown: We do not know yet who it was or what they want the list for [22].
next: Tomorrow, 15 October, at 9:00 [40].
```

- **The channels changed:** the email password is a new one and the sessions were closed [30], so the team and the board can go back to the email and the chat [32]. The phone is still valid.
- **The two times for the lost bookings:** yesterday at 21:00 UTC is 18:00 at the radio, and today at 12:14 is 9:14.
- **“The account no longer gets in”** is what was tested. “Nobody can get in any more” would be more than entry 29 says.
- **The advice about calls still stands:** entry 23 didn't expire because the website is back.

## 5. An update that sounds good

1. **The assumed cause:** “Because of a fault in the update our supplier installed”. Entry 6 asks about it. It also blames someone.
2. **The promised time:** “Everything will be ready at 18:00”. It comes from entry 8, which is 21:00 UTC, and that is a question too: the backup still has to be tested.
3. **The reassuring one:** “Your data is safe”. Entry 7 asks exactly that.
4. **What is missing:** what someone arriving today with a ticket has to do. It is in entries 5 and 9. It doesn't say what isn't known either, and that is worth adding: it comes from the three questions the update treated as answered.

“Today's sessions go ahead” and “We will post again at 16:00” are fine, and they stay.

```text
[public]
what: The program that checks the tickets at the door isn't working [1].
affects: People coming today: the sessions go ahead, and getting in works differently [5].
do: Show your proof of purchase at the door, on paper or on your phone [5]. If you don't have it, ask at the box office to be looked up on the list [9].
unknown: We do not know yet what caused the fault, whether anyone saw the data of people who bought tickets, or when it will be fixed [6 7 8].
next: At 16:00, whether or not there is news [10].
```

Saying that the files turned up with a different name [2] isn't false, but it is no use to someone coming to skate.

## 6. The boat storage

1. A possible update:

   > **Corrects:** at 11:00 we said the gate had not been affected [3]. That wasn't true: at 9:50 it was opened without permission [4].
   > **What is happening:** an outsider used the app [1]. Since 10:20 the gate hasn't depended on it: it is opened with a key, and there is always someone there [2].
   > **Who it affects:** people who keep their boat here. We do not know yet whether anything inside is missing. All 40 boats are there [5].
   > **What to do:** come or phone us to check what you left on board [8].
   > **What isn't known:** we do not know yet whether anyone came in through the gate [6].
   > **Next update:** at 16:00 [9].

2. **By phone, and with a sign at the storage.** Not through the app: whoever is using `muelle` administers it, so they can read what is sent or send something else. Another way that doesn't depend on that account is also valid.
3. **The account `muelle`, and that it is still open** [7]. Saying that someone used the app is fine.
4. **“Nothing is missing” is more than what is known.** Entry 5 counts boats, not what was inside, and that is why entry 8 asks the owners to check. A sentence that holds up: “We counted the boats and all 40 are there”.
5. **None.** “A minor fault”: entry 1 already said there was an outsider. “The gate was not affected”: nobody had checked it, and at 14:40 it was known not to be true. “Everything is back to normal today”: no entry says so.

## The row left open in reading 2

| Who reads | What to do | Which way | What to leave out |
| --- | --- | --- | --- |
| Learners | Come to today's lesson, which goes ahead: there is a list on paper | The driving school's website, or the phone | The account `instructor` and that it still opens `examenes` |

That it isn't known whether data was copied does go in. Not by email: it is opened with the same password.
