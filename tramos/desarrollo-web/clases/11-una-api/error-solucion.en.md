---
original: 24a175940b8a
---
# Solution: the guide for whoever uses the API

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. `fetch` doesn’t jump to the `catch` with a 403.** A response arrived, and for `fetch` that’s enough: it carries on to the next line. **Evidence:** in part 5, the button as it came said “Listo.” (done) with a 415. **Minimal test:** press the button without a session, with a `catch` that writes “error” and without looking at `ok`: that text doesn’t appear. **What was needed:** separating “an error arrived” from “nothing arrived”. In Python, with `urllib`, the sentence would be true: `urlopen` stops with `HTTPError`.

**6. What reaches the API didn’t go through the page.** **Evidence:** the agent sends its JSON without opening the form. **Minimal test:** case 8, with the empty title: if the API doesn’t check, it gives 201 and a repair with no title gets stored. **What was needed:** asking where the request comes in. What’s shared is the function that checks, not the result of having checked something else.

**8. `test_contrato` compares only codes.** **Evidence:** in part 6, with `titulo` changed to `nombre`, the 18 cases kept passing and the agent stopped. **Minimal test:** repeat that change and run `test_contrato`. **What was needed:** looking at what the test compares, not at how many pass. The fields are checked by the test you wrote in `test_api`.

## The correct ones that look like them

- **1** is correct. 401 is “I don’t know who you are”; 403, “I know who you are and your account can’t”.
- **3** is correct: `pedir_arreglo` answers the same in both cases, including the text. It’s case 5.
- **4** is correct: they’re case 10 and one like case 8, with another field.
- **5** is correct, and it resembles 2 because it’s also about `fetch`. The address belongs to the same application, and that’s why the cookie goes on its own.
- **7** is correct: `limpiar` takes three fields and ignores the rest, and the table sets `nuevo`. The example test shows it.
- **9** is correct: the table has the hash. If someone sends the hash as a token, the API computes the hash of that, which is a different one, and answers 401.

Shortcuts don’t work: of the two that talk about the button, only one is wrong; the two that talk about 401, 403 and 404 are fine, and the wrong ones aren’t the longest.

> **Source:** that `fetch` doesn’t fail with an error code, from “Checking response status”, in [Using the Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch#checking_response_status), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); `HTTPError`, from [urllib.error](https://docs.python.org/3/library/urllib.error.html), which is only linked. The case is our own.
