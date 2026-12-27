---
original: a0cc2418047e
---
# A rule for receiving

## What a signature adds

With a hash you have to trust the place where you read it. A **digital signature** changes that. Whoever publishes has two keys: with the **private** one, which they do not show, they sign the manifest; with the **public** one, anyone checks the signature.

If the check comes out fine, it says two things: someone who has that private key signed, and what was signed has not changed since then. And it leaves a question: does that public key belong to who you think? If it came in the same folder as the model, you are back where you started. You also get it through another route.

## What none of these controls says

The clock club (fictional case) did everything right. The file is safetensors, the manifest matches the one on the page and the signature is valid. Does the model work?

You do not know. The author may have trained it with mislabelled recordings, or with clocks of another kind. She published that model, and that is the one that arrived. The OpenSSF signing specification says it clearly: a signature does not guarantee a model's quality, and a properly signed one can give wrong results.

| Question | What answers it |
| --- | --- |
| Does loading it run something? | The format and the list of instructions |
| Is it the one that was published? | The manifest, and its hash through another route or a signature |
| Does it behave well? | Testing it with your own cases |

The first two are answered **before** loading it. The third, afterwards.

## The exact version

The author corrects and publishes again: 3.1, 3.2, 3.3. All three are authentic. If the club's program loads “the latest”, one day it will use a model nobody tested, without anyone having touched anything.

That is why you write down **the exact version and the hash of its manifest**. If the new one suits you later, it comes in as if it were another model: it is controlled and tested again.

## An intake rule

An intake rule is useful if another person can follow it and reach the same decision. It answers:

1. which model is requested, from whom and which exact version;
2. where the hash comes from, or the key for the signature;
3. what is checked, and that all of it goes before loading;
4. which format is accepted;
5. what is done if something does not match;
6. what remains unknown.

Point 5 is decided beforehand, calmly. If something does not match, you do not load it. It may be a cut-off download: you download it again and compare once more. If it is still the same, you ask whoever published it.

## Now you decide

No help. Version 3.3 reaches the club:

- `modelo.safetensors`, `sonidos.txt` and `leer.py`, all three in the manifest;
- everything matches the manifest, and its hash is the one the page shows for the 3.3;
- the club tested the 3.2 with 40 recordings of its own, and has not tested the 3.3.

Someone writes: “It is authentic and runs nothing. Let's replace the 3.2 this very day”. Write down what is proven, what is not, and what you would do first. You will compare it in the check.

## To take with you

- Loading a pickle is running its instructions. You look at it with `pickletools`, without loading it.
- Safetensors stores numbers and not instructions. It says nothing about the other files in the folder or whether the numbers are good.
- A manifest shows what changed, what is missing and what is extra. If it came in the same folder, its hash is compared with one obtained through another route, or a signature is verified.
- You accept an exact version. And its being the published one does not say that it behaves well.

> **Sources:** what a signature checks and what it does not, in “What is Model Signing?” and “What Model Signing is NOT” in the [OpenSSF Model Signing specification](https://github.com/ossf/model-signing-spec), by the OpenSSF. Link only; told in our own words. That a signature proves integrity and origin, not that the model is safe, is also in [LLM04:2026 Supply Chain](https://genai.owasp.org/llm2026/llm042026-supply-chain/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: translation, summary and our own examples. The rule and the case are our own.
