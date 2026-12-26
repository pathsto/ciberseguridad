---
original: cd9ce84186f7
---
# Permission goes down to the field

## Saving everything that arrives

All three roles can edit a repair, each for a different reason. Alma corrects the title, Tere notes that it is finished and Cora sets the cost. It is the same route, and the matrix of routes has “yes” in all three columns. That is right, and it is not enough.

This is how the workshop’s copy saves:

```python
def editar(numero):
    la_reparacion(numero)
    guardar("reparaciones", numero, request.form.to_dict())
```

`request.form.to_dict()` is a dictionary with **all** the fields that arrived. `guardar` (save) goes through that dictionary and changes one column for each. It is convenient: if the form gains a field tomorrow, nothing has to be touched.

Alma’s form shows two fields, title and detail. The request can bring others. If it brings `costo=1`, the cost is saved. The same happens in her profile: `rol=coordinacion` can come along with the phone number.

This is called **mass assignment**: the program takes field names from the request and uses them as column names, without a list of which ones to accept.

## A correct value is not a permission

`guardar` checks the values: the cost is a whole number, the role is one of the three that exist. `coordinacion` is a role that exists, so it accepts it.

Validation answers whether the **value** is fit for use. Another question is missing: whether **this person** can put a value in that field.

## A list of what is allowed

The decision is written as data once more, by table and by role. This example is from another part of the workshop, ordering spare parts:

```python
EDITABLES = {
    "repuestos": {
        "tecnico": {"pieza", "cantidad"},
        "coordinacion": {"pieza", "cantidad", "proveedor", "aprobado"},
    },
}

permitidos = EDITABLES["repuestos"].get(rol, set())
```

Technicians can edit the part and the quantity; coordination, also the supplier and whether it is approved. A list of what is allowed is called an **allowlist**. `.get(rol, set())` returns an empty set if that role is not listed: here too, forgetting lets nobody through.

The alternative is to write down what is forbidden: “everything except `aprobado`”. It works until someone adds the column `pagado` (paid). Nobody touches the list of forbidden fields, and the new column is born open. With the list of allowed fields it is born closed.

## Reject or ignore

If a field arrives that is not allowed, there are two safe ways out:

- **Reject the whole request** with a 400 or 403 code. It is noticed right away, also when the one who got it wrong is a program of your own.
- **Ignore that field** and save the rest. It does not break anyone who sends extra fields without bad intent, but it answers that everything went well when one part was not saved.

Choose one and use it everywhere. With both, the test looks at **the database**: the forbidden field has to stay as it was.

## The same field through another door

The assigned technician is saved in the column `tecnico_id`. The route for assigning is `/reparaciones/1/asignar`, and with `REGLAS` it already belongs to coordination alone.

But `editar` also writes to that table. If it accepts `tecnico_id`, Alma assigns through there. The protected route is still protected, and the data changed all the same. When you close a function, look for which other route writes the same thing.

## You decide

The workshop wants to add `nota_interna` (internal note) to repairs. Technicians write it, coordination reads it and customers must not see it. Before the check, think about which lines you would change, what happens if someone adds the column and forgets to tell you, and which part of this request a list of editable fields does **not** solve.

## To take away

- The screen suggests; the route decides. Every request is checked on the server.
- The decision is written as data, in a single place, and what nobody wrote down is denied.
- Permission over the function, over the item and over the field are three questions. Answering one does not answer the others.
- The matrix for the tests comes from the workshop’s rules, not from the code. Both the yeses and the noes are tested.

> **Source:** what mass assignment is and why a list of allowed fields is better than one of forbidden fields, adapted from “Definition”, “Example” and “Solutions” in the [Mass Assignment Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html), by OWASP. That permission is also defined by field, from V8.1 and V8.2 in [ASVS 5.0](https://github.com/OWASP/ASVS/tree/master/5.0/en), by OWASP. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. The case and the programs are our own.
