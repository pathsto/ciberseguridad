---
original: 537a3e5fdf1d
---
# Solution: the shipyard's report

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. `role/turnos` doesn't get there.** It can pass any role, and `role/render` trusts EC2. The third thing is missing: no line allows it `ec2:RunInstances`. **Written properly:** “`role/turnos` can pass any role and can't create a machine: today it doesn't get there. We need to ask what that line is for”. **What it took:** counting the three conditions of the step, and not stopping at the `*`. **Smallest proof:** `python3 caminos.py tabla astillero`, which has this line:

```text
  role/turnos               no
```

**5. `user/otto` does get there.** Its line lets it change the trust policy of `role/render`. It adds itself, takes the role and reads the plans. Today it can't take it, and that is exactly what it can change. **Written properly:** “`user/otto` doesn't read the plans with a permission of its own, and reaches them by opening the trust policy of `role/render`”. **What it took:** reading what that action changes, and not only whether it names the data. **Smallest proof:** the same command:

```text
  user/otto                 user/otto --open--> role/render
```

**8. Forbidding it to read isn't enough.** With `ec2:RunInstances` it would have all three things: it creates a machine, passes it `role/render`, and the machine reads the plans with that role. The prohibition would belong to `role/turnos`, which doesn't make that request. **Written properly:** “We would have to say by name which role it can pass, and it must not be `role/render`”. **What it took:** asking which identity makes the request. **Smallest proof:** the first row of the three attempts in reading 3, and what you saw in part 5 of the practice with the `Deny` of `publicar-sitio`.

## The ones that hold up

- **1:** its line allows reading `astillero-ejemplo-planos/*`.
- **2** is like 3 the other way round. It has all three things, for a single role: `role/estaticos`, which reads the site and has no arrow starting from it.
- **4:** `user/sensor-*` includes `user/sensor-grua`, which only saves measurements. It doesn't include `user/greta`.
- **6:** the trust policy of `role/turnos` names the container service. Greta gives permissions to a role that Greta doesn't use. It is something to note, and it isn't a path of Greta's.
- **7:** its line names `role/estaticos`. A new role isn't included. With `*` it would have been.
- **9:** the walk looks for whoever **creates** a machine with that role. Getting into one that is already running is another way, and it doesn't look at it.

Statements 3 and 5 teach the same thing from both sides: a `*` may not get there, and a line with a single name may.
