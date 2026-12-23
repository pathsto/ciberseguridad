---
original: c35a821460f5
---
# The look, and what a program does not see

## A style sheet

The browser has styles of its own: that is why an `<h1>` comes out large even though nobody asked for it. A **style sheet** changes them. It is another file, with rules like this one:

```css
label {
  display: block;
  font-weight: bold;
}
```

- `label` is the **selector**: it says which elements the rule applies to.
- Between the braces go the declarations: a **property**, a colon, a **value** and a semicolon. `display: block` puts the label on a line of its own. `padding: 0.5rem` leaves space inside a box and `border-bottom: 1px solid #767676` draws a line under it: they are useful, for example, for the cells of a table.

To choose only some elements you add a `class` attribute to them in the HTML, `<td class="arreglo">`, and in CSS you name it with a dot: `.arreglo` (Spanish for repair). The class does not change what the cell is. It is a name for finding it.

This class uses two units. `px` is a pixel. `rem` is the page’s base letter size: if someone makes it larger in their browser, everything measured in `rem` grows with it.

## Making the focus visible

```css
:focus-visible {
  outline: 3px solid #b3261e;
  outline-offset: 2px;
}
```

`:focus-visible` chooses the element that has the focus when it needs to be shown, for example when you arrive with `Tab`. `outline` is a line outside the border.

You often see `outline: none`, because someone thought it was ugly. If no other marker takes its place, whoever uses the keyboard no longer knows where they are.

## Fitting in 320 pixels

320 pixels is a small width, that of a phone. It is also what is left in a 1280 window if the page is enlarged to 400%. If the content is wider than the screen, you have to scroll sideways to read every line. Three things help:

1. **The `viewport`.** Without `<meta name="viewport" content="width=device-width">`, a phone may lay the page out as if it were 980 pixels wide and show it shrunk.
2. **Not fixing widths.** `width: 640px` does not fit in 320. `max-width: 40rem` sets a limit and lets it get narrower.
3. **Words without spaces.** A long code has nowhere to break and pushes the table out. `overflow-wrap: anywhere` allows it to be broken at any letter.

A **media query** applies rules only if a condition is met:

```css
@media (width >= 40rem) {
  th, td {
    padding: 0.5rem 1rem;
  }
}
```

What is inside applies from a width of 40rem, 640 pixels with the usual letter size. It is best to write first what works for the narrow screen and add here what needs room.

## Colour alone is not enough

Painting closed repairs grey helps whoever can tell that grey apart. If it is the only sign, the others never find out, and without the style sheet nobody does. The status goes in writing: “Closed”. Colour goes along with it.

## What a program can count

In Python, the `html.parser` module goes through HTML and gives notice each time it finds a tag. With that you can write a program that counts fields and looks for the `for` of each one. It is fast, it does not get tired and it can be run after every change.

It sees what is **written**. It does not open the page, it does not press `Tab` and it does not know any human language. If an `alt`, the text that stands in for an image, says “photo1”, there is an `alt`. Saying whether it describes the image takes someone to look at it.

That is why “0 failures” means “none of the ones I know how to count”. The manual tests look for the others.

## You decide

Your program says that no field was left without a label. Before the check, think about which mistake there could still be between the labels and the fields, and which of these tests would show it: removing the styles, going through with `Tab`, clicking each label or narrowing to 320.

## To take with you

- You choose the element for what the thing is. The look is changed afterwards, in the style sheet.
- A label names its field if `for` and `id` match, not if they are close.
- If `Tab` does not get there, or you cannot see where it got to, for someone that page does not work.
- A program finds what can be counted. The rest is tested by using the page.

> **Source:** media queries and `viewport`, adapted from [Responsive web design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design); a visible focus, from [`:focus-visible`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:focus-visible); long words, from [`overflow-wrap`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-wrap). All three, by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summary, a different case and our own examples. The 320 pixels and the 400%, from [Understanding Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html), and not depending on colour, from [Understanding Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), by the W3C; link only. What `html.parser` does, from its [documentation](https://docs.python.org/3/library/html.parser.html), by the Python Software Foundation; link only.
