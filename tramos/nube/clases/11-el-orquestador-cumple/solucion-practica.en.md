---
original: 81768e1b4b77
---
# Solution: three copies, five accounts and six files

Your words and your order can be different. What is compared is what was decided and which data shows it. The output is from a real run of the lab's programs, with Python 3.14.3 on macOS, on 27 December 2026. It isn't from a cluster.

## 1. What there was

Three copies, in the namespace `biblioteca`, with the image `calafate/catalogo:7`.

## 2. The readings

1. It doesn't run them. It asks the API for Pods to be created or deleted, and other parts of the cluster make them run.
2. They only add up. There are no rules that forbid (deny).
3. Access to what a Pod can mount in that namespace, such as secrets, and the permissions of any service account in that namespace.
4. Weak.

## 3. The loop

```python
    if corren < pedidas:
        for _ in range(pedidas - corren):
            ordenes.append("crear")

    if corren > pedidas:
        for copia in copias[pedidas:]:
            ordenes.append("borrar " + copia["nombre"])
```

Here the newest ones are deleted, which are at the end of the list. Deleting the oldest is valid too. Both `if`s can be removed: if none is missing, `range` doesn't loop, and if there are none too many, `copias[pedidas:]` is empty.

## 4. The runs

**1.** The first pass creates three. The second does nothing (`nada que hacer`): they are already there.

```text
Pedidas: 3. Corren: 3.
  nada que hacer
Ahora corren:
  catalogo-1   calafate/catalogo:7
  catalogo-2   calafate/catalogo:7
  catalogo-3   calafate/catalogo:7
```

**2.** One is missing and it creates `catalogo-4`. It doesn't revive number `2`: it makes another.

**3.** It doesn't correct it. There are three and three were asked for:

```text
Pedidas: 3. Corren: 3.
  nada que hacer
Ahora corren:
  catalogo-1   calafate/catalogo:7-arreglo
  catalogo-3   calafate/catalogo:7
  catalogo-4   calafate/catalogo:7
```

**4.** It comes back with the image in the file. The fix was lost:

```text
Pedidas: 3. Corren: 2.
  creada   catalogo-5
Ahora corren:
  catalogo-3   calafate/catalogo:7
  catalogo-4   calafate/catalogo:7
  catalogo-5   calafate/catalogo:7
```

**5.** When the file changes, the first pass does nothing. The new image arrives with the copy that is replaced:

```text
Pedidas: 3. Corren: 2.
  creada   catalogo-6
Ahora corren:
  catalogo-4   calafate/catalogo:7
  catalogo-5   calafate/catalogo:7
  catalogo-6   calafate/catalogo:8
```

**6.**

- It was lost when `catalogo-1` was replaced. Nobody deleted it: the new copy came from the template, which never had it.
- `catalogo-4` and `catalogo-5` still have to be replaced, one at a time so that the page keeps working. That is what a Deployment does.
- Deleting it removes that changed copy, and the new one comes out as the file says. It isn't known how they got in: if it was through a flaw in the image, the new copy has it too. Nor what else they touched, or whether they changed the request. And deleting it loses what was inside to find out.

## 5. The ten questions

| | Answer | What decides it |
| --- | --- | --- |
| 1 | Yes | `mirar-pods` gives `list` on `pods`, and `celia-mira` is a ClusterRoleBinding: it holds in all of them |
| 2 | No | Its only role names `pods`, and not `secrets` |
| 3 | No | `leer-secretos` is a ClusterRole, but its two bindings are RoleBindings, in `biblioteca` and in `prestamos`. In `talleres` there is none |
| 4 | Yes | `cargar-avisos` gives `update`. The other role is called `solo-lectura` (read only) and takes nothing away |
| 5 | No | `publicar` names `pods` and `pods/log` |
| 6 | Yes | `publicar` gives `create` on `pods` in `biblioteca`, where the secret is |
| 7 | Yes | In `biblioteca` there is the account `copias`, which reads secrets in `prestamos` |
| 8 | Yes | `ver-la-lista` gives `list`, and the response brings the content |
| 9 | No | Its binding is a RoleBinding of `biblioteca` |
| 10 | No | Its two roles are about ConfigMaps. It doesn't read secrets or create Pods |

**Why the “no” in 5 isn't enough.** `puede.py` answers about one request: reading the secret through the API. It doesn't look at what the account can do with the requests it does get accepted.

**Number 6, step by step.** It creates a Pod in `biblioteca` that mounts `clave-copias` and writes it out. It reads the Pod's log.

**Number 7, step by step.** It creates a Pod in `biblioteca` that runs with the account `copias`. The program inside asks the API for `clave-prestamos`, with the permissions of `copias`, and writes it out. It reads the log. It never created anything in `prestamos`.

## 6. Separate

What shouldn't be next to it is **the account `copias`** and **the secret `clave-copias`**. One way out is a new namespace, `respaldo` (backup). Six lines change:

| Line | Change |
| --- | --- |
| A new `Namespace` | `respaldo` |
| The account `copias` | Moves to `respaldo` |
| The secret `clave-copias` | Moves to `respaldo` |
| The binding `copias-lee-su-clave` | Moves to `respaldo`, where the secret now is |
| The subject of that binding | `copias`, in `respaldo` |
| The subject of `copias-lee-prestamos` | `copias`, in `respaldo`. The binding stays in `prestamos` |

The last one is the most often forgotten, because it is in another namespace.

**It is also valid** to move the account and the secret to `prestamos`, where `publicador` doesn't create Pods either. It is simpler and mixes two keys in one place.

**It isn't enough** to move only the secret: the account `copias` stays within reach, and with it both keys. Moving only the account leaves `clave-copias` where it can be mounted.

- **`publicador` still reaches** `clave-modelo`, which `asistente` uses, and can run with that account. It can be accepted if it is a key with a spending cap and easy to change, with the reason written down. If not, `asistente` and its key also go to another namespace. The notices it changes and the page that shows them stay in `biblioteca`.
- **The key was already within reach.** Moving it doesn't erase what someone may have copied. The key is changed for a new one, the old secret is deleted and the audit log is checked for which Pods were created.
- **The filter is missing.** The checker follows the two routes from reading 2: mounting a secret and using another account. Without a filter, `publicador` can still create a Pod with power over the machine and read keys of other namespaces from there. For that, the full Restricted profile is demanded in `biblioteca`.

`guardia` no longer sees `clave-copias`, because its task is to check `biblioteca`. What is worth changing in that account is something else: to know whether a secret is missing it doesn't need its content, and `list` gives it that.

## 7. The filter

```python
        if propio(contenedor, "allowPrivilegeEscalation") is not False:
            motivos.append("allowPrivilegeEscalation")

        if "ALL" not in sacadas(contenedor):
            motivos.append("capabilities")

        if tipo_de_filtro(pod, contenedor) not in ("RuntimeDefault", "Localhost"):
            motivos.append("seccompProfile")
```

```text
avisos         rechazado: allowPrivilegeEscalation
buscador       rechazado: capabilities
catalogo       aceptado
estadisticas   aceptado
informe        rechazado: runAsNonRoot
tapas          rechazado: seccompProfile
```

- `avisos`: **the field is missing**. Nobody wrote `true`, and it is rejected all the same.
- `buscador`: the second container drops only `NET_RAW`. The first one is fine.
- `estadisticas`: it says everything in the container and nothing in the Pod. It is valid.
- `informe`: the Pod says `true` and the container `false`. The container counts.
- `tapas`: it says `Unconfined`.

```text
prueba         aceptado
visor          aceptado
```

- **`visor`** mounts the machine's `/etc`. It isn't right that it gets in. The full profile stops it, because it doesn't allow `hostPath`: it is something our filter lacks.
- **`prueba`** mounts `clave-copias` and runs with the account `copias`. It is the route from questions 6 and 7. The full profile **doesn't** stop it either: mounting a secret is allowed. With the separation in part 6 it stops working, because neither the key nor the account is in `biblioteca` any more.

Our filter is cut down. The Kubernetes one looks at more fields, and in `runAsNonRoot` and `seccompProfile` it also rejects a bad value written in the Pod, even if each container says the good one.

## 8. The puppet company

**“The page is fixed”.** Today it is, because of T2. **It doesn't last:** the file still has image 4. When one of the two copies is replaced, it comes back with the mistake (T1), and nobody will have touched anything.

**“`prensa` can't read secrets”.** If it asks for them through the API, it is true. **It isn't enough:** because of T3 it creates Pods in `funciones`, where `clave-cobros` is (T4). With a Pod that mounts it, it reads it in the log.

**“The filter stops any dangerous Pod”.** It stops those that don't meet the four fields. A Pod that meets them and mounts `clave-cobros` gets in. So does one that mounts a folder of the machine, if the filter looks only at those four.

**Tomorrow, in this order:**

1. **The file**, with image 5. It is one line, and until it is changed, any replacement shows phone numbers again. The running copies already have 5.
2. **`prensa` to another namespace**, with the same task and without `clave-cobros` next to it. Its binding in `funciones` is removed. And the new namespace demands the full Restricted profile: the four-field filter lets a folder of the machine through.
3. **Change `clave-cobros`** for a new one.

Starting with `prensa` can also be defended: a payments key is worth a lot, and the copies are fine today. What doesn't hold is leaving either of the two for another month.

**What isn't known:** whether `prensa` ever reached the key, who saw phone numbers while 4 was running, and who made the change by hand. The five pieces of data say what can be done, and not what was done: for that you need the audit log, if it was turned on.
