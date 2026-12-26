---
original: a8536e8e261d
---
# Solution: notes from whoever closed the report

The wrong ones are **4**, **7** and **9**.

## The three wrong ones

**4. The searcher never looked at `exportar`.** Its rule is about functions with a `numero` parameter, and `exportar` has none: it reads the numbers from the address, after the `?`. Its not appearing does not say it is fine. **Evidence:** the rule in the case and the definition `def exportar():`. **Minimal test:** put the flaw back in `exportar` and run the searcher. The output is the same. **What it took to notice:** separating “it looked at it and it is fine” from “it did not look at it”.

**7. That 404 is no longer about the permission.** Without a photo, `mostrar` answers 404 to anyone. The test with someone else’s account would pass even with the check deleted. **Evidence:** `mostrar` answers 404 when the repair has no photo. **Minimal test:** take `buscar_permitida` out of `mostrar`, without uploading the photo, and run the test with someone else’s account: it still passes. Or request the photo as Ana, without uploading it first: she gets 404 too. **What it took:** asking what someone who is allowed would receive.

**9. A deleted test does not fail: it does not run.** The command runs the ones it finds. With one fewer, it ends in `OK` all the same, and only the number in `Ran` changes. **Evidence:** note 8 shows the same limit: what no test looks at does not show in the result. **Minimal test:** delete one and run the command. **What it took:** remembering that the test looks after the code, and the test is looked after by whoever reviews the change. That is why a change that touches the tests is read carefully.

## The right ones that look like them

- **1** is also an accepted false alarm, and there someone read the function and wrote the reason.
- **2** is right: they are two paths. One makes the request; the other reads the code.
- **3** is right: the response code is put together at the end, and by then the repair is already cancelled. The searcher does not see it, because the call is there.
- **5** is right: the comparison asks someone to decide who uses each route. It is a bit of a nuisance, and that is what it is for.
- **6** is right, and it is a limit well noted. The matrix tests an account with the same role; for that route there is none. A customer getting 403 needs another test.
- **8** is right: the five flaws had other causes.
