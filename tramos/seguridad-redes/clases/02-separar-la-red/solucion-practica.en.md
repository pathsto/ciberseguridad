---
original: dd28fd25e5d2
---
# Solution: how far the agent’s host gets

The output is real. It came from the lab’s `probar.sh`, run on 23 December 2026 with Python 3.14.3 on macOS. The program calculates with rules: it shows what’s written, not a network. `README.en.md` translates the output.

## 1. Being on the network doesn’t give trust

- **Point 2:** the same security requirements as a request that comes from someone else’s network. Trust isn’t given automatically for being on the organization’s network.
- **Point 3:** nothing. Being authorized for one resource doesn’t give you access to another.
- **Point 5:** it can be treated differently, even by denying it every connection to the resources.
- **First paragraph:** that they’re an ideal goal, and that not all of them may be fully met.
- **The sound archive’s sentence:** it’s contradicted above all by point 2. The server would have to look at who the person is, what they need to do and what state the laptop is in. Points 3 and 5 also serve to answer it. This practice’s zones cover one part: they limit connections and don’t ask who it is.

## 2. Counting by hand

```text
Desde agente se alcanzan 6 de los otros 7 equipos, con 3 zonas
  oficina    directo: misma zona
  impresora  directo: misma zona
  admin      directo: misma zona
  catalogo   directo: regla de la línea 7
  archivo    pasando por otro: agente -> admin -> archivo; agente -> catalogo -> archivo
  copias     pasando por otro: agente -> admin -> copias; agente -> catalogo -> copias
  No se alcanzan: cabina
```

- **The two shortest paths.** `agente -> admin -> copias`: the first step is the same subnet, and the second, `admin`’s rule. `agente -> catalogo -> copias`: the first is a rule, and the second, the same subnet. If you cut one, the other remains. The program shows only the shortest ones. There are longer ones, such as `agente -> oficina -> catalogo -> copias`: if you found one of those, it counts too.
- **With no rules at all** 3 can be reached: `oficina`, `impresora` and `admin`. No rule allowed them, so cancelling the rules changes nothing for them.
- **From `cabina`** it’s 3: `archivo` by a rule and, through it, `catalogo` and `copias`, which share its subnet.
- **Three subnets** says nothing about the reach. What defines it is who ended up with whom and what the rules let through.

**What the evidence doesn’t show:** that `catalogo` has a flaw, or that those are the rules loaded on the router.

## 3. A network you don’t know

The round changes on each run, so there’s no fixed answer. The most common mistakes:

- **Skipping the same subnet.** Each time you get to a host, first add its zone companions and then read the rules.
- **Reading the arrow backwards.** `permite luces -> agente 443` gives `agente` nothing: it’s `luces` that opens.
- **Stopping too soon.** The count ends when a whole pass adds nobody.

## 4. Sharing out into zones

In today’s network all the tasks work and the reach fails. This plan is one of those that work:

```text
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona admin: admin
zona copias: copias

permite agente -> catalogo 443              # read records and propose
permite oficina -> catalogo 443             # look up and correct
permite cabina -> archivo 445               # save tapes
permite admin -> catalogo, archivo, copias 22   # administer
permite copias -> servidores 22             # fetch the backups
```

The end of its output:

```text
Desde agente se alcanzan 2 de los otros 7 equipos, con 6 zonas
  catalogo   directo: regla de la línea 8
  archivo    pasando por otro: agente -> catalogo -> archivo
  No se alcanzan: oficina, impresora, cabina, admin, copias
bien     copias no se alcanza desde agente, ni directo ni pasando por otros
Con estas tareas no se puede bajar de 2: catalogo, archivo
Todo bien
```

`catalogo` and `archivo` stayed together, which is why `catalogo -> archivo 8443` doesn’t need a rule. Separating them also works, with that rule written: the count from `agente` doesn’t change, but `catalogo` now has only one of `archivo`’s ports open to it.

**Other plans that work,** tested with the lab:

- `agente` with `oficina` and `impresora`, and the rest the same. It reaches 4. It’s defensible if there’s no way to separate it, and you have to write why.
- `admin` and `copias` in the same zone.
- One zone per host.

**The ones that don’t work:**

- The same six zones, with `permite servidores -> copias 22`. There are twice as many zones as today and the path `agente -> catalogo -> copias` is still open.
- `agente` with `admin`: `agente -> admin -> copias` remains, because administering `copias` is a task.
- Removing every rule to and from `copias`. It can’t be reached, and there are no backups either.

**From `copias`** you reach `catalogo` and `archivo`. That’s the cost of fetching them. In this plan only `admin` can get to `copias`, so those two computers are the ones to protect most. So that a ruined recording doesn’t overwrite the good one: keep several versions, don’t delete the previous ones when backing up and test every so often that one can be restored.

**The path that remains.** One possibility: `catalogo` gets into `archivo` with an account that can only read. Whoever takes over `catalogo` could listen to recordings and not change them with that account. Another: what the agent proposes stays pending until someone accepts it.

**What it shows:** that, if the router applies those rules and nothing else, there’s no path of connections from `agente` to `copias`, and that no task on the list was cut off.

## 5. The ringed birds

**The count from `agente`:**

```text
Desde agente se alcanzan 2 de los otros 6 equipos, con 6 zonas
  base       directo: regla de la línea 9
  copias     pasando por otro: agente -> base -> copias
  No se alcanzan: tableta, camara, mapas, guarda
```

```text
Desde agente se alcanzan 4 de los otros 6 equipos, con 3 zonas
  tableta    directo: misma zona
  base       directo: regla de la línea 6
  mapas      pasando por otro: agente -> base -> mapas
  camara     pasando por otro: agente -> base -> camara
  No se alcanzan: copias, guarda
```

**The verdict:**

1. **Wrong.** In A, `base` can open a connection to `copias`, and the agent gets to `base`. The number of zones doesn’t change that.
2. **Wrong.** They’re in the same subnet. No rule is needed.
3. **Wrong.** The backups can no longer be reached, and they’re no longer made either: that rule was the only way to back up `base`. It had to be turned round.
4. **Correct.** The two rules that leave `trabajo` go to `base`, and none leaves `servidores` towards `reserva`.
5. **Unsupported.** There’s a written plan. Nothing shows what the router has loaded.

**The choice.** Today, B, even though it reaches more hosts: the records can be recovered if the backups are out of the path. A leaves `base` and `copias` within reach of the same host, so everything can be lost together. What counts is which host is reached, not how many.

**A plan C.** A with one rule turned round: `permite copias -> base 22` instead of `permite base -> copias 22`. From `agente` only `base` can be reached, and all the tasks still work. It can’t be less: the agent needs it.

**From `camara`.** In A it gets to 4: `tableta`, `mapas`, `base` and `copias`. In B, to 2: `base` and `mapas`. The choice doesn’t change; it has one more reason. In a plan C it’s also worth separating `camara` from `tableta`: they don’t share any task.

**What isn’t known:** whether the rules are loaded, whether the hosts can be taken over, whether there are reused passwords and whether the backups can be restored.
