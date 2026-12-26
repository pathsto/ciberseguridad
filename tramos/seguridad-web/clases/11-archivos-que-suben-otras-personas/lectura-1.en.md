---
original: 0f7a0426bec5
---
# The name is data too

## Three pieces of data, written by whoever uploads

Fictional case. A repair shop has a web application. Each client follows their own repairs and can add files to them: a photo of the fault or a quote as a PDF. Alma and Bruno are two invented clients, and they’re the ones in the practice.

When Alma uploads a photo, the request carries a part like this:

```text
Content-Disposition: form-data; name="archivo"; filename="radio.png"
Content-Type: image/png

(the bytes of the photo)
```

There’s a **name**, a **type** and some **content**. The browser usually fills them in, but they’re sent by the computer of whoever uploads. Someone who builds the request with a program writes whatever they want in all three.

This reading is about the name. The next one is about the type and the content.

## A worked case

The application saves like this:

```python
guardado = "publica/fotos/" + archivo.filename
lugar(guardado).write_bytes(contenido)
```

`guardado` is where it’s saved, `contenido` is the content, and `lugar` (place) gives the full path inside the application’s folder. `publica/` also holds the page’s own images, such as the logo. A photo arrives with the name `../logo.png`.

1. **What came from outside?** The name. In a path, `..` means “the folder above”.
2. **Where does it land?** `publica/fotos/../logo.png` is `publica/logo.png`.
3. **What happens?** The shop’s logo is replaced, and everyone who visits the page sees it. This is called **path traversal**: leaving the intended folder by means of the name.
4. **Where’s the cause?** In the fact that a name sent by someone else decides **where on the disk** the file is written.

The same cause has a version with no bad intentions. Alma uploads `pantalla.png`. Then Bruno uploads another one, with the same name. The second overwrites the first, and Alma opens the repair and sees Bruno’s photo.

## The fix: the server chooses

```python
guardado = "archivos/" + secrets.token_hex(16)
```

`secrets.token_hex(16)` builds a text out of 16 random bytes. Each file has its own, and nobody outside chooses it. The database notes which repair it belongs to and what name it was given. The original name can be kept as one more piece of text, to display it; it no longer decides anything.

The folder changed too. `publica/` is delivered to anyone, without signing in. If the photo stays there, whoever has the address `/publico/fotos/radio.png` opens it and no permission rule ever runs. In `archivos/`, the only way in is the route that asks whose it is.

## When the name has to go into the path

Sometimes it can’t be avoided: for example, a program that opens a template the person chooses by name. Then you check **the final path**, not the text that arrived:

1. join the folder and the name;
2. resolve the path: remove the `..` and follow the links on the disk;
3. check that the result is still inside the folder;
4. open **that** path, the one you checked.

Two shortcuts fail:

- **Removing `../` from the text.** The name `....//logo.png`, after removing `../` once, becomes `../logo.png`.
- **Comparing the first letters.** `fotos-viejas` starts with the same letters as `fotos` and is a different folder. You have to compare the parts of the path. In Python, `os.path.commonpath` does it.

Before the check, cover the text and say from memory which two things the fix changes and what each one solves.

> **Source:** having the application generate the name, and storing outside what’s public, from “Filename Safety” and “File Storage Location” in [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html). The steps and the two shortcuts, from “Validate the Resolved Path” in [Path Traversal Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html). Both are by the OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summarized in our own words; the guide adds an earlier step, decoding the text just once, which Flask has already done in these examples. The shape of a request with files, from [Content-Disposition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.en). The case and the code are our own.
