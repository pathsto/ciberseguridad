---
original: b2cf2472df0b
---
# A reference solution

The output is from the lab, run on macOS with Python 3.12.8 and cryptography 51.0.1. If yours says something else, yours counts: write it down and look for the cause.

## 1. Read the guides

1. All use to **protect** new information, such as encrypting or signing, stops, and the key is revoked. Use to remove or verify protections, such as decrypting, may continue under controlled circumstances, and only on what was already protected. Whoever uses that information has to know the risk.
2. They can encrypt information of their choosing and pass it off as good: *“thus providing false information”*. They can also decrypt past and future information that uses that key.
3. The one that nobody detects. It proposes designing the system so that a single key compromises as little data as possible.
4. Good ones are, for example, the inventory of keys, to know what the leaked one opens, and who to notify. Also the method for obtaining a new key, or checking that it was changed everywhere. Any pair counts if you said what the cooperative would use it for.
5. Wrap the stored DEKs again with the new KEK.
6. It leaves the DEKs unchanged, and doesn't reset their periods or their usage limits. To change the DEK of something already encrypted, it has to be encrypted again.

## 2. Build the store

`abrir` first opens what's wrapped, with the master key, and gets the data key. Then it opens the box, with the data key.

```python
caja = cifrar(clave_datos, texto.encode(), nombre)
envuelta = cifrar(maestra, clave_datos, nombre)
```

There are six files: three boxes and three cards. On the card you can read the identifier, `m1`, and what's wrapped in hexadecimal, which says nothing without the master key. The box isn't text: the editor may show odd symbols or refuse to open it.

**What this doesn't prove:** that the store is secure. The key ring is on the same computer, unencrypted.

## 3. Change the master key

It doesn't receive the box because it doesn't touch it: the box is encrypted with the data key, which doesn't change.

```python
clave_datos = descifrar(vieja, ficha["envuelta"], nombre)
return {"maestra": id_nueva, "envuelta": cifrar(nueva, clave_datos, nombre)}
```

Changing the two values of the card you received and returning it is fine too.

Each card's fingerprint and the master key column change. The boxes' fingerprints are the same. `retirar` reads the identifier on each card: that's what it's there for.

**Point 6.** Equal fingerprints show that the boxes didn't change, and nothing else. If `cambiar_maestra` had written garbage on the cards, the boxes' fingerprints would also be the same. That `abrir` works with `m2` shows that the new card is good. You need both.

**Point 7.** It can be restored; it can't be opened. Yesterday's cards say `m1`, and that master key was deleted. The backup's cards had to be redone too, or `m1` kept somewhere apart. In this case the boxes are the same and today's cards work for them too, but if today's folder were lost there'd be none left.

## 4. Three stolen copies

```python
texto = abrir(maestra, nombre, caja, ficha)
return guardar(maestra, id_maestra, nombre, texto)
```

Writing it out in full, without calling `guardar`, also counts, if the data key is new.

| They took… | After changing the master key | What else has to be changed |
| --- | --- | --- |
| The data key for `ladera`, and its box | They open `ladera`: the box they took and today's. Not the others | The data key for `ladera` |
| The master key, alone | Nothing: today's cards use another one | Nothing else, **if they never had the old cards** |
| The master key and the whole folder | Everything: the boxes they took and today's | The data keys of every file |

**Point 6, the path.** They took the old cards, which `m1` opens. The data keys came out of those. Today's boxes are still encrypted with those same keys. They didn't need `m2`, and `m1` no longer being in our key ring changes nothing for them: they have their copy.

**Point 8.** The difference is the cards. With the master key alone there's nothing to open with it, and by the time they look at the folder, the cards are different ones. If they had looked at the folder **before** the change and copied the cards, they'd be in the third row.

**Point 9.** The boxes they took always open. Encrypting again was useful so that:

- the copied key doesn't open today's box: it matters if they took the key and not the box, or if they pass it to someone else;
- they can't make a fake box. With the data key and permission to write to the folder, they encrypt any text with the name `ladera` and the store opens it as good. It's what NIST's §5.5.1 says.

**Point 10.** From the folder's access logs, if they exist and can be trusted. Logs that show nothing don't always mean that it didn't happen. If you don't know, use the third row: change the data keys of everything.

**What this doesn't prove:** what the person who copied really did. `probar-copia` shows what they could open.

## 5. Give an agent work

| | With the key | With the service window |
| --- | --- | --- |
| Result of the errand | 850 g | 850 g |
| What it read | All three files | `ladera` and `umbria` |
| What it opens afterwards | All three | None |
| What was written down | Nothing | The requests, including the rejected one |

Both give the same total. Looking only at the result shows no difference.

**Point 4.** The agent had the master key and could see the whole folder: it's the third row of part 4. The master key **and** the data keys of every file have to be changed. Asking it not to open anything else changes nothing.

**Point 5.** The locations came out, and they aren't needed to add up. The service window could offer “add up the harvests in these files” and return only 850. That way the agent doesn't read the texts either, and a text hidden in them doesn't reach it.

**Point 6.** The service window would have to be another program, with another user or on another machine, and the master key would have to be where the agent's user can't read it. Here, the agent's code could open `trabajo/llavero` directly.

**What this doesn't prove:** how a real agent behaves. The program always obeys; a model may obey or not.

## 6. The dubbing studio

**Verdict:**

1. **Wrong.** The laptop had the data key for script 17 (D). Redoing the card doesn't change it, and no script was encrypted again (E). That key opens the box on the laptop and today's.
2. **Correct.** Redoing the cards doesn't touch the boxes. Equal fingerprints don't say, on the other hand, that the 38 new cards open.
3. **Wrong.** The backup has all its cards with `m3` (C). If `m3` is destroyed and one day today's folder is lost, no script opens from that disk. Today's cards also open those boxes as long as their data key isn't changed: keeping a copy of them on the disk is a way out, and it has to be done before destroying `m3`. It's the most tempting one, because for today's folder it's true.
4. **Wrong.** The log shows that the service window opened 17 and 21 for it (G), and its errand was 5 and 6 (F). Not having the key isn't enough if everything it asks for gets opened.
5. **Correct.** Each script has its own data key and there was no master key on the laptop (D).

**Two changes to start with:**

| Change | Why first | Test that fails today |
| --- | --- | --- |
| Give script 17 another data key and encrypt it again | Its key is out there, and whoever has it also opens today's box | Open today's box for 17 with the key from the laptop: it has to be rejected |
| Have the service window open only the scripts in the errand | Two extra ones went out yesterday, and any of them can go out today | With an errand for 5 and 6, ask for 21: it has to be rejected and written down |

It's also defensible to start by finding out why the agent asked for 17 and 21, if it's stopped in the meantime. Finishing the two remaining cards can wait: there are no signs that `m3` was exposed (B). And `m3` isn't destroyed until the October backup is dealt with.

**What isn't fixed with keys:** whoever has the laptop can read script 17, and the agent has already read 17 and 21. You have to assume 17 has been read, tell whoever entrusted it to the studio and decide with that in mind. For 21, check what the agent did with the text and where it sent it.
