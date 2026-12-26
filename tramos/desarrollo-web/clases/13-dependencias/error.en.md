---
original: 2cbc1510e5d6
---
# The dependency guide

Fictional case. Selva finished updating the repairs application, as in the practice: seven packages pinned and with hashes, Flask 3.1.3, Werkzeug 3.1.9 and the form limit in `app.py`. Selva leaves this guide for whoever comes next. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do and what you expect to see. For the correct ones, write what supports them.

> **Guide to the repairs application’s dependencies**
>
> 1. With `Flask==3.1.2` as the only line, the Werkzeug version was left unpinned.
> 2. With the seven versions pinned and no hashes, pip trusted the file the index gave it.
> 3. If one package has no hash, pip installs the others and says which one was left out.
> 4. MarkupSafe can have several hashes: it has one file for each system and Python version.
> 5. A matching hash says the file is the one we wrote down, not that it’s free of flaws.
> 6. Running `pip install` in an environment that’s already installed checks the hashes again.
> 7. The Flask 3.1.3 line about `session` doesn’t change our pages: we don’t use it.
> 8. From Werkzeug 3.1.8 to 3.1.9 only the last digit changes: the application answers the same.
> 9. If we undo the update’s commit, the environment keeps the new versions until someone installs again.

Whoever receives the application will follow this guide to the letter: whatever you don’t correct, they’ll do.
