---
original: 0b3ec1682220
---
# Rules on the server, and what they do not fix

## Read, check and only then use

A validation function always follows the same order:

1. **Read** each piece of data, knowing it may be missing.
2. **Convert it**, if it is not a text. The conversion can fail, and that failure has to be handled.
3. **Check** that it is allowed.
4. If something does not comply, **reject the whole submission** and say what to correct.
5. Save **the value that was checked**, not the text that arrived.

This example is from another form: someone asks for a turn at the workshop’s counter, and says which branch (`local`) and how many people (`personas`) are coming. One part is missing:

```python
LOCALES = {"centro", "puerto"}

def revisar_turno(datos):
    errores = []
    local = datos.get("local", "")
    if local not in LOCALES:
        errores.append("Elegí un local de la lista.")
    try:
        personas = int(datos.get("personas", ""))
    except ValueError:
        errores.append("Escribí cuántas personas van.")
    else:
        if ____:
            errores.append("Pueden ir entre 1 y 4 personas.")
    if errores:
        return None, errores
    return {"local": local, "personas": personas}, []
```

`int` converts the text into a number. If it cannot, it raises `ValueError`, and `except` handles it. `else` runs only if the conversion went well: only then is there a number to compare. The function returns two things, the checked values and the list of errors, and one of the two comes back empty.

Look at the last step. `int(" 3 ")` gives `3`. If you saved `datos["personas"]`, you would save `" 3 "`: a text nobody checked in the form it ended up in. The same happens with dates. `date.fromisoformat("2027-03-15")` returns a date, and since Python 3.11 it also accepts `20270315`. To always save the same form, it is written again from the date: `fecha.isoformat()`.

## Reject, do not repair

If the title has 300 characters, is it a good idea to cut it to 80? The person would believe that what they wrote was saved. It is better to reject it, show the reason and give them the text back so that they can shorten it. Removing the spaces at both ends is different: it does not change what they meant.

## What has to get in must still get in

An application that rejects everything passes any rejection test. That is why you need tests of the opposite: uncommon and legitimate data.

- `D'Ávila` has an apostrophe and an accent. It is a surname.
- `No carga 🔋` (does not charge) has an emoji. It is a title.
- `Li` has two letters. It is a surname too.

“Only letters from A to Z” leaves out the first two, and “at least three letters”, the last one. Neither of those rules fixes the cause of a flaw: if a query pastes the data into its text, the query is what has to change. For free text it is enough that it is not missing and has a maximum length. If some field needs a stricter rule, it has to come from that field, not from fear of a character.

## What validating does not fix

`D'Ávila` complies with every rule. If someone later builds a query by pasting that surname into the middle, the apostrophe cuts the text and the query breaks. Another allowed text could change it. That is **injection**: data that is read as part of a command.

Something similar happens with the page. `Cambiar <b>vidrio</b>` (change glass) is a valid title. Pasted into the HTML, the browser reads `<b>` as a tag.

Forbidding the apostrophe and the `<` sign would leave good data out and would not cover the rest. The two defences answer different questions:

| Question | Where it is answered | With what |
| --- | --- | --- |
| Is this data any use for what we do? | On receiving it | List, range, length, required |
| Can it be read as a command? | In each place where it is used | Parameters in the query, escaping on the page |

The second row depends on where the data lands, and on receiving it that is not known: the same surname can end up in a query, on a page and in a file.

Validating does not decide **who** can do something either. That `7` is a correct repair number does not say that the repair is yours.

## You decide

The workshop wants each client to be able to leave a phone number to be notified. Before the check, think about which rule you would give it, which legitimate data it could leave out and which test would show it.

## Takeaways

- The page’s limits are applied by the other person’s browser. Each one is repeated on the server.
- What the server already knows, such as a cost, is not taken from the submission.
- The test comes before the fix: it has to fail for the reason you expected. A control shows that the requests arrive.
- Validating does not replace parameters or escaping. Correct data can also break a badly made query.

> **Source:** converting before checking, using the checked value, rejecting with a clear error, not blocking apostrophes, and that validation does not replace parameters, escaping or permissions, adapted from [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, translation and our own examples. Which texts `date.fromisoformat` accepts in each version, from the [datetime](https://docs.python.org/3/library/datetime.html) documentation, by the Python Software Foundation; link only. The case and the programs are our own.
