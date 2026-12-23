---
original: 7c5f2979dfd2
---
# Today's page (8 min)

**Fictional case.** El Alero plans to show “You searched for: sandpaper” above the results. This time the word travels to the browser (*navegador*), the program that interprets the page. Its job is not to search the database.

In a page written in HTML there are parts that organize the document and parts you read as text. The search word must appear as ordinary text inside a paragraph. It has no business defining the structure or giving orders to the browser.

A **cross-site scripting** (*secuencias de comandos entre sitios*, XSS) attack can make the browser run unwanted code as part of the page. The harm can fall on whoever reads it, even if someone else supplied the content. Seeing an unexpected sentence does not by itself show that code ran.

**Output encoding** (*codificación de salida*) represents data in a way suited to the place where they are going to be used. For the plain text of our paragraph, a tested routine for HTML text encoding is used when preparing the page. That way the special characters in the value are read as text and not as part of the page's instructions. It is not about hiding words or encrypting them. Do not extend that recipe to links, code or formatted content: the use has changed.

**Decide without a guide.** In another fictional shop, a note written by the buyer appears in the paragraph of a receipt that the buyer's representative reads. The team has already documented how it stores the note and how it decides who may see the receipt. Choose what record is missing to justify that the note will be read as text. Defend it with a drawing and explain what part of the decision would remain open if you were only given a printed receipt.

## Take-aways

- To hand over a private piece of data, the person, the action and the object matter.
- When querying, deciding the operation is one thing and supplying a value is another.
- When displaying, what matters is the place where the browser is going to interpret that value.
- A written rule describes an intention. To state what happened in a case, you need evidence from that case.

**For the check.** Python Software Foundation, [urllib.parse, quote](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.quote), in English (the Spanish section is a translation of it), link only. Compare how the characters of a piece of data are treated when its destination changes.

**Sources.** OWASP Developer Guide, [Encode and Escape Data](https://devguide.owasp.org/en/04-design/02-web-app-checklist/04-encode-escape-data/), §§1–2, original English edition; the class card links its official Spanish translation, [Codificar y Escapar Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/04-encode-escape-data/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). OWASP Top 10 Proactive Controls, © OWASP Foundation 2024, [C3: Validate all Input & Handle Exceptions](https://top10proactive.owasp.org/the-top-10/c3-validate-input-and-handle-exceptions/), “Threats” and “Implementation”, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Summary and adaptation into plain language. Our own cases and instructions.
