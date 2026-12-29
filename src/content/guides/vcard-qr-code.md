---
title: "vCard QR Code: Free Contact QR for Your Visiting Card"
h1: "How to Make a vCard QR Code for Your Visiting Card"
description: "Make a free vCard QR code that saves your name, phone, email and address on a phone in one scan. Copy the ready format, test it and print it on your card."
date: "2026-12-29"
tool: "qr-code-generator"
tools: ["jpg-to-pdf", "resize-image", "png-to-jpg", "barcode-generator"]
faqs:
  - q: "What is a vCard QR code?"
    a: "It is a QR code that holds a contact card: your name, phone number, email, company and address. When someone scans it, the phone offers to save you as a new contact, so they do not have to type anything."
  - q: "Can I change the details after printing?"
    a: "No. A free static code keeps the details inside the picture, so a printed code cannot be edited. If your number or job changes, make a new code. The good side is that it never expires and needs no account."
  - q: "Which vCard version should I use?"
    a: "Use VERSION:3.0. Most QR guides use it, and Linkly calls it the version that iPhone and Android import most reliably."
  - q: "Will the logo stop the vCard QR code from working?"
    a: "In our test a full contact card with a logo still read correctly, but the code grew from 61 x 61 to 81 x 81 squares. On a small visiting card, a code without a logo is easier to scan."
---

A vCard QR code saves your contact details on someone's phone in one scan. To make one free, open **[QR Code Generator](/qr-code-generator/)**, click **Text**, paste the vCard format given below with your own details, and click **Download PNG**. Scan it with two phones before you print your visiting cards.

## What a vCard QR code does

A normal QR code on a card usually opens a website. A vCard QR code carries the whole contact card instead. When it is scanned, the phone shows your name and number and offers to add you to Contacts. QRStuff says the iPhone Camera app asks to add the contact directly, and Dynamsoft says both iOS and Android offer this. Some older phones may only show the text, so do test it.

| Code on the card | What happens on scan | Needs internet? |
|---|---|---|
| vCard (contact card) | Phone offers to save the contact | No |
| [WhatsApp QR code](/guides/how-to-make-whatsapp-qr-code/) | Opens a chat with you | Yes |
| Website link | Opens your site | Yes |
| Phone (tel:) | Offers to call you, does not save the contact | No |

Our tool has no separate "Contact" tab. The **Text** tab works because a vCard is just text in a fixed format, and phones recognise that format.

## Copy the vCard format

Copy this, change the details and keep each line as it is. The details are made up.

<pre style="white-space:pre-wrap;overflow-wrap:anywhere"><code>BEGIN:VCARD
VERSION:3.0
N:Sharma;Priya
FN:Priya Sharma
ORG:Sharma Interiors
TITLE:Interior Designer
TEL;TYPE=CELL:+919876543210
EMAIL:priya@example.com
URL:https://example.com
ADR;TYPE=WORK:;;12 MG Road;Pune;Maharashtra;411001;India
END:VCARD</code></pre>

| Line | What it holds | Needed? |
|---|---|---|
| BEGIN, END | Start and end of the card | Yes |
| VERSION:3.0 | vCard version | Yes |
| N | Surname, then first name, with ; between | Yes |
| FN | Full name as it should be shown | Yes |
| ORG, TITLE | Company and job title | Optional |
| TEL | Mobile number with +91 | Optional, but add it |
| EMAIL, URL | Email and website | Optional |
| ADR | Address. Leave the first two parts empty (;;), then street, city, state, PIN code, country | Optional |

QRStuff gives VERSION, N and FN as the required lines. Keep only what people really need. QRStuff suggests 6 to 8 fields at most, because every extra line makes the squares smaller.

## Make your vCard QR code

![QR Code Generator on the Text tab with a vCard contact card and the finished QR code](/guides/img/vcard-qr-code.webp)

1. Open **[QR Code Generator](/qr-code-generator/)** and click **Text**.
2. Paste the vCard format above into the **Text** box and change the details to yours. The preview changes as you type.
3. Keep **Colour** dark and **Background** white. Leave **Error correction** on **Medium**.
4. Choose **Size**. Pick **2048 px (print)** for visiting cards, or **1024 px** to share on WhatsApp or email.
5. Add a logo under **Logo in centre** only if the card has room for a bigger code (see the test below).
6. Click **Download PNG**. The file is saved as qr-code-text.png. Without a logo you can click **SVG** instead, which stays sharp at any print size.
7. Give the file to your printer, or put it on your card design.

## What we found when we tested it

We made each code in the tool, downloaded it and read it back with a QR reader program. Every code gave back exactly the text we typed.

| Code | Characters | Grid | PNG size |
|---|---|---|---|
| Name and mobile only | 92 | 41 x 41 | 27 KB |
| Full card (as above), 512 px | 242 | 61 x 61 | 13 KB |
| Full card, 1024 px | 242 | 61 x 61 | 31 KB |
| Full card, 2048 px | 242 | 61 x 61 | 94 KB |
| Full card with logo, 1024 px | 242 | 81 x 81 | 40 KB |

The address and other extra lines took the code from 41 to 61 squares across. A logo switches error correction to **Highest**, and that took it to 81. On a small card, more squares means each square is tinier, so the code gets harder to scan. If the code has to be small, use name, mobile and email only.

## Common mistakes and fixes

| Problem | Fix |
|---|---|
| Phone shows plain text instead of "Add contact" | Check BEGIN:VCARD is the first line and END:VCARD the last, with no spaces before them |
| Name shows wrong way round | In N, the surname comes first: N:Sharma;Priya |
| Number saved without country code | Write +91 before the number, with no spaces |
| Comma or semicolon in a name or company | The vCard standard asks for a backslash before it, like Sharma\, Rao and Co |
| Code hard to scan on the printed card | Remove the logo or the address, print it bigger, or use the SVG |
| Wrong number printed on 500 cards | Scan the printer's proof with two phones before the full order |

## Print and share it

Put the code on the back of the card with some white space around it. QRStuff advises a dark code on a light background. Test the printed proof with an iPhone and an Android phone, then call the saved number once to check it.

You can also send the PNG on WhatsApp or put it in your email signature. To make a printable PDF with the code, use **[JPG to PDF](/jpg-to-pdf/)**, which also takes PNG files. For a shop counter you may want a code that brings reviews, see [how to make a Google review QR code](/guides/how-to-make-google-review-qr-code/).
