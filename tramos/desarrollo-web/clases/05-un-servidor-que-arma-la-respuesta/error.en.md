---
original: 4662260a75ec
---
# The application’s guide

Fictional case. Iara made the repairs application, the same one as in the practice, and leaves this guide for whoever comes next. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which request you’d make and what you expect to see. For the correct ones, write what supports them.

> **Guide to the repairs application**
>
> 1. The 404 for `/arreglos/99` is decided by our function, after searching the list; the one for `/arreglo` is decided by Flask, because no route has that form.
> 2. `/arreglos/siete` gives 404 without our function running.
> 3. `POST /arreglos/7` gives 404, even though repair 7 exists, because we only wrote the route for `GET`.
> 4. The pages of the three repairs come from a single template.
> 5. If the function doesn’t find the repair and returns only a page that says “That repair isn’t here”, Flask answers 404.
> 6. In the HTML of repair 12, `&lt;b&gt;` arrives, and in `datos.py` the title still says `<b>`.
> 7. If you can read the `<b>` signs on the page of repair 12, it’s because the template didn’t escape the title.
> 8. After changing `app.py` you have to close the server and start it again, because we use it without debug mode.
> 9. The virtual environment separates this application’s packages from those of others, but it doesn’t limit which files the program can read.

Whoever receives the application will follow this guide to the letter: whatever you don’t correct, they’ll do.
