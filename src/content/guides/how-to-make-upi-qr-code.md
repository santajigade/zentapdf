---
title: "UPI QR Code Generator: Make a Payment QR Code Free"
h1: "How to Make a UPI QR Code for Your Shop or Yourself"
description: "Make a UPI QR code free from your own UPI ID, with or without a fixed amount. Copy the format, add your name, test it with Re 1 and print it for your shop."
date: "2026-12-21"
tool: "qr-code-generator"
tools: ["png-to-jpg", "jpg-to-pdf", "barcode-generator", "resize-image"]
faqs:
  - q: "Is it safe to share my UPI QR code?"
    a: "The code holds only what you typed, which is your UPI ID, your name and maybe an amount. People can use it to pay you. Never share your UPI PIN, and remember that NPCI says the PIN is not required for receiving money."
  - q: "Can I make a UPI QR code with a fixed amount?"
    a: "Yes. Add &am=250 to the link for Rs 250. If you leave the amount out, the customer types it in the UPI app."
  - q: "Will my UPI QR code expire?"
    a: "The code itself does not expire, because the details are stored inside the picture. It stops being useful if you close or change that UPI ID, so make a new one when that happens."
  - q: "Do I need a business account to accept UPI payments with a QR code?"
    a: "Not for receiving money from friends or family. For a shop, ask your bank or UPI app for a merchant QR code, as the rules, limits and charges for business payments are different and can change."
---

To make a UPI QR code, open **[QR Code Generator](/qr-code-generator/)**, click **Text** and type **upi://pay?pa=YOUR-UPI-ID&pn=YOUR%20NAME&cu=INR** with your own details. Click **Download PNG**, scan it with another phone and send Re 1 to check it. It is free, needs no sign up, and the money goes straight to the bank account linked to your UPI ID.

## First check your UPI app

Your UPI app already has a QR code for you. In Google Pay, tap your profile picture at the top right, then tap the profile picture again to see your personal code. Other UPI apps have something similar. If that is all you need, use it.

Making your own code helps when you want something the app's code does not give you.

| What you need | Code from your UPI app | Code you make yourself | Merchant code from a bank or business app |
|---|---|---|---|
| Receive money from friends | Yes | Yes | Not needed |
| Fixed amount and note inside | Depends on the app | Yes | Ask the provider |
| Your own colours and logo | Usually no | Yes | Usually no |
| SVG file for sharp printing | Usually no | Yes | Ask the provider |
| Regular shop payments | Better to use a merchant code | Better to use a merchant code | Yes |

## The UPI QR code format

A UPI QR code is a normal QR code with a payment link inside. The link starts with **upi://pay?** and the details follow, joined with **&**. This format comes from the UPI linking specification published by NPCI, which runs UPI.

| Part | Meaning | Needed? |
|---|---|---|
| pa | UPI ID that gets the money | Yes |
| pn | Name of the person or shop | Yes |
| am | Amount in rupees, like 250 | Optional |
| tn | Short note, like the reason for payment | Optional |
| cu | Currency, always INR | Optional, but add it |

You can copy one of these and change the details:

Customer types the amount:<br><code style="overflow-wrap:anywhere">upi://pay?pa=sharmastores@examplebank&amp;pn=Sharma%20Stores&amp;cu=INR</code>

Fixed amount of Rs 250:<br><code style="overflow-wrap:anywhere">upi://pay?pa=sharmastores@examplebank&amp;pn=Sharma%20Stores&amp;am=250&amp;cu=INR</code>

Fixed amount with a note:<br><code style="overflow-wrap:anywhere">upi://pay?pa=sharmastores@examplebank&amp;pn=Sharma%20Stores&amp;am=250&amp;cu=INR&amp;tn=Tuition%20fee%20January</code>

The UPI ID here is made up, so do not pay it. Write **%20** wherever you want a space.

## Make your UPI QR code

![QR Code Generator on the Text tab with a UPI payment link and the finished QR code](/guides/img/how-to-make-upi-qr-code.webp)

1. Find your UPI ID in your UPI app. In Google Pay, tap your profile picture, choose the bank account and tap **Manage UPI IDs**.
2. Open **[QR Code Generator](/qr-code-generator/)** and click **Text**. Do not use the Website box.
3. Paste one of the links above and put in your own UPI ID and name. The code changes as you type.
4. Keep the **Colour** dark and the **Background** light.
5. Choose **1024 px** for phones or **2048 px (print)** for printing.
6. If you want your logo in the middle, add it under **Logo in centre**.
7. Click **Download PNG**. The file is saved as qr-code-text.png. If you did not add a logo, you can click **SVG** instead for a poster or board.

## Test it before you print

Scan the code with a different phone, using a UPI app. Check that your name and the amount are right, then pay Re 1. If you set a fixed amount, test a copy without the amount first. Then open your bank account or UPI app and see that the money has come.

One wrong letter in the UPI ID can send every payment to someone else, so do not skip this step.

## What we found when we tested the codes

We made each code at 1024 px and read the downloaded picture with a QR reader program. We did not make real payments, since the UPI ID is an example.

| Code | Text read back correctly? | Grid | PNG size |
|---|---|---|---|
| Name only | Yes | 37 x 37 | 26 KB |
| Name and Rs 250 | Yes | 37 x 37 | 26 KB |
| Name, Rs 250 and note | Yes | 41 x 41 | 27 KB |
| Name only, with logo | Yes | 45 x 45 | 32 KB |

A longer note or a logo gives you more and smaller squares. For a small sticker, leave out both. The tool stores exactly what you type and does not check the UPI ID for you.

## Common mistakes and fixes

| Problem | Fix |
|---|---|
| Phone shows text instead of a payment screen | Scan with a UPI app, and check that the link starts with upi://pay? |
| UPI app says the code is not valid | Look for a missing & or a space in the UPI ID |
| Customer cannot change the amount | Remove &am= and the number |
| Payment fails when the QR picture is picked from the gallery | Scan the code directly with the camera |
| Amount typed as Rs 250 or 1,250 | Write only the number, like 250 or 1250 |

Paying from a saved QR picture can have a lower limit than scanning. Kotak Bank's help page, for example, gives Rs 2,000 per transaction. Your bank or app may be different, so check there.

## Stay safe

- NPCI says to scan a QR code only to pay, not to receive money. If a buyer sends you a code to "receive" a payment, do not scan it.
- NPCI also says the UPI PIN is not required for receiving money. If someone asks you to enter it to get paid, stop.
- Do not trust a screenshot of a payment. Check your own bank account or app.
- Look at your printed code now and then, in case someone has stuck another one over it.

If you take payments for a business, get a merchant code from your bank or a UPI business app. Your customers will usually see the shop's name on it. Charges and limits for merchant payments can change, so ask your bank or read NPCI's website for the current ones.

To print a page with the code, use **[JPG to PDF](/jpg-to-pdf/)**, which takes PNG files too. Shops can also put up a code for orders, see [how to make a WhatsApp QR code](/guides/how-to-make-whatsapp-qr-code/), or one for the shop's internet, see [how to make a QR code for a Google Form or Wi-Fi](/guides/how-to-make-qr-code-for-google-form-or-wifi/).
