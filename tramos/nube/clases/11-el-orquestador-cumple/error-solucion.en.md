---
original: f73bbf58f592
---
# Solution: the dairy farm's notes

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The controller puts it back.** **F1 refutes it:** the request is still written and says 2. The controller counts one and creates another, without anyone asking. **Smallest test:** in `simular.py`, stop a copy and make a pass. **What was needed:** telling the copy apart from the request. For only one to be left, `replicas` is changed.

**5. Not naming them isn't enough.** **F3 and F4 refute it:** `probar` gives `create` on `pods` in `tambo`, and that is where the secret is. `taller` creates a Pod that mounts it and writes it out, and reads its log. The roles answer whether the API accepts it reading the secret, and that is indeed rejected. **Smallest test:** in a test cluster, with an invented secret, create that Pod with the account `taller` and read the log. **What was needed:** following what the account can create.

**8. That field isn't taken from the Pod.** **F5 and F6 refute it:** `carga` doesn't say `allowPrivilegeEscalation`, which goes only in the container. It is missing, and it is rejected. The note is right about the other two: `runAsNonRoot` and `seccompProfile` are indeed taken from the Pod. **Smallest test:** run that Pod through `mirar.py`. It gives `rechazado: allowPrivilegeEscalation`. **What was needed:** looking field by field at where each one goes.

## The ones that hold

- **1:** there are two and two were asked for. A ReplicaSet counts copies, and doesn't compare images.
- **2:** the new copy comes from the template, which says `tambo/medidas:3` (F1).
- **4** looks like 3, because both are about new copies. This one is right: they come from the template, and changing it doesn't touch the ones that are running.
- **6** looks like 5. The difference is F4: a `taller` Pod lives in `tambo`, can only mount secrets from `tambo`, and no service account it can use has permissions in `cuentas`.
- **7:** what decides is the binding, and it is a RoleBinding of `tambo` (F3).
- **9:** the filter looks at the four fields and nothing else (F5). It is the route from number 5.
