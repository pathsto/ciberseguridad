---
original: 1d1c5e86e514
---
# One route at a time, reading the code

To compare with your sheet: “…and it shows because the log has their name, the score and the time”. Another result works too, if it shows who it was.

## What a route is

A web application receives **requests**. Each one carries a **method** and an address: `GET` asks to see something and `POST` sends data, almost always to change something. The application answers with a number:

| Answer | What it means |
| --- | --- |
| 200 | Here it is |
| 302 | Go to this other address |
| 403 | I understood the request and I won’t let you |
| 404 | That isn’t here, or I’m not telling you whether it is |

A **route** joins an address to the function that handles it. Each route is a door: what someone else wrote comes in through it. The choir’s page is one way to get there; a program can send the same request without opening it. That’s why a button not appearing doesn’t close the route.

## A solved route

**Fictional case.** The choir’s site again. It is built with **Flask**, a Python library for web applications:

```python
@app.post("/partituras/<int:numero>/borrar")
def borrar(numero):
    exigir_rol("archivo")
    conectar().execute("DELETE FROM partituras WHERE numero = ?", (numero,))
    conectar().commit()
    return redirect("/partituras")
```

The names in the code are in Spanish: `partituras` are scores, `borrar` is delete and `exigir_rol` is “require role”. The line with `@` registers the route. `<int:numero>` is the part that changes: a whole number, which the function receives under that name. `exigir_rol` and `conectar` are the site’s own functions.

For each route you answer four questions:

| Question | In this route |
| --- | --- |
| **Who uses it?** | The archivist |
| **What data does it touch?** | It deletes one score, the one whose number arrives in the address |
| **Which boundaries does it cross?** | Two: from a person to the choir’s program, and from anyone signed in to the archivist |
| **What does the code check, and where?** | The role, in the first line of the function |

The request comes from outside the boundary even when the archivist sends it: the program can’t see who is sitting on the other side, only what arrives.

## Three kinds of rule

- **By function:** who can use the route. “Only the archivist deletes”.
- **By data:** on which items. “Each person sees their own absences, not someone else’s”.
- **By field:** which part. “A singer changes their phone number, but not their role”.

One route may need all three. ASVS, an OWASP list of requirements for checking applications, asks for them to be **written down** before looking at whether the code meets them: the first two at its level 1 and the third at level 2.

## The program has the list

The README tells you the routes someone remembered to note. Routes can be registered in more than one file and added on a Friday afternoon. The list that counts is the one the application uses to decide who answers. In Flask it is called `url_map`, and a script can read it.

A route missing from the README doesn’t prove bad intent. It says something simpler: probably nobody asked what can go wrong there.

## To complete

```python
@app.get("/ausencias/<int:numero>")
def ausencia(numero):
    return render_template("ausencia.html", ausencia=buscar(numero))
```

`ausencias` are absences, `buscar` is “find” and `render_template` builds the page. Answer the four questions on your sheet. For the last one there is something this fragment doesn’t show: note what you still have to read.

> **Source:** the rules by function, by data and by field, and their levels, from V8.1 of [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. How a route is registered and a variable part is received, from “Routing”, in the [Flask Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#routing), which is only linked. The four questions and the case are our own.
