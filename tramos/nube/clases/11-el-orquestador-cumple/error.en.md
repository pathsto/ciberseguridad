---
original: 404356fe49fc
---
# The dairy farm's notes

Fictional case. A dairy farm runs «medidas» (measurements) in Kubernetes, a program that saves how much milk each cow gave. They asked an assistant for some notes about how it was set up. The notes were written for this class. **Three of the nine statements are wrong.**

**The task sheet:**

> - **F1.** The ReplicaSet `medidas`, in the namespace `tambo` (dairy), asks for 2 copies with the image `tambo/medidas:3`. Nobody else creates or deletes «medidas» Pods.
> - **F2.** `medidas-1` and `medidas-2` are running. Yesterday someone changed by hand the image of `medidas-2` to `tambo/medidas:3-prueba` (test). None has gone down since.
> - **F3.** The account `taller` (workshop) has two bindings, both RoleBindings of the namespace `tambo`. One gives it the Role `probar` (test): `get`, `list` and `create` on `pods`, and `get` on `pods/log`. The other gives it the ClusterRole `ver-textos` (see texts): `get` on `configmaps`.
> - **F4.** In `tambo` there is the secret `clave-veterinaria` (vet key). In the namespace `cuentas` (accounting), `clave-banco` (bank key). No service account in `tambo` has permissions in `cuentas`.
> - **F5.** In both namespaces there is a filter like the one in the class: it demands the four fields, in each container, and rejects if one is missing. It looks at nothing else.
> - **F6.** Someone wants to add the Pod `planilla` (spreadsheet). In the Pod, `runAsNonRoot` and `seccompProfile` are fine. Its only container, `carga` (upload), says only this: `"capabilities": { "drop": ["ALL"] }`.

> **Notes on the dairy farm**
>
> 1. Today two copies with different images are running, and the ReplicaSet won't correct it as long as both are still there.
> 2. If someone deletes `medidas-2`, the copy that replaces it comes out with `tambo/medidas:3`.
> 3. If someone deletes `medidas-1`, only one copy is left until a person creates another.
> 4. For the new copies to come out with the test image, the template has to be changed. The ones already running stay as they are.
> 5. Neither of `taller`'s two roles names secrets, so it can't get to know `clave-veterinaria`.
> 6. Creating Pods in `tambo` doesn't let `taller` mount `clave-banco`, or use an account that can read it.
> 7. `ver-textos` is a ClusterRole, and even so `taller` reads ConfigMaps in a single namespace.
> 8. `planilla` gets in: what `carga` doesn't say it takes from the Pod, which is fine.
> 9. The filter doesn't stop a Pod that meets the four fields and mounts `clave-veterinaria`.

For each one you mark as wrong, write **the data that refutes it** (a line of the task sheet or an idea from the class) and **the smallest test** that would show it, in a test cluster or with the class's programs. For the others, write what supports them. You don't need to run anything.
