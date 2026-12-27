---
original: 02fcb1551eea
---
# One name that moves and one that doesn't (7 min)

An image can be named in two ways. They are written alike and promise different things.

## The digest

A **digest** is a name calculated from the content. You pass the bytes to a hash function, SHA-256, and the same bytes always give the same result. If one byte changes, another result comes out. In OCI it is written like this: `sha256:` and 64 letters and numbers.

In an image, each piece names the next one by its digest:

**index → manifest → config and layers**

So the manifest's digest is enough to name the whole image. If a layer changes, its digest changes. The manifest that names it has to say something else, and its digest changes too.

## The tag

A **tag** is the part of `web:5` that comes after the colon. Whoever publishes chooses it, and can **move** it: today `web:5` leads to one manifest and tomorrow to another. It doesn't take bad intentions. It is the normal way of publishing a fix under the same name.

| Name | What it promises | When to use it |
| --- | --- | --- |
| `web:5` | Whatever has that name today | To follow the fixes that are published |
| `web@sha256:…` | That content and no other | To know that what runs is what was reviewed |

Pinning the digest has a cost: if `web:5` is fixed tomorrow, you stay on the old one until you change the digest.

## How far the check goes

**Fictional case.** A loom shop downloads an image and calculates the digests again.

1. **One layer gives something different from what the manifest says.** Those bytes aren't the ones the manifest names. It may be a cut-off download, a failing disk or someone who changed it: the number doesn't say which. In all three cases, it isn't used.
2. **They all give the same.** The pieces are the ones **that** manifest names. What is missing is whether that manifest is the one you expected. Whoever changes a layer and then rewrites the digests, the manifest and the index leaves everything matching.

What solves the second case is having the digest **from somewhere else**: written down when it was reviewed, or received through a channel you trust. Then the calculation compares against something that whoever changed the image couldn't touch.

Nor does it say whether the content is good. An image with a key inside has perfect digests.

## A case to complete

The same shop reviewed `pedidos:2` on Monday and wrote down its digest. On Friday it downloads it again.

| What it finds on Friday | What it can say |
| --- | --- |
| The same tag and the same digest | … because … |
| The same tag and another digest | … because … |

Complete both on your sheet before going on.

To compare: in the first, that it is the same image it reviewed, because the digest names the content. In the second, that the tag now leads to other content and that the shop hasn't reviewed that image. It doesn't know yet whether it is a fix or a problem.

> **Sources:** what a digest is, how it is checked and that it has to be received through a secure channel, adapted from “Digests” in [Content Descriptors](https://github.com/opencontainers/image-spec/blob/v1.1.1/descriptor.md), by the Open Container Initiative, version 1.1.1, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: translation, summary and our own examples. That a tag can be moved, and what is gained and lost by pinning a digest, from “Pin base image versions” in [Building best practices](https://docs.docker.com/build/building/best-practices/), by Docker, linked only and in our own words. The loom shop is invented.
