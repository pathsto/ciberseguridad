---
original: cff331abe653
---
# Returning someone else’s file

To compare with your table from reading 2: `frente.png.html` doesn’t get in, because the extension is the last one, `.html`. Neither does `hoja.pdf`: the extension is there, and the signature belongs to another format. `IMG_0001.JPG` gets in, if the extension is converted to lowercase.

## Two ideas you’ll need

- **Whose it is.** Signing in with your account doesn’t give you permission over every item. Each time one is looked up, the server checks that it belongs to the account kept in the session.
- **Someone else’s text that runs.** If a page on the site carries code written by another person, it runs in the browser of whoever opens it, with that page’s permissions. It’s called *cross-site scripting*, or XSS.

A file brings the two together. If someone uploads an HTML page and the shop returns it as `text/html`, the browser opens it as a page **of the shop’s**, and its script runs there.

## Four decisions when returning

**1. Whose is it?** The file belongs to a repair, and the repair to an account. It’s checked on every request. The private folder doesn’t replace this: the route can read that folder, and it would give the file to whoever asks.

**2. With what type?** The one the server decided when it received the file. The browser uses `Content-Type` to know what to do. If the type declared by the uploader travels there, that person decides how it opens.

**3. Can it guess?** Sometimes a browser looks at the content and assumes another type. This header stops it:

```text
X-Content-Type-Options: nosniff
```

It tells the browser to respect the type it received. It works if that type is right. It doesn’t correct a wrong one: it orders the browser to respect it.

**4. Is it displayed or downloaded?**

```text
Content-Disposition: attachment; filename="archivo-8.pdf"
```

With `attachment`, the browser downloads the file instead of displaying it as part of the site. The shop displays only the allowed photos, and everything else is downloaded. The fact that something can be **accepted** doesn’t mean it needs to be **displayed**.

## What’s still unsolved

A real photo can carry something else stuck on behind it. It starts with the signature, looks fine and passes every rule in this class. The signature says how the file **starts**. It says nothing about the rest.

So after these fixes, what can you claim? That the file doesn’t choose its place on the disk, that it doesn’t reach another account through this route and that the browser doesn’t open it as a page. You can’t claim that it’s safe. Whoever downloads the PDF opens it with another program, and there that program is in charge.

There are more layers to lower that risk, and none is enough on its own:

- opening the photo and writing it out again with an image program, which also has to be up to date and have limits, because it works with other people’s data;
- running an antivirus;
- serving the files from another machine, separate from the application.

What got in **before** doesn’t fix itself either. The old files are still in the usual folder, with the type declared by whoever uploaded them.

## To decide without help

Fictional case. A seed library lets people upload photos of plants and fact sheets in `.txt`. It checks whose each file is, and sends the type from its list and `nosniff`. The fact sheets are displayed in the browser. Someone proposes accepting `.html` as well, “because the fact sheets would look nicer and we already have `nosniff`”.

Before the check, write down what `nosniff` would do with those fact sheets, what would run in the browser of whoever opens them, and what change would allow accepting them without displaying them as part of the site.

## To take with you

- The name, the type and the content are sent by whoever uploads. The place, the name on the disk and the type in the response are chosen by the server.
- What’s on the list gets in: the extension and the first bytes have to match.
- A “no” is checked in the response and on the disk.
- When returning: whose it is, the server’s type, `nosniff`, and a download for anything that isn’t an allowed photo.
- The signature shows how a file starts, not that it’s safe.

> **Source:** what `nosniff` does, from [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options), and what `attachment` does, from [Content-Disposition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition), both by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.en). That the signature isn’t enough on its own, and the other layers, from “File Signature Validation”, “File Content Validation” and “File Storage Location” in [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), by the OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summarized in our own words. The cases are our own.
