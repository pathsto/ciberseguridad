---
original: 1f1cd93092b4
---
# A valid token isn't always the right one (8 min)

A program can publish from GitHub Actions, GitHub's service that runs automatic jobs when something changes in a repository. Instead of keeping a key, the job requests a **token**: a text signed by the platform, which says where it comes from and expires soon. The cloud checks it and gives it a temporary credential for the role.

The cloud looks at four things: the **signature**, the **issuer** (who made it), the **audience** (who it is for) and the **expiry**. Is that enough? No. GitHub uses the same issuer for every organization. **Any GitHub repository can get a token with those four things right.** What is missing is asking whose it is, and that is decided by a **condition** you write.

## What the token says

| Value | What it says |
| --- | --- |
| `sub` | Where it comes from, in a single text |
| `repository` | Organization and repository, by name |
| `repository_owner_id`, `repository_id` | The same, by number |
| `ref` | What triggered it: `refs/heads/main` is the `main` branch |
| `workflow` | The name of the workflow: the file that says which jobs run and when |
| `environment` | The environment, if the job uses one |

A workflow can have several jobs, and they all carry the same `workflow`. In this class's cases each workflow has only one, with the same name: that is why here `workflow` is enough to know which job it is.

`sub` changes shape depending on the case:

| The job runs because of… | `sub` |
| --- | --- |
| A change in the `main` branch | `repo:coro-ejemplo/sitio:ref:refs/heads/main` |
| A pull request | `repo:coro-ejemplo/sitio:pull_request` |
| A job that uses the environment `pruebas` | `repo:coro-ejemplo/sitio:environment:pruebas` |

A **pull request** is a proposed change that hasn't been accepted yet. An **environment** is a name that groups a job's settings. When there is an environment, `sub` doesn't say the branch.

## How far a wildcard reaches

In `StringLike`, the asterisk `*` replaces any number of characters: it compares letters, not intentions. `StringEquals` asks for the text to be equal, and there a `*` is just an asterisk.

**Fictional case.** A choir wants only the `main` branch of `sitio` (site) to publish. Someone writes:

```json
{ "StringLike": { "sub": "repo:coro-ejemplo*" } }
```

Its job gets in. So does `repo:coro-ejemplo/sitio:pull_request`: a change nobody accepted could already publish. And so does `repo:coro-ejemplo-norte/sitio:…`, which is **another organization**, because its name starts the same.

Adding the slash, `repo:coro-ejemplo/*`, keeps the other organization out. The pull request still gets in. With `StringEquals` and the whole text, neither of them gets in.

## Names can be used again

On GitHub, if an organization changes its name, the previous one becomes free and another account can take it. If it also creates a repository with the same name, its tokens can carry the **same** `sub`. The condition compares letters, and they are the same.

Numeric **identifiers** aren't reused. A condition with `repository_owner_id` and `repository_id` tells the two accounts apart, and keeps working if yours changes its name.

That is why GitHub changed the format. Repositories created after 15 July 2026 carry the numbers in `sub`:

```text
repo:coro-ejemplo@70412/sitio@99381:ref:refs/heads/main
```

Earlier ones keep the old format, unless someone turns on the new one or they change name or owner after that date. **Look at one of your own tokens before writing the condition:** if you expect one format and the other arrives, your own job is kept out.

The number says which repository it comes from, and nothing more. Several jobs run in that repository, on several branches. The condition has to say which one too.

## A case to decide

**Fictional case.** A school library asks for `repository_id` equal to its repository's, and nothing else. A token arrives from a pull request in that repository. Write down whether it gets in and what you would add. The check starts there.

## To take away

- Ask how long it lasts, who else can use it and what replaces it.
- If a key has to stay, you write down why and when it is changed. If it was copied, it is cut off now.
- A valid token says that the platform issued it. The condition decides whether it is from the right job.
- A wildcard compares letters. A name can be used again; an identifier can't.

> **Sources:** the token's values, the formats of `sub` and the July 2026 change, adapted from [OpenID Connect reference](https://docs.github.com/en/actions/reference/security/oidc) and [Renaming an organization](https://docs.github.com/en/organizations/managing-organization-settings/renaming-an-organization), by GitHub; why the issuer isn't enough, from [Best practices for using Workload Identity Federation](https://docs.cloud.google.com/iam/docs/best-practices-for-using-workload-identity-federation), by Google Cloud. Licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, trimming and our own examples. Link only: identifiers in a condition, from [IAM and AWS STS condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html), by Amazon Web Services. The choir and the library are our own.
