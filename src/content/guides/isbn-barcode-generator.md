---
title: "ISBN Barcode Generator: Make a Book Barcode Free"
h1: "ISBN Barcode Generator: How to Make a Barcode for Your Book"
description: "Turn your ISBN into a book barcode for free. Type the 13 digits without hyphens, choose EAN-13, and download a PNG or SVG for the back cover."
date: "2026-12-25"
tool: "barcode-generator"
tools: ["qr-code-generator", "svg-to-png", "resize-image", "images-to-pdf"]
faqs:
  - q: "How do I make a barcode for my ISBN for free?"
    a: "Open Barcode Generator on ZentaPDF, choose EAN-13 (retail products), type your 13 digit ISBN without hyphens or spaces in the Value box and click Download SVG or Download PNG."
  - q: "Do I get a barcode from the ISBN agency in India?"
    a: "The official pages and the self publisher guide from the Raja Rammohun Roy National Agency for ISBN do not mention giving out a barcode image. You get the ISBN number, and you make the barcode from it yourself or ask your printer or designer to."
  - q: "Why does the tool say my ISBN is not valid?"
    a: "The EAN-13 option accepts digits only. Remove the hyphens and spaces. If you typed all 13 digits, the last one must be the correct check digit, so check for a typing mistake or type only the first 12 digits."
  - q: "Can I use an old 10 digit ISBN?"
    a: "A book barcode always uses the 13 digit form, which starts with 978. If you only have an old 10 digit ISBN, use the 13 digit form instead, which your publisher or the ISBN agency can confirm."
---

A book barcode is just your ISBN drawn as an **EAN-13** barcode. To make one, open **[Barcode Generator](/barcode-generator/)**, choose **EAN-13 (retail products)**, type your 13 digit ISBN **without hyphens** in the Value box and click **Download SVG** or **Download PNG**. It is free and needs no sign up.

> **Short answer:** ISBN 978-93-12345-67-2 goes in as **9789312345672**. Barcode type EAN-13. Use the SVG file for the printed cover.

## How an ISBN becomes a barcode

Since 2007 every ISBN has 13 digits and five parts. The barcode on the back of a book is the same 13 digits in EAN-13 form, which the book trade calls "Bookland EAN". The Indian ISBN agency's own website says the ISBN is machine readable as a 13 digit "Book land EAN Bar Code".

Here is the example ISBN we use in this guide, split into its parts:

| Part | In our example | What it means |
|---|---|---|
| Prefix | 978 | Marks the number as a book (979 is the newer prefix) |
| Registration group | 93 | Country or language area. India uses 81 and 93 |
| Registrant | 12345 | The publisher or self publishing author |
| Publication | 67 | This one title and format |
| Check digit | 2 | Worked out from the first 12 digits |

The hyphens only make the number easier to read. The barcode itself has no hyphens, so the tool needs the plain digits.

## Where to get an ISBN in India

In India, ISBNs are given out by the **Raja Rammohun Roy National Agency for ISBN**, under the Department of Higher Education, Ministry of Education. Applications are made online at **isbn.gov.in**. Its guide for self published authors lists these phases: registration, login, ISBN request, adding books, ISBN issue and uploading the final title verso (copyright) page.

A few rules from that guide that matter for barcodes:

- A paperback, a hardcover, an EPUB and a PDF of the same book each need **their own ISBN**, so each printed format needs its own barcode.
- A reprint does not need a new ISBN, but a **new edition** does.
- Once an ISBN is given, it cannot be changed.

Fees, documents and steps can change, so check the official portal before you apply.

## How to make your ISBN barcode

![Barcode Generator with EAN-13 selected and the ISBN 978931234567 typed, showing the barcode with check digit 2](/guides/img/isbn-barcode-generator.webp)

1. Open **[Barcode Generator](/barcode-generator/)**.
2. Under **Barcode type**, choose **EAN-13 (retail products)**.
3. Clear the sample value and type your ISBN in the **Value** box, digits only. You can type all 13 digits, or the first 12 and let the tool add the check digit.
4. Keep **Bar height** on Normal and **Bar width** on Normal, and keep the colour black.
5. Keep **Show text** ticked so the digits print under the bars.
6. Click **Download SVG** for the cover file. Click **Download PNG** if your design app does not take SVG.

## Our test: what the tool accepts

We typed the same ISBN in different ways:

| What we typed | Result |
|---|---|
| 978-93-12345-67-2 | Error: "Use digits only (12 or 13 digits)" |
| 978 93 12345 67 2 (with spaces) | Same error |
| 978931234567 (12 digits) | Barcode made, check digit 2 added |
| 9789312345672 | Barcode made |
| 9789312345671 (wrong last digit) | Error, because 1 is not the right check digit |

So if the full ISBN gives an error, a digit is most likely mistyped. Check it against the number the agency gave you.

With Normal height and width, the PNG came out at **714 x 432 pixels** and the file was named barcode-978931234567.png. The SVG is a vector file, so it stays sharp at any size.

## What this tool does not add

Printed books often have two extras that this tool does not make:

- **"ISBN 978-..." text above the bars.** The US Book Industry Study Group says the ISBN should also be printed in readable form, at 9 point or larger, above the barcode. Add this line yourself as normal text in your cover design.
- **A 5 digit add-on on the right.** In the US book trade this small extra barcode carries the price, and 90000 means no price is coded. It is a US practice. If your printer or a distributor asks for it, get the full barcode from them.

## Printing tips

| Do | Avoid |
|---|---|
| Black or dark blue bars on a white background | Light coloured bars, or a dark or patterned background behind the code |
| Leave clear space on both sides of the bars | Cutting the bars short to save space |
| Use the SVG file at full size | Stretching a small PNG, which blurs the edges |
| Test the printed proof with a scanner app | Sending the cover to print without a scan test |

The BISG also gives a standard size for book barcodes. Ask your printer what size they want, because cover templates differ. Our guide on [making barcodes for products](/guides/how-to-make-barcode-for-products/) has more general tips on Code 128 and EAN-13 labels.

## Common mistakes

- **Using the 10 digit ISBN.** The barcode needs the 13 digit form starting with 978.
- **One barcode for all formats.** The paperback and hardcover have different ISBNs, so they need different barcodes.
- **Using EAN-13 numbers from GS1 for a book.** A book barcode comes from your ISBN, not from a product barcode number.
- **Low quality PNG.** If your designer only takes images, use the PNG at its full size, or turn the SVG into a large image with [SVG to PNG](/svg-to-png/).

Want readers to reach your author page or store link from the cover? Make a separate code with the [QR Code Generator](/qr-code-generator/), and see [how to make a QR code for Instagram](/guides/how-to-make-qr-code-for-instagram/) for an example.
