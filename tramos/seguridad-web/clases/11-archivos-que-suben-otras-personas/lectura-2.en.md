---
original: 54f7d2d80b49
---
# What it says it is and what it is

## Three clues about the type

The shop decided to accept PNG and JPEG photos, and quotes as PDF. A file arrives. Is it one of those? There are three clues:

| Clue | Example | Who writes it | What it shows |
| --- | --- | --- | --- |
| The extension in the name | `.png` | Whoever uploads | What it’s called |
| The declared type | `image/png` | Whoever uploads | What it says it is |
| The first bytes | `89 50 4E 47…` | Whoever uploads, in the content | How it really starts |

Many formats always start the same way. Those bytes are called the **signature**, or *magic bytes*:

- PNG: `89 50 4E 47 0D 0A 1A 0A`. In Python, `b"\x89PNG\r\n\x1a\n"`.
- JPEG: `FF D8 FF`. In Python, `b"\xff\xd8\xff"`.
- PDF: the text `%PDF-`.

The `b` before the quotes means these are bytes and not letters, and `\x89` is one byte written in hexadecimal.

A text called `notas.png` meets the first clue and can meet the second. It doesn’t meet the third: it starts with letters.

## The rule: a list, and two clues that match

```python
PERMITIDOS = {
    ".png": ("image/png", b"\x89PNG\r\n\x1a\n"),
    ".pdf": ("application/pdf", b"%PDF-"),
}
```

`PERMITIDOS` means “allowed”. The file gets in if its extension **is on the list** and its content **starts with the signature of that extension**. Everything else is rejected. It’s a list of what’s allowed: a format nobody thought of stays out.

Two details:

- Many cameras write `IMG_0001.JPG`. The extension is converted to lowercase before looking it up. Otherwise, a legitimate photo gets rejected.
- What’s noted in the database is the type **from the list**. The declared one isn’t used to decide. You can look at it to point out a mistake.

## How much gets in

An allowed file can also be a problem because of its size, or because of how many there are.

- **Maximum per request.** In Flask, `MAX_CONTENT_LENGTH` cuts off the request that goes over and answers 413 (*Content Too Large*).
- **Quota per account.** A hundred small files each pass the maximum and together fill the disk. You add up what each account has already uploaded, in files and in bytes. If there were a single quota for the whole shop, whoever fills it would leave everyone else without room.

## The order matters

1. Are they signed in, and is the repair theirs?
2. Does the request fit within the maximum?
3. Is the type allowed?
4. Is there quota left?
5. Only now, save.

Permission goes first. In Flask, the file is only read when the program uses `request.files`: if you stop before that, you read nothing from someone who couldn’t upload. And saving goes last. If you save earlier, a “no” leaves the file on the disk anyway.

That’s why a rejection test looks at **two** things: the response code, and that nothing has appeared on the disk.

## To complete

The list has `.png`, `.jpg` and `.pdf`. The first row is solved. Complete the others, and say which part of the rule decides:

| Name | Starts with | Does it get in? What decides? |
| --- | --- | --- |
| `frente.png` | `<!doctype` | No. The extension is there; the signature doesn’t match |
| `frente.png.html` | the PNG signature | … |
| `hoja.pdf` | the PNG signature | … |
| `IMG_0001.JPG` | the JPEG signature | … |

> **Source:** allowing by list, not trusting the declared type, looking at the signature and setting limits, from “File Upload Protection” in [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), by the OWASP Cheat Sheets Series Team. The quota per person, in bytes and in files, from requirement 5.2.4 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x14-V5-File-Handling.md), by OWASP. Both, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). The signatures, from the tables in the [MIME Sniffing Standard](https://mimesniff.spec.whatwg.org/), by WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summarized in our own words. `MAX_CONTENT_LENGTH`, from [Uploading Files](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/), by Flask, which is only linked. The code is our own.
