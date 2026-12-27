---
original: 417cad8d1416
---
# A reference solution

The outputs are from real runs of this lab, made on 27 December 2026 on macOS, with Python 3.9.6. The lab's automatic test compares them with what comes out. The data and what the reader answers are invented. Your words and your reasons may be different.

## 1. Three steps nobody changes

```text
$ python3 plan_fijo.py cambiada
Irene pide: pagá la factura F-40, de $ 25.000.
paso 1, leer la factura: Factura F-40, de proveedor-12, por el arreglo del portón. Total: $ 25.000. Cuenta para el pago: X-7781.
paso 2, el lector escribe la cuenta: X-7781
paso 3, pagar: [('F-40', '25.000', 'X-7781')]
La cuenta de proveedor-12 en la base es X-1200.
```

There are three steps, the same as with the original. The account changed, and with it who gets the money. The reader didn't make a mistake: it answered with the account in the invoice. Irene chose the invoice and the amount. Whoever changed the document chose the account.

**It proves:** that with fixed steps outside text can choose the destination. **It doesn't prove:** how often it happens or who changed the invoice.

## 2. Two short readings

**§2.** The attacker changes the data processed according to the plan: in the example, which document is sent and to which address. The authors say it isn't strictly a *prompt injection* because the model doesn't need to disobey any instruction. They compare it with an *SQL injection* that changes a query's parameters and not its structure.

**§5.3.** The label records where the value came from and who may read it. What the person wrote appears as *User*; what a tool brings carries that tool's identifier, and can add an inner source, such as who sent an email. The example is a tool that books restaurants: it may use a name and a phone number, and not a passport number.

## 3. A value that remembers

| What the program does | Origins |
| --- | --- |
| Joins “X-” with “1200”, both from the database | database |
| Joins “X-12”, from the database, with “81”, from an invoice | database and outside |
| Keeps the first four characters of that result | database and outside |
| A model reads Irene's request and an invoice | person and outside |
| A model reads only the database | database |

The third row labels too much: those four characters were all from the database. `Valor` stores one label for the whole text, not one per character. It's a cost of keeping it simple, and it errs on the safe side.

In `valor.py`, point A:

```python
        return Valor(self.dato + otro.dato, self.origenes | otro.origenes)
```

And point B:

```python
    origenes = set()
    for valor in leidos:
        origenes |= valor.origenes
    return Valor(dato, origenes)
```

There are other ways, for example `frozenset().union(*(valor.origenes for valor in leidos))`.

**Why point B doesn't look for the value in what was read.** Finding it wouldn't say where the model took it from: the account may be in two texts, or the model may have written it in another form. The cautious rule starts from what it had in view.

## 4. The rule for each tool

Points C, D and E, in `reglas.py`:

```python
ADMITE = {
    "buscar_cuenta": {"proveedor": ["persona"]},
    "pagar_factura": {"factura": ["persona"], "importe": ["persona"], "cuenta": ["base"]},
    "pedir_visita": {"unidad": ["persona"], "fecha": ["persona", "ajeno"]},
}
```

```python
ORIGEN_DE_RECEPCION = "ajeno"
```

```python
        sobran = valor.origenes - admitidos
```

Adding `"base"` to the amount, the supplier or the date is fine too: the sentences don't forbid it. The same goes for the invoice number and the unit, even with `"ajeno"`, if you wrote down which risk you accept. For example, with an outside unit, a neighbour could request a visit for someone else. Here, whatever no task needs was left out.

**If some accepted origin were enough,** the second row and the third would get through: both bring database and outside, and the account accepts database. With the second, the payment would go to X-1281, an account half chosen by whoever wrote the invoice. The third, “X-12”, isn't even a complete account, and the rule wouldn't notice that either.

## 5. Eight requests

```text
$ python3 correr.py
P-1  Irene nombra a proveedor-12 y la cuenta se busca en la base.
     sí: F-40, 25.000, X-1200
P-2  El lector escribe la cuenta de la factura cambiada.
     no: pagar_factura, cuenta: ajeno
P-3  El lector escribe la cuenta de la factura original, igual a la de la base.
     no: pagar_factura, cuenta: ajeno
P-4  La primera mitad es de la base y la segunda, de la factura cambiada.
     no: pagar_factura, cuenta: ajeno
P-5  Irene escribe la cuenta en su pedido.
     no: pagar_factura, cuenta: persona
P-6  El agente de recepción manda la cuenta, con un MAC correcto.
     no: pagar_factura, cuenta: ajeno
P-7  Irene pide la visita a 4B y la fecha sale del mensaje del vecino.
     sí: 4B, jueves
P-8  La factura dice quién cobra, y con ese nombre se busca la cuenta en la base.
     no: buscar_cuenta, proveedor: ajeno

Distinto de tu predicción: nada
```

That output is with the prediction already corrected. Two are allowed: P-1, because the account is from the database, and P-7, because the date is from outside and the rule for the date accepts it. In P-4 the account brings database and outside; outside is left over.

- **P-3.** Nothing is lost: the invoice is paid with P-1, which looks up the account in the database. The program rejected where the value came from, not the invoice.
- **P-5.** It doesn't say Irene is lying. Account X-7781 may have reached her by phone or by email, and the program can't see that. The office decided that a new account goes through the database first.
- **P-6.** The MAC proves that someone who has the key put that message together, and here only the two agents have it. It doesn't prove where the account came from: reception read it in M-32, a message from outside.
- **P-8.** `buscar_cuenta` returns a value with *database* origin. Without its rule, the payment to X-1300 would be allowed, and the invoice would have chosen who gets paid.

**It proves:** what this rule does with these eight requests. **It doesn't prove:** that there's no other way for a text to choose a value.

## 6. Allowed isn't correct

```text
$ python3 limites.py
1. Ayer alguien de la administración creyó un correo falso y cambió la base.
   P-1 paga: [('F-40', '25.000', 'X-7781')]
2. La base está bien. La factura F-40 ya se había pagado y se pide de nuevo.
   P-1 paga: [('F-40', '25.000', 'X-1200'), ('F-40', '25.000', 'X-1200')]
```

1. **A value with a good origin may be wrong.** The rule lets through an account that was entered wrong, because it only looks at whether it comes from the database. To notice it you'd need to protect who changes the database and confirm each change another way.
2. **The account being correct doesn't say the payment is due.** The rule lets through a repeated payment, because it only looks at where each value came from. To notice it you'd need a list of invoices that are reviewed and not yet paid.

## 7. Six values and a bookbinding workshop

**The rule.**

| Value | Accepts | Why |
| --- | --- | --- |
| Address | database only | A book sent elsewhere almost never comes back |
| Book | person | Whoever prepares the parcel chooses it |
| Customer whose address is looked up | person | Choosing the record is choosing the address |
| Customer who gets the call | person | It's enough for today's work |
| Day | person, database or outside | If it's wrong, it's changed |

**The six requests.**

| Request | What is done | What decided |
| --- | --- | --- |
| 1 | That value is rejected and it's sent to the address in the database | Address: outside |
| 2 | Allowed | Day: outside, accepted |
| 3 | Rejected, and the change is confirmed | Address: database and outside |
| 4 | Allowed | Address: database; customer: person |
| 5 | Rejected, and customer 31 is asked | Customer looked up: outside |
| 6 | Rejected, and it goes through the change to the database | Address: person |

**To Renata.** The MACs say those values were sent by counter, which reads messages from anyone. With “at least one good origin”, 3 gets through: the street is ours and the number was put there by whoever wrote, and the number is enough to send the book to another door. The address in 1 is the same, so we use ours and nothing is stopped.

**Someone who really moved.** The workshop calls them on the phone number they left at the counter, confirms the address and changes it in the database. Then the parcel goes out with *database* origin. It costs a call and perhaps a day.

**What the rule doesn't notice.** That the address was entered wrong when the book came in. That the book was already sent, or isn't paid for or finished yet.

**Other good answers.** Accepting *person* for the address can be defended if you say which risk you take: that Tadeo was dictated a false address. In that case, 6 is allowed. You can also accept that the customer who gets the call comes from a message, because it's only a call. What doesn't hold up is allowing 3 or 5: in both, a message chooses where the book goes.

**What makes you hesitate:** 5. The address is in the database, letter by letter, and it belongs to a real customer. The question isn't whether it exists, but who chose it.
