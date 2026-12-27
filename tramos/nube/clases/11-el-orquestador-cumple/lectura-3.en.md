---
original: 02b793f3b6a7
---
# A filter at the entrance (8 min)

Once the API knows which account is asking, it looks at two things before writing the request down. First, permissions: whether that account **can** make that request. Then, **admission**: **what** the request **brings**. An admission filter reads the whole Pod and accepts or rejects it, even if whoever sends it has permission.

Kubernetes comes with one that applies profiles already written. The strictest is called **Restricted**. Here we use four of its controls, which are limits from class 6 under another name.

## The four fields

| Field | Which limit it asks for | What it has to say | Where it goes |
| --- | --- | --- | --- |
| `runAsNonRoot` | That it doesn't run as root, the account that administers everything | `true` | In the container or in the Pod |
| `allowPrivilegeEscalation` | That it doesn't gain privileges later, when running another program | `false` | Only in the container |
| `capabilities.drop` | No **capabilities**, the parts root's powers are divided into | A list with `ALL` | Only in the container |
| `seccompProfile.type` | With the filter on **system calls**, the requests to the kernel, the core of the operating system | `RuntimeDefault` or `Localhost` | In the container or in the Pod |

They go inside `securityContext`. There are two rules for reading them:

- **If it is in both places, what the container says counts.** If the container says nothing, what the Pod says counts. That is our filter's rule. The Kubernetes one is stricter: it also rejects a bad value written in the Pod, even if the container says the good one.
- **Each container is checked.** One that fails is enough to reject the whole Pod.

## A worked case

**Fictional case.** A lighthouse open to visitors has «mareas» (tides), a page with the times. This is its `spec`:

```json
{
  "securityContext": { "runAsNonRoot": true },
  "containers": [
    {
      "name": "web",
      "image": "faro/mareas:2",
      "securityContext": {
        "allowPrivilegeEscalation": false,
        "capabilities": { "drop": ["ALL"] }
      }
    }
  ]
}
```

1. **`runAsNonRoot`:** the container doesn't say. The Pod does, `true`. It passes.
2. **`allowPrivilegeEscalation`:** `false`, in the container. It passes.
3. **`capabilities`:** it drops `ALL`. It passes.
4. **`seccompProfile`:** the container doesn't say and the Pod doesn't say. **It is rejected.**

Nobody wrote anything dangerous. **A field is missing**, and the profile rejects absence too. In class 6, Docker put that filter in by itself. Here it has to be written.

The most common mistake when programming a filter is to look for the bad value: “reject it if it says `Unconfined`”. That lets through the one that says nothing. It is written the other way round: **accept only if it says what it has to say**.

## What the filter doesn't look at

- **The rest of the profile.** Restricted asks for more. For example, it doesn't allow mounting a folder of the machine (`hostPath`). With four fields you don't see it.
- **Which secret is mounted and which account it runs with.** Not even the full profile stops that: mounting a secret is normal use. The second route in the previous reading gets through this filter without trouble.
- **What the program does.** It reads the configuration, and not the code.

So the filter and the separation don't replace each other. The filter reduces what a Pod can do **to the machine**. Separating namespaces decides **which secrets and accounts** whoever creates it reaches. And they need each other: whoever reaches the machine can read keys of other Pods running there, from another namespace too. That is why, when separating, it is best to demand the full profile as well. The four-field one isn't enough, because it lets `hostPath` through.

## Filter and loop, together

Kubernetes's filter, when it rejects, checks Pods, not ReplicaSets. If the template is wrong, the ReplicaSet is accepted and its Pods aren't. The controller counts zero, asks again and gets rejected again. From outside you see an accepted request and no copies. The fix is in the template.

## One to decide

**Fictional case.** The lighthouse adds «postales» (postcards), which opens photos sent by anyone. Whoever publishes it says: “The four fields are fine, so I'm putting it in the same namespace as the payments key”. Its Pod runs with a service account of its own, without any permission, and doesn't mount secrets. In that namespace, the account `folletos` (leaflets) can create Pods.

On paper, without reading on, write down who can reach the payments key and what you would change. The check asks about this.

## Takeaways

- Kubernetes moves the number of copies towards what is written. The fix that lasts is the one in the file.
- RBAC permissions add up. None of them forbids.
- Whoever creates a Pod reaches the secrets and the service accounts of that namespace. You separate with another namespace.
- A well-written filter asks for the good value, and also rejects what is missing.

> **Sources:** the four controls, their values and what else the profile asks for, adapted from “Restricted” in [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/); that when rejecting it checks Pods and not the resources that create them, from [Pod Security Admission](https://kubernetes.io/docs/concepts/security/pod-security-admission/); that whoever reaches the machine can read data from other containers, from [Role Based Access Control Good Practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/). They are by The Kubernetes Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, cut down to four fields and our own examples. The lighthouse is invented.
