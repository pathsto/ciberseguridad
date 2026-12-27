---
original: 3388299d9544
---
# What is written and what there is (8 min)

A **container** is a process on a machine with a separate view: its own files, its own network, its own processes. With one, a single command is enough. With forty, spread over several machines, someone has to decide where each one goes and launch again the one that goes down.

That is what an **orchestrator** does. **Kubernetes** is a widely used one. The set of machines it manages is called a **cluster**. You don't give it orders like “launch this now”. You write down **what there has to be**, and it takes care of it.

## The words you need

- **Pod:** the smallest thing Kubernetes launches. It is one or more containers that go together. In this class, almost always one.
- **API:** the door through which every request enters the cluster, from a person or from a program.
- **ReplicaSet:** a request for so many identical copies of a Pod.
- **Controller:** a program that looks at what was asked for, looks at what there is and asks for what is missing. Then it looks again. It never ends.

The documentation compares it with a thermostat. You choose the temperature: that is the **desired state**. The room's temperature is the **current state**. The thermostat turns things on or off to bring one closer to the other.

## A worked case

**Fictional case.** A kayak rental has «turnos» (bookings), the page where people reserve one. It asked for two copies:

```json
{
  "apiVersion": "apps/v1",
  "kind": "ReplicaSet",
  "metadata": { "name": "turnos", "namespace": "kayaks" },
  "spec": {
    "replicas": 2,
    "selector": { "matchLabels": { "app": "turnos" } },
    "template": {
      "metadata": { "labels": { "app": "turnos" } },
      "spec": { "containers": [ { "name": "web", "image": "kayaks/turnos:4" } ] }
    }
  }
}
```

These files are usually written in YAML, another format. Kubernetes also accepts JSON.

| Part | What it says |
| --- | --- |
| `replicas` | How many copies there have to be |
| `selector` | How it recognizes its own: by a label |
| `template` | What each new copy is like. Here, which image it uses |

In this class, **“a copy goes down” means that its Pod stops existing**: someone deletes it, or its machine is lost. If only the program inside stops, Kubernetes starts it again in the same Pod, with whatever image that Pod has. In that case the controller creates nothing, and an image changed by hand stays.

`turnos-1` and `turnos-2` are running. In a real cluster, the names end in random letters. Look at what happens at three moments:

1. **`turnos-2` goes down.** The controller counts: there is one and two were asked for. It creates another one, from the template. Nobody had to tell it.
2. **Someone changes by hand the image of `turnos-1`**, which is running, to `turnos:4-prueba`. The controller counts: there are two and two were asked for. **It does nothing.** A ReplicaSet counts copies. It doesn't check whether each one still matches the template.
3. **`turnos-1` goes down.** There is one, and it creates another. With which image? With the one in the template: `turnos:4`. The change made by hand was lost, and nobody deleted it on purpose.

The second one is where people go wrong most. “It moves what there is towards what was asked for” sounds as if it corrected everything. It corrects what it looks at, and this one looks at the number.

## What changes for whoever looks after the system

- **A fix made by hand lasts as long as that copy.** The one that lasts is the one in the file.
- **Changing the file doesn't touch the copies already running either.** With a ReplicaSet, the new image appears when a copy is replaced. That is why in practice people almost always use a **Deployment**, which manages ReplicaSets and gradually replaces the copies when the template changes. Here we use the ReplicaSet on its own to see the loop.
- **Deleting a copy doesn't get rid of it.** If the request is still written, it comes back. That also holds if what is running is something you didn't want.
- **Whoever can write the request decides what runs**, even if they never launch anything with their own hands. The controller launches it for them.

Before the check, cover the three moments and tell them from memory, with what the controller does in each one.

> **Sources:** the desired state, the current state and the thermostat, adapted from [Controllers](https://kubernetes.io/docs/concepts/architecture/controller/); that a ReplicaSet doesn't make the Pods already running match a new template, from [ReplicaSet](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/); that the image of a running Pod can be changed, from [Pods](https://kubernetes.io/docs/concepts/workloads/pods/); that a container that stops is started again in its same Pod, from [Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/); what a Deployment does, from [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/); the JSON format, from [Objects in Kubernetes](https://kubernetes.io/docs/concepts/overview/working-with-objects/). They are by The Kubernetes Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, summary and our own example. The rental is invented.
