---
original: 21f6527c3e07
---
# Two programs, one port and messages that get lost

**Help allowed: documentation** in parts 1 to 4: the class texts, the [socket documentation](https://docs.python.org/3/library/socket.html) and the manual pages. It’s for looking up how something is written, not for being given the finished program. In parts 5 and 6, **no help**. Everything is free and needs no account.

**Before checking,** write down what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

The practice adds up to 200 minutes in six parts. You can stop at the end of any of them and go on another day with what you kept under “To pick up again”.

**What you need.** A Linux terminal, like the one in your virtual machine from the Architecture stage, and Python 3.10 or later (`python3 --version`). Make a folder, for example `~/redes07`, and work there with two terminals: one for the kitchen and one for the counter. Everything goes through `127.0.0.1`: nothing leaves the machine and no `sudo` is needed.

**If you use another system,** the programs should also run, but in part 3 the result may be different: write down which system you have. `ss` belongs to Linux; without it, skip that step. **If you can’t run Python,** write the programs and the predictions anyway, and compare them with the saved outputs in the solution. Write “read”, not “run”.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- `Address already in use`: another program has the port. See whether you left a kitchen open and close it with Ctrl+C. If it isn’t yours, use another number between 20000 and 30000 in both terminals.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- The client ends in “tiempo agotado” (timed out) when you expected an answer: check that the kitchen is still open and that the port is the same. The kitchen closes by itself after ten minutes without messages.
- To start clean, close the kitchen with Ctrl+C and open it again: the count starts from zero.

## 1. What a port identifies (25 min)

1. Read [§5.1 of Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/udp.html), from the beginning to figure 126. Answer in your own words and copy the short sentence you rely on:
   - Why isn’t the process number used to say who the message is for?
   - Why are 16 bits enough, if the Internet has many more processes?
   - How does the server know the client’s port? And the client the server’s?
   - What happens to a message that arrives when the queue is full?

   If the book’s page doesn’t open, go on with points 2 and 3, answer these questions with reading 1 and write down that you didn’t check them against the book.
2. This UDP header was put together by hand for the class, in hexadecimal, with the checksum left blank:

   ```text
   c3 50   4e 27   00 13   ?? ??
   ```

   Separate the fields. As a help, `0xc350` is 50000 and `0x4e27` is 20007. How many bytes of data come after it? What’s the longest message the Length field could announce, leaving other limits aside?
3. The kitchen answers `anotado, van 1` (“noted, 1 so far”). Write the first three fields of that header, in decimal.

**To pick up again:** keep the four answers and the two headers.

## 2. Two programs that talk (40 min)

1. Write `servidor_1.py` and `cliente_1.py`, from reading 1, by hand. Don’t paste them: as you write, note next to each line that uses `s` who does the work, the program or the kernel.
2. **Prediction.** You’re going to open the kitchen and run the counter three times. Write down which source port you expect each time, whether it’ll be the same one, and what number the last answer will say.

   ```sh
   python3 servidor_1.py 20007               # terminal 1
   python3 cliente_1.py 20007 "a1 2 pizzas"  # terminal 2, three times
   ```

3. With the kitchen open, run `ss -lunp 'sport = :20007'` in terminal 2. `-u` chooses UDP and `-l`, the sockets that are waiting. Which part of the output tells you the port, and which the program? Where’s the counter’s port?
4. **Prediction.** What happens in each case, with the kitchen still open?
   - You open another kitchen on the same port: `python3 servidor_1.py 20007`.
   - You open a web server, which uses TCP, on the same number: `python3 -m http.server 20007 --bind 127.0.0.1`. Ask it for something with `curl -I http://127.0.0.1:20007/` from another terminal and run the counter again.

   Check it. Close the web server with Ctrl+C.
5. With what you saw, correct this sentence: “port 20007 is the kitchen”.

**To pick up again:** keep the two programs and the outputs. Close the kitchen.

## 3. Nobody’s listening (35 min)

1. Complete `cliente_2.py`, from reading 2, and write down why the send goes inside the `try`.
2. Copy `servidor_1.py` as `servidor_2.py`. You’re going to give it a **rule** to simulate a loss. That way the loss always hits the same message and you can repeat the test. Add the rule and a variable that counts messages at the top:

   ```python
   regla = sys.argv[2] if len(sys.argv) > 2 else "normal"
   recibidos = 0
   ```

   and this right after `recvfrom`, before adding to `anotados`:

   ```python
               recibidos += 1
               if regla == "pierde-pedido" and recibidos == 1:
                   print("hago de cuenta que este pedido no llegó", flush=True)
                   continue
   ```

   The rule `pierde-pedido` means “loses the request”, and the message says “I’ll pretend this order didn’t arrive”. The datagram did arrive: the server throws it away. For the counter it’s the same as if it had been lost along the way.
3. **Prediction.** Complete the table before testing, with “answer”, “refused” or “timeout” in each box, and why:

   | Situation | `cliente_1.py`, unconnected | `cliente_2.py`, connected |
   | --- | --- | --- |
   | The kitchen is closed | … | … |
   | Kitchen with `pierde-pedido`, first message | … | … |
   | Kitchen with the rule `normal` | … | … |

4. Check all six. For the second row, close and reopen `python3 servidor_2.py 20007 pierde-pedido` before each client: the rule only applies to the first message it receives.
5. In which rows does it differ from one client to the other? If you only had `cliente_1.py`, which causes couldn’t you separate? What would you look at on the kitchen’s machine to separate them?
6. The reading said that the manual udp(7) and the kernel’s code don’t say the same thing. Which one does your first row prove right? Which systems does what you checked hold for?

**To pick up again:** keep the table with the boxes you got wrong. Close the kitchen.

## 4. Lost request, lost reply (45 min)

1. Copy `cliente_2.py` as `cliente_3.py` and make it insist:
   - up to **three** sends of the same message, waiting one second for each;
   - if an answer arrives, it shows it and ends with exit status 0 (`sys.exit(0)`);
   - if it times out or is refused, it writes that with the attempt number and goes on to the next one. After a refusal, have it wait a second (`time.sleep(1)`);
   - if all three fail, it says so and ends with status 1.
2. Add the rule `pierde-respuesta` (“loses the reply”) to `servidor_2.py`: with the first message, it **notes** the order, writes that it’s pretending the reply got lost and doesn’t answer. Where does it go, before or after adding to `anotados`?
3. **Prediction.** Complete this before testing:

   | Rule of `servidor_2.py` | What `cliente_3.py` writes, line by line | Orders noted at the end |
   | --- | --- | --- |
   | `normal` | … | … |
   | `pierde-pedido` | … | … |
   | `pierde-respuesta` | … | … |

4. Check it, with a freshly opened kitchen for each row, and always sending `"a1 2 pizzas"`.
5. Cover the kitchen’s terminal. Compare what the counter wrote in the last two rows. Is there anything there that tells you what got lost? Look at the number in the answer: would it work if there were another counter?
6. Change the wait in `cliente_3.py` from 1 to 3 seconds and repeat `pierde-respuesta`. Write down beforehand what you expect: does anything change?

   Then try it with another counter. Reopen the kitchen, with `pierde-pedido`. In a third terminal, have `python3 cliente_1.py 20007 "b7 1 empanada"` typed in, without running it. Run `cliente_3.py` with `a1 2 pizzas` and, while it waits, run the other one. If you don’t make it in time, reopen the kitchen and repeat with a longer wait.

   Compare what `cliente_3.py` wrote in the two runs and how many times `a1` was noted in each. Set the wait back to 1.
7. With the kitchen closed, run `cliente_3.py` and then `echo $?`. What do you know about the order in this case that you didn’t know with three timeouts?

**To pick up again:** keep the two programs, the table and the two outputs from step 6. Close the kitchen.

## 5. No help: no four pizzas (25 min)

Copy `servidor_2.py` as `servidor_3.py` and change it so a retry isn’t noted twice.

- The message is `ID ORDER`: up to the first space, the identifier. In `a1 2 pizzas`, the identifier is `a1`.
- The reply has to end with the number of orders noted.
- The three rules still work the same way.

`cliente_3.py` doesn’t change: why does it already do its part? Before testing, write down what each terminal will say with `pierde-respuesta`. Then check it by hand and with the checker:

```sh
git clone https://github.com/pathsto/ciberseguridad
sh ciberseguridad/tramos/redes/labs/07-puertos-udp/check.sh ~/redes07
```

The checker opens your programs on free ports of `127.0.0.1`, takes less than a minute and says what’s missing; `bien` is “fine” and `FALLA`, “fails”. If you can’t download it, test six things by hand: a new order, the same identifier again, the same text with another identifier, an earlier identifier after another order and the two loss rules. A “Todo bien” (all fine) doesn’t say your predictions and your explanation are right.

**To pick up again:** keep your program and the checker’s output. Close the kitchen.

## 6. No help: the nursery’s watering (30 min)

On paper. Fictional case, with records put together by hand for the class.

A phone sends a controller `ID regar 5`, which waters five more minutes. The controller does the same as your `servidor_3.py`: it remembers the identifiers in the process’s memory. The phone makes up to three attempts, and waits longer before the last one. That morning, the manager wanted to water **four times: 20 minutes**.

```text
PHONE
08:00:00  from 41001  r1 regar 5   attempt 1: timeout
08:00:01  from 41001  r1 regar 5   attempt 2: answer
08:10:00  from 41001  r2 regar 5   attempt 1: answer
08:20:00  from 41001  r3 regar 5   attempt 1: timeout
08:20:01  the manager closes the app and opens it again
08:20:30  from 52310  r4 regar 5   attempt 1: answer
08:30:00  from 52310  r5 regar 5   attempt 1: timeout
08:30:01  from 52310  r5 regar 5   attempt 2: refused
08:30:02  the manager writes: “it refused it, so it didn’t water”

CONTROLLER
08:00:00  from 41001  r1  orders 5 minutes
08:00:01  from 41001  r1  repeated
08:10:00  from 41001  r2  orders 5 minutes
08:20:00  from 41001  r3  orders 5 minutes
08:20:30  from 52310  r4  orders 5 minutes
08:30:00  from 52310  r5  orders 5 minutes
08:30:01  the program closes because of a fault
08:31:00  the program starts again
```

At 08:32 the phone makes the third attempt of `r5`. Hand in:

- how many minutes the manager wanted with each decision, how many the controller had **ordered** by 08:31, and how many after handling the 08:32 attempt. Count orders, not water;
- a verdict on the 08:30:02 note;
- what you’d propose changing, which failure each change fixes and which failure remains;
- what you can’t know from these records.

**To pick up again:** keep the count and your verdict before opening the solution.
