---
original: 33d0599d1668
---
# Three copies, five accounts and six files

The practice adds up to 185 minutes in eight parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it over two days, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 7: the class texts, the lab's README and the linked pages. In part 8, **no help**: only your notes. It is free, and you don't need a cluster, Docker or a cloud account. The internet is used to download the lab and for part 2.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**All the organizations are fictional.** The files have the shape of Kubernetes ones, and no program launches anything: the copies are lines in a file.

**The case.** The **Red de Bibliotecas Populares Calafate**, a network of community libraries, moved its catalogue to Kubernetes. Celia Brizuela coordinates. Nahuel Ortiz looks after the systems: Nahuel administers the cluster, with an account that isn't in the files.

## 1. Look at what there is (10 min)

You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/nube/labs/11-el-orquestador-cumple/inicial` to a place of your own and call it `orquestador`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path of `orquestador`. If the path has spaces, it goes in quotes.
4. Look at the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is | Part |
| --- | --- | --- |
| `pedido.json` (request) | The catalogue's ReplicaSet | 3 and 4 |
| `bucle.py` (loop) | The controller, half done. You complete it | 3 |
| `simular.py` (simulate) | Runs it and keeps track of the copies | 3 and 4 |
| `quien-puede.json` (who can) | Namespaces, accounts, secrets, roles and bindings | 5 |
| `respuestas.json` (answers) | For your ten answers | 5 |
| `puede.py` (can) | Answers whether the API accepts a request, by looking at the roles | 5 and 6 |
| `separado.json` (separated) | Starts the same as `quien-puede.json`. You change it | 6 |
| `filtro.py` (filter) | The admission filter, half done. You complete it | 7 |
| `seis/` (six) and `aparte/` (separate) | Pods to run through the filter with `mirar.py`, which uses `leer.py` | 7 |

`bucle.en.py` and `filtro.en.py` are the same, with the comments in English. To use one, delete the Spanish one and rename it to `bucle.py` or `filtro.py`.

5. Open `pedido.json` and write down three pieces of data: how many copies it asks for, in which namespace and with which image.

**To pick up again:** the `orquestador` folder and your three pieces of data.

## 2. Three short readings (20 min)

They are in English.

**[Controllers](https://kubernetes.io/docs/concepts/architecture/controller/).** Read from the beginning up to “Direct control”.

1. Does the Job controller run the Pods itself? What does it do?

**[Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).** Read “Role and ClusterRole”, up to the examples.

2. How do permissions combine, and which kind of rule doesn't exist?

**[Role Based Access Control Good Practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/).** Read “Listing secrets” and “Workload creation”.

3. Which two things does permission to create Pods in a namespace give, without saying so?
4. How does it describe the boundaries within a single namespace?

**If one doesn't open**, go on with the class readings, which explain the same thing, and write down which one was missing.

**To pick up again:** your four answers.

## 3. The loop (25 min)

Complete `bucle.py`. The function `decidir` (decide) gets the request and the list of running copies, and returns a list of orders. They are texts, of two forms:

- `"crear"` (create), once for each missing copy;
- `"borrar NAME"` (delete), once for each extra copy.

If none is missing or extra, the list stays empty. **It only counts copies**: it doesn't look at which image each one has.

Three hints. To repeat something twice:

```python
for _ in range(2):
    ordenes.append("hola")
```

`copias[3:]` is the list without the first three. And the name of a copy is `copia["nombre"]`.

1. Complete the two marked places. Respect the indentation, the spaces at the beginning.
2. Which one is deleted when there are too many is your choice: write it in one line. Kubernetes follows several criteria, and one is that the newer ones go first.
3. **The checker.** From your `orquestador` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/nube/labs/11-el-orquestador-cumple/check.sh . bucle
   ```

   The dot is the folder you are in. Without `sh`, for example on Windows: `py PATH\tramos\nube\labs\11-el-orquestador-cumple\comprobar.py . bucle`. The line that fails shows the case.

   If you can't get it to work, the lab's README has “If something fails”. If you still can't, open this part's solution, copy the program and explain each line in your own words.

**To pick up again:** `bucle.py` and the output.

## 4. The runs (25 min)

`python3 simular.py vuelta` makes **one** pass of the loop and shows what is left. In a cluster those passes go on by themselves. Here you make them, to see each one.

Before each `vuelta` (pass), write down which copies will be left and with which image. The names carry a number that is never repeated.

1. Start from scratch and make two passes. What does the second one do?

   ```sh
   python3 simular.py empezar
   python3 simular.py vuelta
   python3 simular.py vuelta
   ```

2. Stop one. Predict, and make a pass:

   ```sh
   python3 simular.py apagar catalogo-2
   python3 simular.py vuelta
   ```

3. There is a mistake on the page, and someone fixes it by hand in one copy. Predict, and make a pass:

   ```sh
   python3 simular.py cambiar catalogo-1 calafate/catalogo:7-arreglo
   python3 simular.py vuelta
   ```

4. That copy goes down. With which image does it come back?

   ```sh
   python3 simular.py apagar catalogo-1
   python3 simular.py vuelta
   ```

5. Now do it properly: in `pedido.json`, change the image to `calafate/catalogo:8`. Predict, and make a pass. Then stop `catalogo-3` and make another.
6. Answer on paper:
   - At which moment was the fix from point 3 lost? Did anyone delete it?
   - After point 5, two different images are running. What is missing for all three copies to have 8?
   - Someone gets into a copy and changes its program. Nahuel deletes it. What does that fix, and what isn't known yet?

If you want to repeat it, `python3 simular.py empezar` goes back to the beginning. You put the request back to image 7 yourself.

**To pick up again:** your predictions, the output and the three answers. **It is the best place to stop.**

## 5. Ten questions (30 min)

`quien-puede.json` has three namespaces and **five accounts**. The secrets come without their content. This is what each one does:

| Account | What it is | Its task |
| --- | --- | --- |
| `celia` | A person | Looks at which Pods are running in every namespace |
| `guardia` (on call) | A person | Checks every morning that no secret is missing in `biblioteca` |
| `publicador` (publisher) | Service account | Publishes the catalogue: creates and deletes Pods in `biblioteca`, and reads their log |
| `asistente` (assistant) | Service account | The agent that answers questions. It reads and changes the page's notices |
| `copias` (backups) | Service account | Makes the backups. It reads two keys |

The notices are ConfigMaps, objects with texts that the page shows and nobody runs. There is **no** admission filter yet.

On paper, and **without running anything**, answer “yes” or “no”, with the roles and the bindings that decide it. The questions are of two kinds:

**Does the API accept this request?** Only what the roles give counts.

1. `celia` asks for the list of Pods in `prestamos` (loans).
2. `celia` asks to read `clave-copias`, in `biblioteca`.
3. `copias` asks to read `clave-inscripciones`, in `talleres` (workshops).
4. `asistente` asks to change a ConfigMap in `biblioteca`.
5. `publicador` asks to read `clave-copias`, in `biblioteca`.

**Can it end up knowing the content?** Any route its permissions open counts.

6. `publicador`, that of `clave-copias`.
7. `publicador`, that of `clave-prestamos`, which is in the namespace `prestamos`.
8. `guardia`, that of `clave-copias`.

**And two more.**

9. Does the API accept `publicador` creating a Pod in `prestamos`?
10. Can `asistente` end up knowing the content of `clave-copias`?

Then:

1. Write them in `respuestas.json`, in quotes: `"yes"` or `"no"`.
2. Check the ones about the API with `puede.py`. It takes the file, the account, the verb, the resource and the namespace. Reading is `get`, asking for the list is `list` and changing is `update`:

   ```sh
   python3 puede.py quien-puede.json celia list pods prestamos
   ```

   It answers `sí` (yes) and the role that gives it, or `no`.
3. Run the ten through the checker, with `respuestas` instead of `bucle`.
4. `puede.py` answers “no” to number 5, and it is true. Write in two lines why that answer isn't enough to say that the key is safe.
5. For 6 and 7, write the steps, one per line.

**To pick up again:** the answers with their reason, and the steps.

## 6. Separate (30 min)

The routes in 6 and 7 have to be cut, with the five accounts still doing their task. **Don't take permissions away from anyone**: the fix is about place.

1. On paper, before touching the file: which things in `biblioteca` shouldn't be next to whoever creates Pods? Which namespace do they go to?
2. Change `separado.json`. A service account, a secret and a binding live in the namespace their `namespace` says. Moving is changing that value. Two things to look at:
   - A new namespace has to be created: copy a `Namespace` line.
   - A binding names the account **with its namespace**. If the account moves, every binding that names it changes.
3. Run the checker with `separado`. If it says that `copias` lost a key, look for a binding that still names the old place.
4. Answer with `puede.py` and your file: does `copias` still read its two keys?
5. Answer on paper:
   - Which secret does `publicador` still reach? Would you accept it? What would you do if not?
   - In a real cluster, moving the secret isn't enough to be at ease about that key. Why, and what else would you do?

**To pick up again:** `separado.json` and your answers.

## 7. The filter (30 min)

1. Open the six files in `seis/` and complete a table **before** programming: which one gets in, which one doesn't, and which field decided. **Two get in.** The rules are in reading 3.
2. Complete the three missing checks in `filtro.py`. The one for `runAsNonRoot` is already there: copy its shape. Each comment says which function to use:

   | Function | What it returns |
   | --- | --- |
   | `propio(contenedor, campo)` | What the container says, or `None` if it says nothing |
   | `heredado(pod, contenedor, campo)` | What the container says and, if it says nothing, what the Pod says |
   | `sacadas(contenedor)` | The list of capabilities it drops. It can be empty |
   | `tipo_de_filtro(pod, contenedor)` | The type of the system call filter, or `None` |

   In Python, the file's `true` and `false` are `True` and `False`. To know whether something is missing from a list you write `"something" not in lista`.
3. Run it, compare with your table and decide **which one is wrong** if they differ:

   ```sh
   python3 mirar.py seis
   ```

   `aceptado` is accepted, and `rechazado` is rejected.
4. Run the checker with `filtro`.
5. Open the two in `aparte/`. Predict what your filter will say, and run `python3 mirar.py aparte`. For each one, answer: is it right that it gets in? Would the full Restricted profile stop it? Look at reading 3, or at the list of allowed volumes in [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/).
6. Run the checker without a second word. It has to end in «Todo bien.» (all good).

**To pick up again:** the table, `filtro.py` and the answers about `aparte/`.

## 8. The puppet company (15 min)

On paper and with **no help**. Fictional case.

A puppet company sells tickets with Kubernetes. This is what is known:

> - **T1.** The ReplicaSet `entradas` (tickets), in the namespace `funciones` (shows), asks for 2 copies with the image `titeres/entradas:4`. That version has a mistake: the page shows the phone number of whoever bought.
> - **T2.** Yesterday someone changed by hand the image of the two running copies to `titeres/entradas:5`, which fixes it. The page no longer shows phone numbers. Nobody touched the file.
> - **T3.** The account `prensa` (press) tests posters: it can create Pods in `funciones` and read their log. It can't read secrets.
> - **T4.** In `funciones` there is the secret `clave-cobros` (payments key), which «entradas» uses to charge.
> - **T5.** An admission filter demands the four fields of the class, in every namespace.

Whoever coordinates writes: “Case closed. The page is fixed, `prensa` can't read secrets and the filter stops any dangerous Pod”.

Hand in, in less than a page: which part of each of the three statements holds and which doesn't, with the data that shows it; what you change tomorrow and in which order, with the reason; and what can't be known from these five pieces of data.

**To pick up again:** save your answer before opening the solution.

> **Sources:** the three readings in part 2 and the four controls are from [the Kubernetes documentation](https://kubernetes.io/docs/home/), by The Kubernetes Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The criterion of deleting the newer ones first, one of several, is from [ReplicaSet](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/). The lab and the cases are our own and invented.
