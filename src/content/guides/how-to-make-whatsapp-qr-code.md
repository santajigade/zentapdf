---
title: "WhatsApp QR Code: Make a Free Click to Chat Code"
h1: "How to Make a WhatsApp QR Code for Your Number or Shop"
description: "Make a free WhatsApp QR code that opens a chat with your number, with a ready message if you want. Print it for your shop. No app, no sign up, no expiry."
date: "2026-12-19"
tool: "qr-code-generator"
tools: ["png-to-jpg", "jpg-to-pdf", "reduce-image-size-in-kb", "barcode-generator"]
faqs:
  - q: "Do I need to save the customer's number first?"
    a: "No. Anyone who scans the code gets a chat with your number open in WhatsApp. They do not have to save you as a contact first, and you get their message like any other chat."
  - q: "Why does my WhatsApp QR code open the wrong number?"
    a: "Usually the country code is missing or there is a 0 in front. For an Indian number, type 91 and then the 10 digit mobile number, like 91 98765 43210. The tool removes spaces, dashes and the + sign for you."
  - q: "Will the code expire?"
    a: "Not the one from ZentaPDF. It is a static wa.me link stored inside the code, so it keeps working as long as the number is on WhatsApp."
  - q: "Can I change the ready message later?"
    a: "The message is part of the code, so a printed code cannot be changed. Make a new code with the new message. Customers can always edit the message before they press send."
---

To make a WhatsApp QR code, open the **WhatsApp** tab of **[QR Code Generator](/qr-code-generator/)**, type your number with the country code (91 for India), add a ready message if you like and click **Download PNG**. When someone scans it, WhatsApp opens a chat with your number. It is free, needs no sign up and never expires.

## How a WhatsApp QR code works

WhatsApp has a feature called click to chat. A link in the form **https://wa.me/number** opens a chat with that number, and WhatsApp's help page says the number must be the full phone number in international format, without zeros, brackets or dashes. You can also add a message that is typed in for the customer, using **?text=** after the number.

ZentaPDF builds this link for you and turns it into a QR code. The customer scans it with the phone camera, WhatsApp opens, and the chat with your number is ready. They only have to press send.

## WhatsApp's own QR code or a click to chat QR code

WhatsApp also has a QR code inside the app. In **Settings**, tap the small QR code icon next to your name to see it. When another WhatsApp user scans it, they can add you as a contact. The two codes are good for different jobs.

| What you need | WhatsApp app QR code | ZentaPDF click to chat QR code |
|---|---|---|
| Share your number with one friend | Easy, it is right in Settings | Works too |
| Print on a shop counter, menu or bill | Possible with a screenshot | Made for this: PNG up to 2048 px or SVG |
| Ready message, like "I want the price list" | No | Yes |
| Your own colours and logo | No | Yes |
| Login needed | You must be in the app | No sign up |

WhatsApp moves its menus around from time to time, and the WhatsApp Business app has its own options, so check WhatsApp's Help Center if you cannot find the in-app code.

## Make your WhatsApp QR code

![QR Code Generator on the WhatsApp tab with an Indian number, a ready message and a shop logo](/guides/img/how-to-make-whatsapp-qr-code.webp)

1. Open **[QR Code Generator](/qr-code-generator/)** and click the **WhatsApp** tab.
2. In **WhatsApp number with country code**, type 91 and your 10 digit mobile number, like 91 98765 43210.
3. Optional: in **Pre-filled message**, type the message the customer should start with.
4. Pick the **Colour** and **Background** if you want. Keep the code dark and the background light.
5. Choose the **Size**: **1024 px** for screens, **2048 px (print)** for printing.
6. Optional: under **Logo in centre**, choose your shop logo. **Error correction** switches to **Highest** by itself.
7. Click **Download PNG**. The file is saved as qr-code-whatsapp.png. Without a logo you can also download an **SVG** for printing.
8. Scan the file with a different phone and check that the chat opens with your number.

## Our test: how the number is read

We typed the same number in four ways and read each downloaded code with a QR reader program to see the exact link inside.

| What we typed | Link inside the code | Result |
|---|---|---|
| 91 98765 43210 | wa.me/919876543210 | Correct |
| +91-98765-43210 | wa.me/919876543210 | Correct, the + and dashes are removed |
| 98765 43210 | wa.me/9876543210 | Wrong, no country code |
| 098765 43210 | wa.me/09876543210 | Wrong, starts with 0 and has no country code |

So spaces, dashes and the + sign do not matter, but the 91 does. Without it WhatsApp cannot know the number is Indian, and the chat will not open with you.

## Keep the ready message short

The message is stored inside the code, so a longer message makes a busier code. Here is what we got at Medium error correction, all at 1024 px:

| Ready message | QR grid | PNG size |
|---|---|---|
| None | 25 x 25 | 26 KB |
| Hi, I want to know the price | 37 x 37 | 27 KB |
| Hello Sharma Electronics, please send me the price list of LED bulbs and fans. | 49 x 49 | 29 KB |

The tool turns spaces and commas into codes like %20 and %2C, which is why even a short message adds length. A busy code has smaller dots and needs a bigger print to scan easily. With a logo added, the longest message became a 61 x 61 code, because the logo switches on Highest error correction. It still scanned fine at 1024 px, but for a small sticker, keep the message to a few words.

## Where to use it

- Shop counter or billing desk: "Scan to order on WhatsApp".
- Menu card, pamphlet or visiting card: print the SVG or the 2048 px PNG.
- Delivery bags and product labels: a ready message like "Repeat my last order" saves the customer typing.
- A PDF catalogue: add the PNG with **[JPG to PDF](/jpg-to-pdf/)**, which takes PNG files too.

## Common mistakes and fixes

| Mistake | What happens | Fix |
|---|---|---|
| Country code missing | Chat opens with the wrong number or not at all | Type 91 before the mobile number |
| 0 in front of the number | Same problem | Remove the 0 and add 91 |
| Number not on WhatsApp | WhatsApp shows an error instead of a chat | Use the number your WhatsApp account is on |
| Very long ready message | Code gets crowded and is hard to scan when small | Keep it to a few words |
| Light code on a light background | Phones cannot read it | Dark code on a light background |

Need the code as a JPG or under a size limit? Use **[PNG to JPG](/png-to-jpg/)** or **[Reduce Image Size in KB](/reduce-image-size-in-kb/)**. The same tool makes other codes too, see [how to make a QR code for Instagram](/guides/how-to-make-qr-code-for-instagram/) and [how to make a QR code for a Google Form or Wi-Fi](/guides/how-to-make-qr-code-for-google-form-or-wifi/).
