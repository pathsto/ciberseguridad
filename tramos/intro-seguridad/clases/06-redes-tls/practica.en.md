---
original: a4fb112bcfc8
---
Help allowed: No help. First by hand, from memory and in your own words. After that, use only the class materials.

# Six transmissions · 166 min

**Fictional case.** A labeling desk is trying out two public marks: LUNA and RAMA. It tests sending them as they are, with the letters reversed, or over TLS 1.3. In the second mode the receiver reverses the letters back; it does not need a key. The desk wants to prevent someone on the path from recovering the mark by reading or reordering letters. You have to choose a mode and decide whether searching for the word in the payload is enough to certify it.

These are six independent tests. The network headers, ports, times and order are synthetic. In TLS mode two local endpoints negotiate in memory, and only the application record that was sent is kept, not the negotiation. It is not captured traffic. The other two modes are controls of the model. The reception sheet comes from the program, not from the observer.

**Limit:** work offline. Do not capture, do not pick interfaces, do not open other people's data, and do not use privileges, keys or decryption functions. If you are missing a tool or cannot isolate it, use the printed round below. There is nothing to install. Choose one round; do not add up times or mix ports.

The lab and its outputs keep their Spanish names and labels: `fila` (row), `origen` (source port), `bytes`, `carga` (payload), `modo` (mode), `recibido` (received word), `directo` (direct), `inverso` (reversed), `si`/`no` (yes/no).

## 1. Set up the contrast (20 min)

Without looking at any table, draw sender, observer and receiver. For each mode, predict what each of them would see and whether the receiver could obtain the mark. Write down which two results would be hard to tell apart if you only searched for letters in order. Settle on a result that would make you withdraw your initial recommendation.

Split the sheet in two. On the left put row, source port, destination, payload bytes, sequence found and position. On the right leave room for reported mode, received word, conclusion and limit. Do not fill in the right side yet.

**To pick up again.** Keep the drawing, your predictions and the split sheet. When you come back, choose the local round or the printed one before looking at the rows.

## 2. Rebuild the intermediate view (35 min)

Each group of two characters represents one byte in hexadecimal. It uses the digits 0 to 9 and the letters a to f. Count groups, not characters.

**With tools you already have.** From the stage folder, go into `labs/06-redes-tls`. Read its README (in Spanish) and run `sh preparar.sh` in a clean local copy. The program creates a test certificate for the TLS mode. For signing we use P-384 for now. It is not post-quantum: it will have to be replaced. In Wireshark (packet viewer), without starting a capture, go to View → Name Resolution and uncheck the options for resolving network, transport and MAC addresses. Then open the file `trabajo/mesa.pcap` through File → Open. If you do not have the viewer, use `trabajo/mesa.txt`. Do not open `extremos.txt` yet.

In Wireshark only, expand IP and TCP in each row. Read the addresses, the ports and the TCP data length (`tcp.len`), not the total length. In these fabricated packets the payload starts after 40 bytes of headers, hexadecimal offset 0028. You can select the data to find them in the bytes pane. Do not rely on the viewer labeling the application protocol.

In `mesa.txt` the headers have already been left out: read the addresses and the destination port in the heading, and the source port and the length in each row. The groups that follow are the payload. In either view, check the count by hand on one long row and one short row.

**On paper.** In the following table, which comes from a local run, the groups after the third column are the whole payload. First cover the length and count the groups; uncover it to compare. The source of every row is 127.0.0.1, and the “origen” column gives its port.

```text
127.0.0.1 → 127.0.0.2:55000 | fila origen bytes carga(hex)
1 51346 26 17 03 03 00 15 14 65 6d 69 36 29 a8 ab 9e a6 68 e9 7c 28 ce 69 b0 60 ee e0 59
2 51882 4 4c 55 4e 41
3 53300 4 41 4d 41 52
4 52817 26 17 03 03 00 15 80 69 d1 22 39 39 6d 08 ff 69 29 d6 ff 50 88 94 e6 e0 96 8b 5f
5 52684 4 41 4e 55 4c
6 53777 4 52 41 4d 41
```

On either route, copy onto your sheet the first and last two groups of each row. Before the next step, predict which rows would remain if you hid the ones carrying up to four bytes of payload. If you use the viewer, compare the length and those groups with the local table before moving on to the filter.

> **Later reference:** Sharpe, Warnicke and Lamping, [Wireshark User’s Guide](https://www.wireshark.org/docs/wsug_html/), §§5.2, 6.3 and 7.9, GNU GPL (ch. 13). Link only, without reproducing the manual. Our own procedure and samples. To go further, look up the payload length (tcp.len) and the source port (tcp.srcport) in the [Wireshark TCP field reference](https://www.wireshark.org/docs/dfref/t/tcp.html) (link only).

**To pick up again.** Keep the sheet with the six ports and your prediction about the filter. Pick up with the same round, without generating it again, and try the selection.

## 3. Test two rules (30 min)

In Wireshark apply the display filter `tcp.len > 4`; on paper or in the text file, cover the rows that do not meet it. Write down the visible numbers, remove the filter and check that all six come back. Explain what would have been left out of the report if you had worked only with the selection.

Search **each payload**, without joining rows, for the sequences `4c 55 4e 41` (LUNA) and `52 41 4d 41` (RAMA). Mark where they start, counting from one, or write down “no match”. Repeat with both sequences reversed. Document how you would refute the rule “if the literal search fails, there was TLS”. Before uncovering the reception, propose an explanation for each row and keep your hypotheses apart from the observations.

**To pick up again.** Keep the results of both searches and your hypotheses. When you come back, write down what you expect from the receiver before looking at its sheet.

## 4. Cross-check with the endpoints (30 min)

Predict which word and mode each port should return, marking any doubts. Only now open `trabajo/extremos.txt`. If you are working on paper, look at the **Reception sheet (printed round only)** at the end of the practice and come back to this step.

Join the two sheets by source port, not by order. Check that each port appears once per sheet. For each row, write down whether the **received** word appears literally in the observed bytes. Keep one discrepancy or the attempt that is hardest to refute. Choose two rows of equal length with different words, and two that deliver the same thing in different ways. Write down what each contrast lets you rule out and what remains open.

**To pick up again.** Keep the cross-check by port and the two contrasts. Pick up with the first row of the matrix to prepare the check.

## 5. Check the reconstruction (21 min)

Put together six lines in row order, with no headings: `fila puerto_origen bytes_carga literal modo recibido` (row, source port, payload bytes, literal, mode, received). Use `si` or `no` without an accent, copy mode and mark exactly as they appear in the reception sheet and separate them with spaces. The check ignores blank lines. Before checking, write down the expected result and the first field you would review if it fails.

In the local round, write those lines into `trabajo/respuestas.txt` and run `sh check.sh`. If it fails, keep the first attempt and fix one discrepancy at a time. On paper, hide the answers, redo the cross-check from the reception sheet to the payloads in reverse order and compare the six fields of each line. In both cases keep a log of differences, even if there were none. The field check does not assess your explanation.

**To pick up again.** Keep the first attempt and the log of differences. When you come back, choose the rows you will use to test the three proposals.

## 6. Issue a ruling (30 min)

Design a minimal test for each proposal: identifying the mode by the destination port, identifying the word by size, and proving reception with the intermediate view alone. For each one, write down prediction, rows used, evidence that contradicts it or is missing, and limit. Draft a recommendation for the desk and another for whoever has to protect the stored copies. Change one condition: now the reception sheet is lost. Rewrite the conclusions you could no longer defend.

Save in the step your six-row matrix, two contrasts, the prediction and result of the check, and both rulings. Before looking at the reference, anticipate what objection someone else could raise. Do not upload files, keys or personal information.

**To pick up again.** Keep your objection with the ruling. When you pick up again, compare your submission with the reference and write down what you would review before moving on to the report.

## Reception sheet (printed round only)

```text
origen modo recibido
52817 TLSv1.3 LUNA
51882 directo LUNA
53777 directo RAMA
52684 inverso LUNA
51346 TLSv1.3 RAMA
53300 inverso RAMA
```
