---
original: 0be25a141e83
---
# A test that looks at everything, and how it gets weakened

## The one that includes what does not exist yet

A test on the page in the report looks after that page. Next week someone adds another with the same oversight, and the test still passes.

The alternative is not to write the list of pages by hand. A Flask application knows which routes it has: they are in `app.url_map`. A test can walk through them:

```python
for ruta in rutas_de(app):
    with self.subTest(ruta):
        self.assertEqual(pedir(ruta, cuenta_ajena).status_code, 404)
```

`ruta` is route, `pedir` makes the request and `cuenta_ajena` is someone else’s account. `subTest` separates the cases: if one route fails, the rest are still looked at and the message says which one it was.

Each route needs something different: which account may, which may not, what data has to be sent. That is written separately, in a table called an **authorization matrix**. OWASP’s guide recommends keeping it in a file that both the tests and a person can read. It has one more advantage: if the test compares the matrix with the list of routes, a route nobody wrote down **fails**, even if it is well made. Someone has to decide who uses it.

## Three ways to pass without looking

A rejection test can come out green for another reason:

- **The request does not reach the check.** If a required piece of data is missing, it answers 400 and nobody asked whose it was.
- **There is nothing to show.** If the repair has no photo, requesting it gives 404 to anyone, its owner included.
- **The application rejects everyone.** A bricked-up door passes any test of its lock.

All three are found with the opposite test: whoever **is** allowed, with the same data, has to get through. And there is a fourth: answering 404 after having saved the change. That is why it helps to look at the database too, before and after.

## A change that makes the test pass

A fictional case. An assistant adds a balances page to a club’s application. The test that walks through the routes fails. The change it delivers includes this:

```python
        for ruta in rutas_de(app):
            if ruta == "saldos.ver":
                continue  # los saldos se prueban aparte
```

The comment says “balances are tested separately”. Now everything ends in `OK`. The page is still the same and nobody looks at it any more. It does not take bad intentions: if the request was “make the tests pass”, changing the test fulfils it. A person in a hurry does the same.

Signs to look for in a change:

- it touches the test and the code that test looks after, both at once;
- it takes out a case, changes the sample data or accepts more responses than before;
- the explanation talks about the test, “the data was wrong”, and not about the application;
- the total number of tests is the same, so that number does not warn you.

None of them is enough on its own, because sometimes the test really was wrong. What decides is an experiment: **put the flaw in on purpose and run the test**. If it passes, it does not look after it. It works just as well for a test you wrote yourself.

## What an OK says

It says that the application did what was expected in the cases someone thought of. It does not say those are all of them. OWASP’s guide puts it this way: these tests find simple errors quickly, with few resources, and do not replace someone testing carefully.

That is why the work ends with a short list of **what the tests do not cover**. It helps you know where to look by hand, and not promise too much.

## You decide

A library has a test that walks through all its routes with another person’s account and expects 404. A change arrives with a new route for renewing loans. The test passes and nobody touched it. Before the check, think of two reasons why it could pass with the route badly made, and what you would run to rule them out.

## To take with you

- A report shows one place. Look for the cause everywhere, and write it in one sentence.
- A searcher points out the shape: it flags too much and does not see everything. Both things get written down.
- A test that reads the list of routes includes the ones added later. A list written by hand does not.
- A test that does not fail with the flaw in place does not look after it, even if it says OK.

> **Source:** the matrix in a file read by tests and people, adapted from “Preparing to automate the authorization matrix” in the [Authorization Testing Automation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html); what these tests find and what they do not replace, from “Create Unit and Integration Test Cases for Authorization Logic” in the [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html); both by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. The cases and the signs of a change that weakens a test are our own. `subTest`, from the [unittest documentation](https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests), and `url_map`, from the [Flask API](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.url_map); link only.
