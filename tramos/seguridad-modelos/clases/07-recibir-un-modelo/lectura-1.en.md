---
original: 80a98577d5d2
---
# Can the file run something?

## A file that is a program

Fictional case. A club looks after tower clocks. Someone sends them a model that listens to a recording and says whether the clock is running slow. It comes in a file, `reloj.pkl`.

The **weights**, the numbers the model settles on during training, have to be saved somehow. **Pickle** is what Python provides for saving almost anything. A pickle file is not a list of numbers: it is a list of **instructions** for building it again. **Loading** it (*unpickling*) means following those instructions, one by one.

Among them there is one that calls a function. Whoever builds the file chooses which. That is why the Python documentation warns that pickle is not secure, and that you should only load what comes from someone you trust.

The consequence is easy to miss: **“I'll load it to see what it has” is already running it**.

## Looking without loading

Python provides another tool, `pickletools`. It reads the instructions and shows them, without following them. The club ran it with `reloj.pkl`:

```text
$ python3 -m pickletools reloj.pkl
    0: \x80 PROTO      4
    2: \x95 FRAME      66
   11: }    EMPTY_DICT
   12: (    MARK
   13: \x8c     SHORT_BINUNICODE 'atraso'
   21: ]        EMPTY_LIST
   22: (        MARK
   23: G            BINFLOAT   0.25
   32: G            BINFLOAT   -1.0
   41: e            APPENDS    (MARK at 22)
   42: \x8c     SHORT_BINUNICODE 'largo'
   49: \x8c     SHORT_BINUNICODE 'builtins'
   59: \x8c     SHORT_BINUNICODE 'len'
   64: \x93     STACK_GLOBAL
   65: \x8c     SHORT_BINUNICODE 'tictac'
   73: \x85     TUPLE1
   74: R        REDUCE
   75: u        SETITEMS   (MARK at 12)
   76: .    STOP
highest protocol among opcodes = 4
```

You do not need to know them all. Each line has its place in the file, a code, a name and, sometimes, a piece of data.

- **`BINFLOAT`** is a number. **`SHORT_BINUNICODE`** is a text. `EMPTY_DICT`, `EMPTY_LIST` and `APPENDS` build dictionaries and lists. Up to line 42, only data is built.
- **`STACK_GLOBAL`** looks for something by its name, outside the file. It uses the two texts above it: the module `builtins`, which is the functions Python already has, and `len`, which counts letters. In older files it is called `GLOBAL`. If the module was not loaded yet, looking it up runs its file. That is why a `STACK_GLOBAL` without a `REDUCE` does not count as “only data” either.
- **`REDUCE`** calls what was brought, with what is in between. Here, `len('tictac')`.

This call is harmless: it gives 6. But the same two instructions can call another function.

## What the list says and what it does not

- A text that says `'print'` is just a text. What matters is whether a `STACK_GLOBAL` that looks it up comes afterwards.
- A call **does not prove** that the file is harmful. Many legitimate files have them. It says that loading it runs something, and that you have to find out what.
- `REDUCE` is not the only one that can call: so can `NEWOBJ`, `BUILD` and other older ones. If a name you do not know shows up, do not count it as “only data”.
- If `pickletools` stops with an error, the file **did not pass** the control. When it is loaded, the instructions before the error may get to run.

## The same numbers, without instructions

**Safetensors** is a format made for saving weights without instructions. It has three parts, always in the same order:

1. eight bytes with the length of the header;
2. the **header**, a text that says what each group of numbers is called, what shape it has and where it starts and ends;
3. the numbers, one after another.

There is no place for a call. That is about **that file**. If a program, `leer.py`, comes in the same folder, that one does run whatever it says when someone runs it.

It says nothing about the numbers either. The format does not check whether they are good.

> **Sources:** the warning, at the beginning of [pickle](https://docs.python.org/3/library/pickle.html), and that a pickle is a program, in “Pickle structure and opcodes” on the same page; that `-m pickletools` does not run the content, in [pickletools](https://docs.python.org/3/library/pickletools.html), by the Python Software Foundation. The parts of the file, in “Format” in the [safetensors README](https://github.com/safetensors/safetensors/blob/main/README.md), by Hugging Face, Apache-2.0. That a broken file can run something before the error is in scenario 6 of [LLM04:2026 Supply Chain](https://genai.owasp.org/llm2026/llm042026-supply-chain/), by OWASP, CC BY-SA 4.0. All told in our own words. The club is invented; the output is real, from a file made for this class, with Python 3.14.
