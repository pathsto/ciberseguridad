---
original: 529e39aec7e8
---
# When the two lists don’t match

You have two ways of seeing the requests, and each one looks from one side:

- The **Network panel** in the browser’s **developer tools**: what the page needed and where it got it from.
- The **server’s log**: which requests reached it.

If you compare them with what you predicted from reading the HTML, they almost never match completely. There are four common reasons.

## 1. Nobody wrote it: the browser asks for it

These are the two lines that were missing from the library’s log:

```text
127.0.0.1 - - [23/Dec/2026 21:42:40] code 404, message File not found
127.0.0.1 - - [23/Dec/2026 21:42:40] "GET /favicon.ico HTTP/1.1" 404 -
```

Both are about the same request: this server adds a line explaining each error. `favicon.ico` is the small picture on the tab. If the HTML doesn’t say which one to use, the browser may try that name. The 404 breaks nothing: the page simply has no picture of its own.

It’s a permission, not an obligation. Your browser may not ask for it, or may ask only once.

## 2. It’s written, but in another file

A style sheet can name a background image, with `url("fondo.png")`. The browser finds out when it reads the style sheet, not when it reads the HTML. A script can also ask for things while it runs. To predict every request you have to read those files too.

## 3. It already had it stored

The browser keeps copies of what it receives, in its **cache**. The next time it needs that file it can do one of two things:

- **Ask whether it has changed.** It sends the request with the date of its copy. If the file is still the same, the server answers **304** (*Not Modified*), without the content, and the browser uses what it had.
- **Use the copy without asking.** In that case there’s no request, and nothing appears in the log.

When does it ask? The server can say so with a header, `Cache-Control`. If it says nothing, the browser estimates: a file that hasn’t changed for a year probably won’t change tomorrow either, so it uses the copy for a while. One that changed a minute ago is checked again soon.

A rule comes out of this: **a file not being in the log doesn’t prove that the page doesn’t use it.** And another: seeing something on the screen doesn’t prove that the server still has it.

## 4. It was requested and wasn’t there

If the HTML names `foto.jpg` and the file is called something else, the request goes out all the same and a 404 comes back. Each request has its own response: the other files arrive, and the page is shown without that part. In place of the image, the browser can show the `alt` text, which is there for that.

That’s why “the page works” and “the page doesn’t work” say little. What’s useful is which request failed, with which code and what depended on it.

## To complete

Fictional case: a greengrocer’s page. The first row is solved. Complete the others with one of the four reasons and with what you’d look at to confirm it.

| What’s observed | Reason | How it’s confirmed |
| --- | --- | --- |
| The log has a `GET /papel.png` that isn’t in the HTML | It’s written in another file | Look for `papel.png` in the style sheet and in the scripts |
| The logo is showing, and the log has no request for the logo | … | … |
| Where the photo of the fruit should be, it says “Crates of fruit” | … | … |
| There’s a `GET /favicon.ico` and no file names it | … | … |

> **Source:** the `/favicon.ico` request, from [“Link type "icon"”](https://html.spec.whatwg.org/multipage/links.html#rel-icon), in the WHATWG HTML standard, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): it says the browser *may* ask for it. The cache, the 304 and the estimate based on age, adapted from “Heuristic caching” and “Validation”, in [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). The panel, from [What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools), and the `alt` text, from [`<img>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img), also by MDN and under the same licence. Changes in all of them: summary and examples of our own. The two log lines are from this class’s lab.
