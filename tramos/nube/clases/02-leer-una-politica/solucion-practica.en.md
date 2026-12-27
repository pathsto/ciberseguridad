---
original: 4fcd0de3686c
---
# Solution: ten requests and an evaluator

Your words and your program can be different. What you compare is the result, the line and the reason. The outputs come from this lab, with the evaluator below.

## 1. The three pages

1. *Implicit deny*: the rejection every request starts with. *Explicit deny*: a `Deny` statement that applies. Finding a single one makes the final decision a rejection.
2. In the `-logs` bucket, `DenyS3Logs` decides. In the other one both policies allow it, and one was enough. And yes: `*log*` reaches `red-calafate-catalogo`, because cata**log**o has those three letters. The wildcard doesn't know that “log” meant a record of events.
3. The condition gives false. With a negated operator, it gives true.

The page says that the bucket's policy specifies that only Carlos can access it. Read that together with the “Important” box: if another person in the account had an `Allow` in their own policy, and no `Deny`, they would get in too. An `Allow` for one person is not a `Deny` for the rest.

## 2 and 4. The ten requests

```text
request predicted               obtained                what decided        differs
1       allowed                 allowed                 GuardarCopias
2       allowed                 allowed                 LeerPublicado
3       there is no permission  there is no permission  no line
4       allowed                 allowed                 GuardarCopias
5       it is forbidden         it is forbidden         NoVerPrestamos
6       it is forbidden         it is forbidden         SinRevisarNoSale
7       there is no permission  there is no permission  no line
8       it is forbidden         it is forbidden         NadieBorra
9       allowed                 allowed                 ListarFichas
10      allowed                 allowed                 LeeElCatalogoWeb
10 of 10 match.
```

- **1.** The action is in the list and the name matches `red-calafate-copias*`.
- **2.** The record is in the bucket and the tag is equal.
- **3.** Two policies touch it and no line matches: the agent's are about the catalogue, and `CeliaAdministra`, about Celia. `NadieBorra` names anyone, but only for deleting.
- **4.** The `*` is attached to `copias`, with no slash: `red-calafate-copias-viejas` starts the same.
- **5.** `TodoElAlmacenamiento` allows it, but `NoVerPrestamos` matches: the manual has `prestamos` in its name. They meant to cover the spreadsheets and covered something of Nahuel's.
- **6.** `LeeElCatalogoWeb` matches. So does `SinRevisarNoSale`: with no tag, `StringNotEquals` is met.
- **7.** The closest is `LeerPublicado`, and it is missing the condition: with no tag, `StringEquals` is not met. `SinRevisarNoSale` names only `role/catalogo-web`.
- **8.** `s3:*` includes deleting, so `CeliaAdministra` matches. `NadieBorra` names anyone, and it wins.
- **9.** `fichas/*` matches `fichas/`, because `*` can be nothing. The resource is the bucket, with no slash, as in the line.
- **10.** `role/catalogo-web` has no policy of its own. The bucket's `Allow` is enough. The tag is equal, so `SinRevisarNoSale` doesn't match.

**6 and 7, the same record:** in 6 there is a `Deny` that is met because the value is missing. In 7 there is an `Allow` that is not met because the value is missing. Both reject, and only the first holds if someone adds an `Allow`.

**The ones the Red wouldn't want:** the most serious is **4**. The program makes the nightly backup, and it can read an old database with members' data that this task doesn't mention. **5** is valid too: it hides a manual from Nahuel. If you wrote down another one, check that what the Red wants comes from the case and not from an assumption.

## 3. The evaluator

Gap 1:

```python
    for patron in como_lista(sentencia["Resource"]):
        if coincide(patron, pedido["recurso"]):
            return True
    return False
```

Gap 2:

```python
    for elemento in sentencia:
        if elemento not in ELEMENTOS:
            return elemento
    for operador in sentencia.get("Condition", {}):
        if operador not in OPERADORES:
            return operador
    return None
```

It asks about what it **knows**, not about what it doesn't. If it only looked for `NotAction`, it would miss `NotResource` and everything else.

Gap 3:

```python
    if operador == "StringNotEquals":
        return valor not in valores
    if valor is None:
        return False
    if operador == "StringEquals":
        return valor in valores
    return any(coincide(patron, valor) for patron in valores)
```

With `None`: `StringEquals` and `StringLike` give `False`; `StringNotEquals` gives `True`.

Gap 4:

```python
    permiso = None
    for sid, sentencia in sentencias(politicas):
        if sentencia_coincide(sentencia, pedido):
            if sentencia["Effect"] == "Deny":
                return PROHIBIDO, sid
            permiso = permiso or sid
    if permiso:
        return PERMITIDO, permiso
    return SIN_PERMISO, None
```

An `Allow` is noted and the reading goes on. The most common mistake is to answer “allowed” right there: it works until there is a `Deny` further down. Going through twice is valid too: first the `Deny` lines, then the `Allow` lines.

```text
Evaluator
fine   the 36 cases give what they have to give
```

Passing the 36 cases shows that it is right on those. It **doesn't show** that it decides as AWS does: the evaluator doesn't read other accounts, permissions boundaries or the other types of policy the page names.

## 5. The four traps

```text
request predicted               obtained                what decided        differs
1a      allowed                 allowed                 SusArchivos
1b      it is forbidden         it is forbidden         SinSocios
2a      there is no permission  there is no permission  no line
2b      allowed                 allowed                 ElCatalogo
3a      there is no permission  there is no permission  no line
3b      allowed                 allowed                 FotosSalvoBorrador
4a      there is no permission  there is no permission  no line
4b      it is forbidden         it is forbidden         AsistenteAfuera
4c      allowed                 allowed                 PermisoDeManana
4d      it is forbidden         it is forbidden         AsistenteAfuera
10 of 10 match.
```

1. **The `Deny` that reaches what is your own.** The bucket is Celia's and her `Allow` covers all of it, but the letter has `socios` in its name.
2. **The name that starts the same.** With `red-calafate-copias/*`, the slash stops at that bucket. With `red-calafate-catalogo*`, `red-calafate-catalogo-privado` gets in too.
3. **The value that doesn't come.** Both lines are `Allow` and both files have no tag. “Equal to `publicado`” is not met; “different from `borrador`” (draft) is, and the photo goes out even though nobody reviewed it.
4. **Both are rejected today, not tomorrow.** 4a had no permission: with a new `Allow`, it goes through. 4b is forbidden: the same `Allow` does nothing for it.

## 6. The print shop

```text
request predicted               obtained                what decided        differs
a       allowed                 allowed                 LeerPedidos
b       allowed                 allowed                 SalvoReservadas
c       it is forbidden         it is forbidden         CerradosNoCambian
d       I can't evaluate this   I can't evaluate this   NotAction
e       there is no permission  there is no permission  no line
f       there is no permission  there is no permission  no line
6 of 6 match.
```

1. - **a:** `202?` is `2026`, and then comes the slash.
   - **b:** the invoice has no tag, so “different from `reservada`” is met.
   - **c:** `OlgaTrabaja` allows it and `CerradosNoCambian` forbids it to anyone.
   - **d:** Ramiro's policy uses `NotAction`. If you put “allowed” because you looked up what it means, your reading of AWS is correct: it allows everything except deleting. With the subset of the class, the answer is that it can't be evaluated, and that is what a program that can't read it has to say.
   - **e:** the invoices bucket has no policy, and neither does Olga. The line that names her is about orders.
   - **f:** after `202` and one character, the pattern asks for a slash, and there is a hyphen.
2. **c** is still rejected, because a `Deny` decides it. **e** and **f** would go through: what rejects them is the lack of an `Allow`. To check it:

   ```sh
   python3 evaluar.py pedir caso user/olga s3:PutObject \
     imprenta-ejemplo-pedidos/2025/0912.json --con-permiso
   python3 evaluar.py pedir caso user/olga s3:GetObject \
     imprenta-ejemplo-facturas/0088.pdf --con-permiso
   python3 evaluar.py pedir caso role/presupuestos s3:GetObject \
     imprenta-ejemplo-pedidos/2026-anulados/0004.json --con-permiso
   ```

   ```text
   it is forbidden: CerradosNoCambian
   ```

   ```text
   allowed: PermisoDeManana
   ```

   The first output is the one for **c**; the second, the one for **e** and for **f**.
3. **b**, because of `SalvoReservadas`. The print shop wants only the ones marked as ordinary, and that line lets through everything that doesn't say `reservada`, including what nobody marked. One fix is to change the condition to `"StringEquals": {"s3:ExistingObjectTag/tipo": "comun"}`. Adding a `Deny` with `StringNotEquals` and `comun` is valid too. Tagging 0088 is not enough: the next one without a tag gets through again.

> **Sources:** [Deny evaluation](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html), [the Carlos example](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html) and [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html). What `NotAction` means, from [IAM JSON policy elements: NotAction](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html). They are by Amazon Web Services, only linked and in our own words.
