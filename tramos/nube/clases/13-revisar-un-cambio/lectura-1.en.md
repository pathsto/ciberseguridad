---
original: c96599b728e6
---
# A plan says what is going to happen (9 min)

You can build a cloud from the console, by clicking. You can also write it in files: “I want a bucket, a database and this network rule”. That is **infrastructure as code**. The files are kept, compared and reviewed like any other text.

**OpenTofu** is an open program that reads those files and creates what they say. It handles three different things:

- **The files:** what is wanted.
- **The state:** its notebook. It records what it created and with which values.
- **What there is:** what really exists in the cloud.

Each thing it handles is a **resource**: a database, a bucket, a rule. Each resource has its address, such as `nube_base.pedidos`: the type, a dot and a name. In this class the names are in Spanish, because the files are: `nube_base` is a database, `nube_deposito` a bucket, `nube_regla_entrada` an inbound network rule and `nube_politica` an access policy.

## The plan

Before touching anything, OpenTofu can build a **plan**. It looks at what there is, compares it with the files and proposes what to do so that they match. **The plan changes nothing.** The changes are made later, when someone **applies** it. Between one thing and the other is your chance to read.

A plan can be saved as JSON. Each change carries a list, `actions`, with what is going to be done:

| `actions` | What happens |
| --- | --- |
| `["no-op"]` | Nothing. It is listed, and stays the same |
| `["create"]` | It is created |
| `["update"]` | It is changed in place |
| `["delete"]` | It is deleted |
| `["delete", "create"]` | **Replacement:** it is deleted and another is created |
| `["create", "delete"]` | **Replacement**, in the other order: the new one is created first |
| `["forget"]` | OpenTofu stops looking after it. The resource goes on existing |

The documentation names one more, `["read"]`, which only reads a piece of data. Other combinations can appear: `["forget", "create"]` leaves the old one where it is, with OpenTofu no longer looking after it, and creates another, empty one.

Next to it go `before`, the values from before, and `after`, the ones from after. In a deletion, `after` is left empty.

**A replacement deletes.** If it is a database, the new one starts empty, even if it has the same name. Creating the new one first doesn't save it either: for a while there are two, and nobody moved the data from one to the other. That is why it is best to look for `delete` inside the list, and not for a plan with “delete” in the title.

## A solved case

**Fictional case.** A hat shop keeps its orders in a database. Someone tidies up the files and sends a change. They sum it up like this: “I only gave it a clearer name”. The plan, trimmed, has three resources:

```json
[
  { "address": "nube_deposito.moldes",
    "change": { "actions": ["update"],
      "before": { "publico": false, "etiquetas": {} },
      "after":  { "publico": false, "etiquetas": { "area": "taller" } } } },
  { "address": "nube_base.pedidos",
    "change": { "actions": ["delete"],
      "before": { "nombre": "pedidos" }, "after": null } },
  { "address": "nube_base.encargos",
    "change": { "actions": ["create"],
      "before": null, "after": { "nombre": "pedidos" } } }
]
```

`publico` is public, `etiquetas` is labels and `nombre` is name.

1. **`actions` first, one by one.** `moldes` is changed, `pedidos` is deleted and `encargos` is created.
2. **`before` against `after`.** In `moldes` one label changes and nothing else. It is still private.
3. **Deletions, with more care.** A database is deleted. The one that is created has the same name inside, and it is another one: it starts empty.
4. **The summary, last.** “A clearer name” is what the person wanted. What they wrote is a deletion.

Why does it happen? OpenTofu recognizes each resource by its address. If in the files `nube_base.pedidos` becomes `nube_base.encargos`, it understands that one left and another arrived. It is fixed by telling it: a `moved` block records that it is the same resource with another address. With that, the next plan doesn't bring the deletion.

There is another way to get to the same place. Sometimes the resource keeps its address, and what changes is a value the provider doesn't let you modify. In that case **a single** resource appears with both actions, and `replace_paths` says which value forced it. A `moved` block doesn't fix that case: the way out is not to change that value, or to move the data on purpose, with a tested backup.

## A plan also gets old

The plan compares with what there was **when it was made**. If someone changed something else between the review and the apply, the result may be different. If the plan was saved and another person applied a change, OpenTofu rejects it, because the state is no longer the same. What is reviewed has to be what is applied. If something happened in between, you ask for another plan and read it again.

Before the check, cover the table and say from memory which three `actions` lists delete.

> **Sources:** what a plan does and why you look at the final one again, from [Command: plan](https://opentofu.org/docs/cli/commands/plan/); the actions, `before`, `after` and `replace_paths`, from [JSON Output Format](https://opentofu.org/docs/internals/json-format/); what happens when an address changes and what `moved` does, from [Refactoring](https://opentofu.org/docs/language/modules/develop/refactoring/); what the state is and what forgetting a resource means, from [State](https://opentofu.org/docs/language/state/). They are by The OpenTofu Authors, in English, and here they are linked and told in our own words. The `["forget", "create"]` combination and the rejection of the saved plan come from our own test with OpenTofu 1.13.2. The hat shop is invented, and so is the provider “nube”: its types and its fields exist only in this class.
