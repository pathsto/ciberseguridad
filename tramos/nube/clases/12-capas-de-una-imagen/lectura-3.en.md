---
original: fafc819b90df
---
# Which step each thing comes from (8 min)

Hardly anyone writes layers by hand. You write a **Dockerfile**: a list of instructions for building the image. To know where a key can be left, you have to know what each one leaves.

| Instruction | What it does | Where it leaves something |
| --- | --- | --- |
| `FROM` | Chooses the image you start from | Its layers and its config |
| `COPY` | Copies files from your folder | A layer |
| `RUN` | Runs a program during the build | A layer with what changed, and the command in the history |
| `ARG` | Receives a value at build time, with `--build-arg` | The history, in the config |
| `ENV` | Defines a variable the program will see | The config |
| `CMD` | Says what starts | The config |

The **history** is the part of the config that writes down how each step was built. `docker history` shows it.

## A worked case: three ways of using a key

**Fictional case.** A guitar maker downloads a list of woods with a key, while the image is being built.

**With `ARG`.** The value isn't there when the container runs, and that is why it looks safe. But it stays written in the history. Docker's documentation warns against using it for keys.

**Copying it and deleting it afterwards.** `COPY` closes a layer with the key. The `RUN rm` that follows adds another one, with the marker.

**Mounting it.** A secret mount puts the key in a file **only while that `RUN` lasts**:

```sh
RUN --mount=type=secret,id=maderas bajar-lista --clave-en /run/secrets/maderas
```

(`bajar-lista` is an invented program that downloads the list; `--clave-en` says which file the key is in.) At build time you say where to take it from, with `docker build --secret id=maderas,src=maderas.clave .` The key doesn't go through `COPY`, and the mounted file doesn't get into the layer. The history keeps the command, which names the file and not what it says.

Mounting isn't magic. If the program copies the key to another file, or writes it in what it generates, that file **does** stay in the layer. That is why you search again.

## Two places to search

A complete search looks at **all the layers**, not only what is visible at the end, and at **the config**: variables and history. And it finds what it is asked for. A key that is compressed or written another way doesn't turn up in a text search. The sentence you can stand behind is “I searched for this text in the layers and in the config, and it isn't there”.

## If the image is already out

Rebuilding the image fixes the next one. Whoever downloaded the previous one keeps it, and deleting the tag doesn't take it away from them. Nor do you know whether anyone opened it. So:

1. **Revoke the key** where it is used, so that it stops working. That is what cuts the problem.
2. Create another, and build the image without leaving it inside.
3. Publish it, tell whoever uses the previous one and delete the old one from where it is published.
4. Look at the log of the key's use, from the day the image came out.

Sometimes revoking it before having the new one stops work that can't stop. Then the other one is created first and the old one is revoked as soon as it has been replaced. The case decides. What doesn't change is that it has to be revoked.

## A case to decide

The same guitar maker found the key in `ENV`, in the image published a month ago. The proposal is to delete the tag and publish another image without that line. Write down what that solves, what stays open and where you would start. The check asks about similar cases.

## To take away

- An image is a stack of tars and two JSON files. You can open it without starting anything.
- Deleting in a layer covers; it doesn't remove.
- A tag can be moved. A digest names a content, and doesn't say whether it is good.
- A key can be left in a layer or in the config. You have to search in both.
- If the image is already out, the key is revoked.

> **Sources:** secret mounts, and that arguments and variables stay in the image, from [Build secrets](https://docs.docker.com/build/building/secrets/); what `docker history` shows and the warning about `ARG`, from “ARG” in [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), by Docker, linked only and in our own words. The history and the variables, from [Image Configuration](https://github.com/opencontainers/image-spec/blob/v1.1.1/config.md), by the Open Container Initiative, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Revoking an exposed key right away and creating another, adapted from “Remediation” in [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and our own order. The guitar maker and its programs are invented.
