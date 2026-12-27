---
original: f685ad5463b7
---
# Who can write it (8 min)

If what is written rules, it matters who can write. In Kubernetes that is decided with **RBAC**, role-based access control.

## The pieces

- **Namespace:** a division of the cluster, with a name. Pods, secrets and roles live in one.
- **Account:** whoever asks. It can be a person or a **ServiceAccount**, the one a program uses. Each service account lives in a namespace.
- **Secret:** an object that holds a key or a password.
- **Role:** a list of permissions in a namespace. It says which verbs (`get`, `list`, `create`, `delete`) on which resources (`pods`, `secrets`).
- **RoleBinding:** the **binding** that gives a role to an account, in a namespace.
- **ClusterRole** and **ClusterRoleBinding:** the same, without a namespace of their own.

What decides **where** a permission holds is the binding:

| Binding | Role it names | Where it holds |
| --- | --- | --- |
| RoleBinding | Role | In the binding's namespace |
| RoleBinding | ClusterRole | **Also only in the binding's namespace** |
| ClusterRoleBinding | ClusterRole | In every namespace |

## Here permissions only add up

In class 2 of this stage, a `Deny` that matched always won. **In RBAC there are no rules that forbid.** What no role gives is rejected, and one role giving it is enough. A role called «solo-lectura» (read only) takes nothing away from anyone: it adds reading. To trim an access you have to find all of that account's bindings and remove the one that is too much.

## A worked case

**Fictional case.** A stained-glass workshop has the namespace `vitrales`, with the secret `clave-planos`. The account `pintura` (painting) has a single role: `get`, `list` and `create` on `pods`, and `get` on `pods/log`, the log of what a Pod writes. Someone says: “It can't read secrets, so the key is safe”.

1. **Does the API accept it reading the secret?** No. No role gives it `get` on `secrets`.
2. **What can it create?** Pods in `vitrales`, with whatever content it wants.
3. **What can a Pod have?** A secret from its own namespace, **mounted** as a file. Whoever creates the Pod doesn't need permission to read that secret.
4. **So:** `pintura` creates a Pod that mounts `clave-planos` and writes it to the log. Then it reads the log. **It reaches the key.**

There is a second route. Each Pod runs with a service account, and whoever creates it chooses which, among those of the same namespace. The program inside asks with the permissions of **that** account. If in `vitrales` there is an account that can read something in another namespace, `pintura` gets there too.

That is why there are two different questions, and it is best to write them separately:

- **Does the API accept this request?** It is answered by looking at roles and bindings.
- **How far can it get?** It is answered by following what it can create.

## Another permission that says less than it gives

`list` on `secrets` looks like “seeing the names”. It isn't: the response also brings the content. The same goes for `watch`, which reports each change.

## What gets changed

Taking `create` away from `pintura` stops its work. What gets changed is **what is next to it**. The documentation says that boundaries within a namespace are weak, and recommends different namespaces for what needs different trust. The secret and the account that uses it go to another namespace, where `pintura` creates nothing.

## One to complete

**Fictional case.** At the same workshop, `soldadura` (welding) has a single role in `vitrales`: `list` on `secrets`, “to check that none is missing”. It doesn't create Pods.

Complete on your sheet:

- If it asks for `get` of `clave-planos`, the API…
- The content of `clave-planos`…, because the response to `list`…
- If the account that uses `clave-planos` is sent to another namespace and the secret stays, `soldadura`…

To compare: it rejects it, because no role gives it `get`. It knows it anyway, because `list` brings the content. And it stays the same: what has to move is the secret.

> **Sources:** roles, bindings and that permissions only add up, adapted from [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/); what creating a Pod gives, what `list` shows and what to separate namespaces for, from [Role Based Access Control Good Practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/); that whoever creates a Pod can read the secrets in its namespace, from [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/). They are by The Kubernetes Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, summary and our own examples. The workshop is invented.
