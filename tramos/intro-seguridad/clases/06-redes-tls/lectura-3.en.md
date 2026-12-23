---
original: b9ac648a2513
---
# The limit of the channel (8 min)

**Decision:** accept or reject a promise of confidentiality made to a specific person.

TLS stands for Transport Layer Security. Think of a well-configured TLS 1.3 session, with the server's identity verified for the expected name, no exposed keys and both machines healthy. Once the channel is established, application data travel encrypted: someone who only watches the path does not get the text by reading those bytes. There is also integrity protection: a modification of the protected data is detected instead of being accepted as valid. That does not ensure the message arrives. A cut is still a cut.

On the Web, HTTPS uses that protection for HTTP communication, the exchange of requests and responses. If the browser asks for a page, the requested path and the fields of a form sent over that channel go inside. In our TCP model, the IP addresses and the ports remain visible. Someone spying on the network can usually also see the name of the site. A TLS extension, Encrypted Client Hello ([RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html)), can hide it if both the browser and the site use it; do not assume it is on. In the EFF example, if you go to “https://ssd.eff.org/en/module/what-encryption”, that person sees only “https://ssd.eff.org”. The timing of the transmissions and their sizes can also leave clues. The length of a protected record is not a direct measure of the text: it can include, among other things, padding. Do not assume that an address alone identifies a page.

At the endpoint where TLS terminates, the program can receive the original data. If it then forwards them, that other stretch has to be studied. If it stores them, you need to find out how it stores them. And verifying the server's identity does not assess the honesty of the business, nor does it identify the person sitting in front of the browser.

> **Sources:** Electronic Frontier Foundation, [What Should I Know About Encryption?](https://ssd.eff.org/module/what-should-i-know-about-encryption), original English edition; the class card links its official Spanish translation, [¿Qué debo saber sobre el cifrado?](https://ssd.eff.org/es/module/%C2%BFqu%C3%A9-es-el-cifrado), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Summary of the section on transport, with its example of what an eavesdropper sees, and our own example. E. Rescorla, [RFC 9846, §§1, 5.4 and F.3](https://www.rfc-editor.org/rfc/rfc9846.html), [IETF Trust](https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/), link only to contrast guarantees and sizes, not reproduced.

## Individual ruling

Fictional case. A cooperative offers to receive sketches through its portal. The browser verifies the intake server and establishes TLS up to it. The server makes thumbnails and passes them to another machine. An author agrees to let the intake process the drawing, but demands that nobody on either of the two networks can see it in transit. The provider attaches the proof of the first connection.

Without going back to the text, spend four minutes issuing a ruling on the complete requirement. Hand in a drawing, a decision and an observation that would force you to revise it.

## Takeaways

- Name the observer before saying that something can be seen.
- Tell the bytes of the payload apart from what you infer from timing and size.
- Pin down the verified connection before extending a guarantee to another place.
