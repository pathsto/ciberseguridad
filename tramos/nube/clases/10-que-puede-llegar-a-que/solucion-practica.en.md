---
original: 61e39f51eaa3
---
# Solution: twelve connections and two rules

Your words and your program can be different. What is compared is what is missing, which rule decides and where it gets fixed. The output is from this lab, with the program below.

## 1. The two pages

1. **The rules.** Each one applies to in or to out, “not both”. The replies of an allowed connection go through, and you can't write a rule that rejects them. Between 900 and 1000, the 900 one applies. With the same priority, the one that rejects wins. It doesn't count that one is more specific: “Target specificity does not matter”. A rule that names a service account also applies to new machines that use it. Whoever can edit the machine can change a tag. To give a machine a service account you also need the *Service Account User* role on that account.
2. **The routes.** A destination, which is a range, and a next hop. There is no device: “There is no physical device that's assigned to the network”.

## 2. The twelve

```text
c-01  192.0.2.77 → base:5432          no public address         -
c-02  192.0.2.77 → sitio:443          gets there                r-1
c-03  sitio → base:5432               gets there                r-2
c-04  copias → 192.0.2.200:443        no public address         -
c-05  192.0.2.77 → sitio:22           gets there                r-4
c-06  192.0.2.77 → sitio-nuevo:443    no permission             none, by default
c-07  sitio-nuevo → base:5432         gets there                r-2
c-08  asistente → 192.0.2.200:443     no route                  -
c-09  203.0.113.24 → sitio-nuevo:22   no permission             r-5
c-10  base → sitio:443                no permission             r-8
c-11  asistente → sitio:8080          gets there                r-7
c-12  asistente → base:5432           no permission             r-9
```

The ones people get wrong most:

- **c-03.** r-8 doesn't let the database start connections, and here the site starts it. Replying isn't starting.
- **c-08.** The assistant has a public address and that isn't enough: its subnet has no route to the internet.
- **c-09.** r-6 names the library and doesn't decide: r-5 goes first.
- **c-10.** r-1 lets anyone into the site. The connection is cut before that, on the way out of the database.
- **c-12.** There are two reasons: r-9 on the way out and, on the way in, no rule that allows it. You write down the first.

## 3. The program

Gap 1:

```python
    return ip_address(direccion) in ip_network(rango)
```

Gap 2:

```python
    for ruta in red["rutas"]:
        if maquina["subred"] in ruta["subredes"] and contiene(ruta["destino"], direccion):
            return True
    return False
```

Gap 3:

```python
    elegida = None
    for regla in reglas:
        if elegida is None or regla["prioridad"] < elegida["prioridad"]:
            elegida = regla
        elif regla["prioridad"] == elegida["prioridad"] and regla["accion"] == "rechazar":
            elegida = regla
    return elegida
```

Gap 4:

```python
    for maquina, sentido, otra in partes:
        if not hay_ruta(red, maquina, otra["direccion"]):
            return SIN_RUTA, None
    for maquina, sentido, otra in partes:
        permitido, regla = permiso(red, maquina, sentido, otra, puerto)
        if not permitido:
            return SIN_PERMISO, regla
    return LLEGA, regla
```

```text
The program (gaps 1 to 4)
fine   the 483 cases give what they have to give
```

**`copias` to the outside.** With a public address, now the route is missing:

```text
copias → 192.0.2.200:443        no route                  -
```

The permission was there, because out is allowed by default. A route would be needed too, and that route would be valid for the whole subnet, `base` included. `base` would still be stopped by having no public address and by r-8, but no longer by a missing route. Before doing it, ask whether `copias` needs to go out to the internet.

**With the largest number**, two change. In c-05, r-5 now decides, and it doesn't get there. In c-09, r-6 decides, and it does. The others don't change, because at each end a single rule speaks, or none.

**The identity.** r-2 names the identity `sitio`, and `sitio-nuevo` has it: it gets into the database. r-1 names the group `web`, and it isn't in it: nobody gets in on port 443. Giving a machine the identity `sitio` is giving it the database. Only whoever administers those machines should be able to do it, and that is written in the access policy, not in the network rules.

## 4. The two rules

**The temporary one is r-4.** Its note says “until 9 April” (`hasta el 9 de abril`), and it is the 14th. It lets the group `web`, which is `sitio`, be entered on port 22 from `0.0.0.0/0`: the whole internet and also other machines of the Red, such as `sitio-nuevo`.

**The one that does nothing is r-6.** r-5 rejects port 22 from anywhere with priority 900, and r-6 has 1000. That is why Nahuel couldn't get in. Instead of changing the order, they put in r-4, with 500.

If only r-4 is deleted, nobody gets in: not the library either. One correction: delete r-4 and move r-6 to 800.

```json
{"id": "r-6", "sentido": "entrada", "prioridad": 800, "accion": "permitir", "aplica_a": "todas", "otra_punta": "203.0.113.24/32", "puertos": [22], "nota": "administración desde la biblioteca"}
```

```text
The corrected rules
fine   the library administers the site and the new site, nobody else gets in through port 22, and the rest is as it was
```

Two of the twelve change: c-05 stops getting there, because of r-5, and c-09 gets there, because of r-6.

**Others work too.** You can move r-5 to a larger number than r-6's. Or delete r-4 and r-5: what nobody allows is rejected by default. That leaves fewer rules, and one safeguard is lost: if tomorrow someone adds a wide permission with priority 1000, r-5 is no longer there to stop it. **It doesn't work** to narrow r-4 to the library's address and nothing else: it fixes `sitio`, leaves `sitio-nuevo` out, and r-6 still doesn't decide.

**The open connections.** In Google, the change applies to new ones. You have to look for administration sessions still open on `sitio` and close them. And since it was open to the whole internet, look in `sitio`'s logs for who got in: deleting the rule doesn't tell you.

## 5. The six cases

| | Solved by | Why |
| --- | --- | --- |
| 1 | policy | The request goes to the provider, not to a machine of the Red |
| 2 | policy | The key is on another computer and works from there. It is withdrawn |
| 3 | network | It is a connection to a machine of ours, and a rule lets it in |
| 4 | both | The port and the permission are two excesses. Each fix leaves the other |
| 5 | policy | You get into the console with an account, from anywhere |
| 6 | network | It is a connection between two machines of ours, with no cloud credential |

- **2** gets confused with 6 because both are about backups. Closing the network of the machine `copias` doesn't touch a key that is somewhere else.
- **4** looks solved with the port closed. The extra permission is still there: a mistake in the program can use it.
- **To whoever proposes closing the ports in case 1** I would show where the spreadsheet is: in a bucket, which appears neither among the five machines nor in the rules. The test is asking for the file without an account, before and after.

## 6. The shipyard

```text
x-1   192.0.2.77 → planos:443         gets there                a-1
x-2   planos → archivo:8443           no permission             a-4
x-3   planos → 192.0.2.200:443        no permission             none, by default
x-4   192.0.2.77 → medidas:443        no route                  -
x-5   archivo → planos:22             no permission             a-7
x-6   medidas → planos:22             gets there                a-6
```

- **x-3 is the one that would change.** Here, out is rejected by default, and no rule lets `planos` go out to the internet. With the Red's defaults, it would get there.
- **x-1 doesn't change:** someone outside starts the connection, and the reply from `planos` doesn't need an outbound rule.
- **x-2** has two rules that allow it, one per end. And a-4, with 700, rejects everything coming from `oficina`, before a-3.
- **x-5** is a tie: a-6 allows and a-7 rejects, both with 700. The one that rejects wins. In **x-6**, a-7 isn't about `medidas`, and a-6 remains.
