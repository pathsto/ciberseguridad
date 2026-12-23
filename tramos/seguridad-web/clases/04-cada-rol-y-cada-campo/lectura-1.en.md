---
original: 04463104eaca
---
# Hiding a button does not close a route

## Two different questions

Fictional case, the same one for the whole class. A repair workshop has an application with three **roles**. A role is a name for what someone does in the workshop, and permissions are given to the role:

- **cliente** (customer): brings things in to be repaired. Alma and Bruno are customers.
- **tecnico** (technician): does the repairs. It is Tere’s role.
- **coordinacion** (coordination): hands out the work and looks at the costs. It is Cora’s role.

When a request arrives, the server has to ask itself two questions:

1. **Can this role do this?** A customer does not assign repairs, not even their own. This is permission over a **function**.
2. **Can they do it with this item?** A customer can edit repairs, but not someone else’s. This is permission over an **item of data**.

One does not answer the other. Bruno has permission to edit repairs and does not have it to edit Alma’s. Alma owns hers and cannot assign it.

This class fixes the first question, and at the end adds a third one: in which fields. The second is already solved in the code, and it has to keep working when you finish.

## The button that is not there

The page of a repair shows the “Asignar” (assign) button only to coordination:

```html
{% if session.rol == "coordinacion" %}
<form method="post" action="/reparaciones/{{ r.numero }}/asignar">
  <input name="tecnico" required>
  <button>Asignar</button>
</form>
{% endif %}
```

Alma opens her repair and does not see the button. It looks as if she cannot assign.

The button builds a request: a `POST` to `/reparaciones/1/asignar` with a number in `tecnico`. Any program can send that request, including one that never opened the page. And the address is no secret: anyone who was ever in coordination knows it, and it is in the history and in the code.

**A button helps people avoid mistakes. The door is the route.** In Flask, the tool the application is written with, a route is an address with its method, joined to the function that answers. The question has to be asked there, on the server, every time a request arrives.

## Writing down who can do what, before looking at the code

To know whether a route is wrong, you first have to know what would be right. The code does not say that: the workshop does. It is written in a **permission matrix**, with one row per route and one column per kind of person. Someone who has not signed in is a column too.

Here is a worked case, with two sentences from the workshop:

> Only coordination looks at the costs. Anyone, even without signing in, can ask whether the application is running.

| Route | not signed in | customer | technician | coordination |
| --- | --- | --- | --- | --- |
| look at the costs | no | no | no | **yes** |
| ask whether it is running | **yes** | **yes** | **yes** | **yes** |

1. **“Only coordination”** gives one yes and three noes. The three noes are written down too: they are the ones nobody remembers to test.
2. **“Even without signing in”** gives four yeses. It is a **public** route, and that is stated on purpose.
3. **What no sentence mentions** gets “no” until someone at the workshop decides. That rule is called **deny by default**.

The “no” cells are the ones that show a flaw. The “yes” cells are tested too: an application that rejects everything would get every “no” right, and nobody could work.

## Reading a cell in the response

Each cell is checked with a request. The response carries a code:

| Code | What it says |
| --- | --- |
| Less than 400, such as `200` or `201` | It got through |
| `401` | It is not known who is asking: they need to sign in |
| `403` | It is known who is asking, and they have no permission |
| `404` | It does not exist, or the server prefers not to say that it does |

`404` calls for care. If Bruno requests Alma’s repair and gets `404`, that answers the question about the **item**. To test the function you have to use an item that person can use: Alma with her own. Otherwise, a rejection because of the item gets mixed up with a rejection because of the role, and the cell is left untested.

> **Source:** that every request is checked wherever it comes from, and that a permission is justified rather than assumed, adapted from “Validate the Permissions on Every Request” and “Deny by Default” in the [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). That a control that lives in the page can be bypassed, from [A01:2025 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.en). Changes: summary, translation and our own examples. The case and the code are our own.
