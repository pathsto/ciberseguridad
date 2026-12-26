---
original: 5acee68648b2
---
# A report points to one place

## What arrives and what is missing

A fictional case. A plant nursery has an application with its orders. One Monday this report arrives:

> I searched for D'Ávila’s orders and the page answered “Algo falló” (something failed).

The report describes a **symptom**: what one person saw, in one place. It does not say why it happens or where else it happens. To keep it from coming back you need four things, in this order:

1. **Reproduce it with a test** that fails today.
2. **Find the cause** and fix it.
3. **Look for the same cause** in the rest of the program.
4. **Leave a test** that warns you if it returns, there or in a new place.

It is easy to stop at the second step. The report is closed and everything seems in order.

## The test that fails for the right reason

```python
def test_un_apellido_con_apostrofo(self):
    respuesta = self.cliente.get("/buscar", query_string={"apellido": "D'Ávila"})
    self.assertEqual(respuesta.status_code, 200)
```

The name means “a surname with an apostrophe”; `/buscar` is the search page. Run before the fix, it says `AssertionError: 500 != 200`. That is what the report described. Now there is a way to know when it is fixed that does not depend on anyone’s memory.

Always look at **why** it fails. `FAIL` means that it compared and got something different. `ERROR` means that the test broke off before comparing: for example, because of a misspelt name. A test that broke off also shows up in red, and it shows nothing about the report.

## The same origin, another symptom

The function pasted the surname into the text of the query. The apostrophe in D'Ávila closed the text too early and the query ended up badly written. The fix is to pass the surname as a **parameter**: the query goes on one side, with a `?`, and the data on the other.

That is the **cause**: someone else’s data becomes part of the command. A **variant** is another place with the same cause.

| | At the nursery |
| --- | --- |
| Symptom | The search fails with an apostrophe |
| Cause | The data is pasted into the query |
| Variant | The filter by neighbourhood pastes its data too. Nobody reported it, because no neighbourhood has an apostrophe |
| Lookalike that is not a variant | The shipping page fails because the disk ran out of space |

Searching by the symptom, “pages that answer 500”, brings in shipping and leaves out the filter. Searching by the cause, “queries with data pasted in”, does the opposite. That is why it helps to write the cause in one sentence, without the name of the page in the report. If the sentence says “the search is broken”, it is still the symptom.

## What NIST recommends

NIST, the technical standards institute of the United States, published a list of practices for developing secure software, the SSDF. Two of them are this class:

- **RV.3.3**: review the software for similar flaws, to remove the whole class, and fix them without waiting for someone outside to report them.
- **PW.8.2**, in its third example: add to the project’s tests the ones for flaws already reported, so that they are not introduced again.

The practices say what to achieve, not with which tool. In the next two readings you will see a small way to do it.

> **Source:** practices RV.3.3 and PW.8.2, from table 1 of [NIST SP 800-218, Secure Software Development Framework (SSDF) 1.1](https://csrc.nist.gov/pubs/sp/800/218/final), by Souppaya, Scarfone and Dodson, 2022; our own paraphrase, link only. The nursery case, the test and the table are our own.
