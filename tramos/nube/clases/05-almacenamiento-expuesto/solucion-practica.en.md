---
original: 4f711d91115c
---
# Solution: eight buckets and a link

Your words and your programs may be different. What you compare is who it reaches, the rule and the reason. The output is from this lab, with the programs below.

## 1. The three pages

1. `AllUsers` and `AuthenticatedUsers`. The organization of whoever is asking is in the list of fixed values; the file's tag isn't. So, for AWS, the policy of the catalogue page **is public** even though it asks for a tag, and that is fine: it is what the Red wants. The newsletter's isn't.
2. When the block is turned on, the open permissions stay written and have no effect. When it is turned off, they apply again. The AWS page says the same about its own. It doesn't stop signed URLs: they “are not affected by public access prevention”.
3. Anyone who has the link, with or without an account, until it expires or the key it was signed with is changed.

## 2 and 4. The eight buckets

```text
bucket                  today                  rule             without block          differs
red-calafate-pagina     anyone                 LaPagina         anyone
red-calafate-fotos      anyone                 SalvoBorradores  anyone
red-calafate-actas      anyone with an account list             anyone with an account
red-calafate-talleres   anyone                 list             anyone
red-calafate-socios     nobody outside         AfueraNo         nobody outside
red-calafate-boletin    nobody outside         none             nobody outside
red-calafate-planillas  nobody outside         block            anyone
red-calafate-copias     nobody outside         none             nobody outside
8 of 8 match.
```

- **pagina:** open on purpose. The file has the tag the line asks for.
- **fotos:** the line lets out everything that is **not** a draft. The photo has no tag, so it goes out, even if nobody has reviewed it.
- **actas:** the policy names only the coordination. The list gives `READ` to `AuthenticatedUsers`, which is anyone with an AWS account. If you have no account, it doesn't reach you; whether you open one isn't up to the Red.
- **talleres:** the same as the previous one, and worse: `AllUsers` is anyone.
- **socios:** the list opens it and `AfueraNo` forbids it to whoever isn't in the organization. Someone with no account doesn't carry that value, so “different from `o-ejemplo2027`” is met.
- **boletin:** it says `"*"` and it isn't open. It asks for the organization to be **equal**, and whoever is outside doesn't meet it.
- **planillas:** `PruebaDeLectura` opens it and the block covers it. `NadieBorra` names anyone, but it is about deleting.
- **copias:** the only line names the program. The block is on and covers nothing.

The last two give the same result today and they aren't the same. That is what the “without block” column shows.

## 3. The function

Gap 1:

```python
    principal = sentencia["Principal"]
    if isinstance(principal, dict):
        principal = principal["AWS"]
    return "*" in como_lista(principal)
```

Gap 2:

```python
    grupo = None
    for quien, permiso in permisos_de_lista(deposito):
        if permiso in ("READ", "FULL_CONTROL"):
            if quien == GRUPO_TODOS:
                return CUALQUIERA
            if quien == GRUPO_CON_CUENTA:
                grupo = CON_CUENTA
    return grupo
```

Gap 3:

```python
    if prohibe:
        return NADIE, prohibe
    if not abre and not grupo:
        return NADIE, None
    if bloqueo:
        return NADIE, BLOQUEO
    if abre:
        return CUALQUIERA, abre
    return grupo, LISTA
```

The most common mistake is asking about the block first. Who it reaches comes out right, but it says “block” where nothing opened it, and the difference between `planillas` and `copias` is lost.

```text
Who it reaches (gaps 1 to 3)
fine   the 21 cases give what they have to give
```

That shows it gets those cases right. It does **not** show that it decides like AWS: it doesn't read other conditions, or permissions given to one other account in particular, or the service's other doors. And someone outside isn't the only risk: it doesn't look either at what each person in the Red can do.

## 4. The fix

There are **five** with a rule too many. Four open the file to someone outside, today or without the block. The fifth, `socios`, opens it to the whole Red:

| Bucket | What to change |
| --- | --- |
| `red-calafate-fotos` | In `SalvoBorradores`, ask for `StringEquals` with `publicado`. It is worth changing its name too |
| `red-calafate-actas` | Remove the permission for `AuthenticatedUsers` from `lista` |
| `red-calafate-talleres` | Remove the permission for `AllUsers` from `lista` |
| `red-calafate-planillas` | Delete the line `PruebaDeLectura` |
| `red-calafate-socios` | Remove the permission for `AllUsers` from `lista`. `AfueraNo` can stay |

The condition for the photos ends up like this:

```json
"Condition": {
  "StringEquals": {
    "s3:ExistingObjectTag/estado": "publicado"
  }
}
```

In `red-calafate-socios`, `AfueraNo` stops whoever isn't in the organization. It doesn't reach someone in the Red, and the list gives `READ` to everyone: another person or program can read it, and it had to be only `role/coordinacion`. The function doesn't show it, because it answers for someone outside.

```text
Fix (trabajo/depositos/)
fine   the 23 requests give what the Red wants, also without the general block
```

**Other ways that are valid.** In `fotos`, adding a `Deny` for what isn't published. In `planillas`, leaving `PruebaDeLectura` only for Celia. **What isn't enough:** in `actas` or `talleres`, adding a `Deny` like `AfueraNo` and leaving the list: it closes to the outside, and stays open to the whole Red. Nor is giving the photo the tag `borrador`: it fixes that one, and the next one with no tag goes out all the same.

**Turning on the block of the `pagina` account** closes the minutes, the workshops and the photos in one go, and the catalogue page as well. As a measure for the next hour it may do. To make it last, it is better to move everything that isn't published to the internal account: that way, whatever is kept there tomorrow has the block.

That they are open today doesn't say whether someone read them. You look for that in the logs, if they were turned on.

## 5. The link

```text
case  obtained                differs
1     gets in
2     gets in
3     rejected: signature
4     rejected: signature
5     rejected: expired
6     rejected: key
7     gets in
7 of 7 match.
```

- **2:** nothing in the link says who it was for.
- **4:** it isn't rejected for being expired. The new date hasn't come yet; what fails is the signature, because the date is inside the signed text.
- **6 and 7:** retiring a key cuts what that key signed, and nothing else.

Gap 4:

```python
    return hmac.new(secreto.encode(), texto_a_firmar(pedido).encode(), "sha256").hexdigest()
```

Gap 5:

```python
    if pedido["clave"] not in claves:
        return CLAVE
    esperada = firmar(claves[pedido["clave"]], pedido)
    if not hmac.compare_digest(esperada, pedido["firma"]):
        return FIRMA
    if ahora >= pedido["vence"]:
        return VENCIDO
    return ENTRA
```

The expiry goes after the signature: before checking it, anyone could have written that date.

The link that is made is this one, on a single line:

```text
https://almacen.example/red-calafate-planillas/turnos/2027-03.csv?clave=enlaces-marzo&vence=2027-03-15T10:15:00Z&firma=4383caabfdd43de6fc212a7ac4c65d669cb1fcf08ec62d896e95c3c88d9a4b96
```

It has the path, the name of the key, the expiry and the signature. It doesn't say who it is for. When it is opened at 10:05:

```text
account interna, general block: on
gets in
```

With the altered copy, whatever the value you changed, it gives `rejected: signature`. If you changed the name of the key to one that doesn't exist, it gives `rejected: key`: that is valid too. After retiring the key:

```text
account interna, general block: on
rejected: key
```

**The other twenty links** were cut too, whether or not they had reached the right person. That is why it helps to use a different key for each use.

**The block.** The sentence is the one in “Considerations”, on Google's page: signed URLs “are not affected by public access prevention”. It fits with the rest: the block reaches the permissions given to everyone, and a link uses the permission of whoever signed it.

## 6. The theatre and the two proposals

```text
bucket                  today                  rule             without block          differs
teatro-ejemplo-afiches  nobody outside         none             nobody outside
teatro-ejemplo-elenco   nobody outside         block            anyone with an account
teatro-ejemplo-entradas nobody outside         block            anyone
teatro-ejemplo-prensa   I can't evaluate this  IpAddress        I can't evaluate this
4 of 4 match.
```

**Before turning the block off:**

- **entradas:** it is the most urgent. `VerEntradas` opens it to anyone, and `ReservadoNo` stops only what has the tag `reservado`. Nobody put it on the list of buyers. `VerEntradas` has to be deleted, or that permission given only to whoever works there.
- **elenco:** remove the permission for `AuthenticatedUsers` from the list. In `mirar` it looks closed, and it is only because of the block.
- **prensa:** `DesdeElDiario` uses a condition on the address the request comes from, and the class doesn't read it. It isn't “closed” or “open”: you still have to find out what it does and whether that line is still used. Saying that the block covers it today isn't enough either: for AWS, a policy limited to a few fixed addresses isn't public, and the block doesn't touch it. If you already knew how to read it and wrote that it reaches only those addresses, your reading of AWS is right; with the class's subset, the answer is that it can't be evaluated.
- **afiches:** the name of the bucket is misleading. The file is a contract, it has another tag and it doesn't go out. A poster goes out only if it has `tipo` set to `afiche`: you have to check that the posters have it, and that nothing else does.

Not turning it off is valid too: putting the posters in a separate account.

**Encrypting the disk** protects you if someone takes the disk or reads the data without going through the service. Here the service hands over the file: it has the key and decrypts it for whoever the list lets through, which is anyone.

**Closing the router's ports** protects the library's machines from what comes from outside. Here the request goes from whoever makes it to the provider, and doesn't go through that router.

The fix is the one from part 4: removing the permission for `AllUsers` from the list.
