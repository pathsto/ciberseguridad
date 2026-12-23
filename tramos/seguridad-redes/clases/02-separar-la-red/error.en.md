---
original: fbdffe8be840
---
# The note for whoever comes next

Fictional case. The sound archive chose this plan. Each zone is a subnet, and the router drops whatever isn’t written:

```text
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona reserva: admin, copias
permite agente -> catalogo 443
permite oficina -> catalogo 443
permite cabina -> archivo 445
permite reserva -> servidores 22
```

Someone asked an assistant for a note for the person who will maintain the network. The note was written for this class. It’s tidy and sounds sure of itself. The tasks are the ones in `tareas.txt`. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would change in a copy of the plan, which count you would do and what you expect to see. For the correct ones, write what supports them. Paper is enough. If you want to run it, save the plan in `redes/nota.txt`.

> **Note for maintaining the network**
>
> 1. From `agente` you also reach `archivo`, even though no rule goes from one to the other.
> 2. If one day `catalogo` must not get to `archivo`, it’s enough not to have a rule between the two.
> 3. Whoever takes over `copias` can open connections to both servers: it’s the cost of having it fetch the data.
> 4. `catalogo` can’t start a connection to `copias`, and its nightly backup is made all the same.
> 5. If someone deletes recordings from `archivo`, tonight’s backup brings them anyway: `copias` can’t be reached.
> 6. If `admin` moves to the `agente` zone and keeps its tasks, the backups are within the agent’s reach again.
> 7. Moving `cabina` to the `servidores` zone cuts off no task and adds one host to the agent’s reach.
> 8. Moving `agente` to the `escritorio` zone adds nothing to its reach: it uses the same server as `oficina`.
> 9. The count coming out right doesn’t show that the router has these rules loaded. That’s tested on the network.

The next person is going to work with this note: whatever you don’t correct, they’ll believe.
