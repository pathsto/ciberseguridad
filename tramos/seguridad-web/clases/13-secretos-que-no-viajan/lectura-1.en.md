---
original: 037b1590de5b
---
# Where the key ended up and who could have seen it

## A key that speaks for the workshop

A fictional case, the same one throughout the class. A workshop repairs phones. To let people know their device is ready, it asks an outside service to send a message. The service accepts the request only if it carries a **key** (*API key*): a long text, made at random.

The key is not a person’s password. It identifies a program, and **whoever has it can make requests as if they were the workshop**. The service cannot see who is sending it. That is why it is a **secret**.

The workshop has four keys from the same service, and all four leaked in different places:

| Where it ended up | Who could have seen it |
| --- | --- |
| In the code | Whoever can read the repository, or has a copy |
| In a file deleted in an earlier commit | The same people: the old version is still stored |
| In the page’s JavaScript | Whoever can open that file on the site, even if they have never seen the repository |
| In the log, the file where the program writes down what it does | Whoever can read that file, or the places it is copied to |

**The question is who could have seen it, not who saw it.** There is almost never a record of who read a file. So you work with what was possible.

The third row is the one most often missed. The repository can be private, and the JavaScript is still sent to every visitor’s browser. Shrinking the file or renaming the variables does not hide the key: the browser needs it in order to use it, and what the browser has can be read by whoever controls it.

## Three searches, because there are three places to look

**Git** stores versions of a folder. Each stored version is a **commit**, and all of them together are the **history**. Deleting a file and making a commit creates a version without it. The earlier ones do not change.

To search you need a known text. This service’s keys all start with `tlr_`: that is their **prefix**.

**1. In today’s files.** `git grep` searches the files Git tracks. `-n` adds the line number.

```sh
git grep -n "tlr_"
```

**2. In the history.** `git log` lists commits. With `-S` and a text, it keeps only those that changed **how many times** that text appears in a file. `--all` looks at every branch, `--oneline` uses one line per commit and `--name-status` says which file was added (`A`), changed (`M`) or deleted (`D`).

```sh
git log --all --oneline --name-status -S"tlr_"
```

It has a blind spot: if a commit swaps one key for another, the count stays the same and `-S"tlr_"` does not show it. That is what `-G` is for: it shows the commits where some added or removed line contains the text.

**3. In what Git does not store.** The `.gitignore` file names what Git should not track: logs, databases, each machine’s configuration. The two searches above do not look there. This one does:

```sh
git grep -n --untracked --no-exclude-standard "tlr_"
```

`--untracked` adds the files Git does not track, and `--no-exclude-standard`, the ones it ignores too.

## A worked case

A fictional case. A toy library lends board games. Its repository is private and three people can read it. It uses a map service whose keys start with `mpa_`. The first search gives one result:

```text
sitio/mapa.js:4:const CLAVE = "mpa_…";
```

The second gives three commits. One added `sitio/mapa.js`. The other two changed `prestamos.py`, where there is no key today. The third adds nothing.

1. **How many keys are there?** Not known yet. `git show` with the numbers of the two `prestamos.py` commits shows what happened: one added another key, a different one, and the other took it out.
2. **Who could have seen the one in `mapa.js`?** Anyone who has opened the map page. The repository being private does not protect it.
3. **Who could have seen the one in `prestamos.py`?** The three people, and anyone who may have been able to read one of their copies.
4. **And if the third search gives nothing?** There are no more on this machine. The server where the site runs has its own log, and nobody has searched there.

> **Source:** that the data remains in a repository’s clones and copies, adapted from “About sensitive data exposure” in [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), by GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary and our own examples. What each option does, from the pages for [git log](https://git-scm.com/docs/git-log), [git grep](https://git-scm.com/docs/git-grep) and [gitignore](https://git-scm.com/docs/gitignore), by the Git project; linked only. The cases are our own.
