---
title: "QR Code for Wedding Location: Google Maps Link Free"
h1: "How to Make a QR Code for a Wedding or Event Location"
description: "Make a free QR code for your wedding or event venue from a Google Maps link. Guests scan it and get directions. Tested sizes, print tips and common mistakes."
date: "2027-01-02"
tool: "qr-code-generator"
tools: ["jpg-to-pdf", "resize-image", "png-to-jpg", "crop-image"]
faqs:
  - q: "How do I make a QR code for a Google Maps location?"
    a: "Open the venue in Google Maps and copy its share link, or make a link from its latitude and longitude. Paste it in the Website tab of QR Code Generator, pick 2048 px for print and click Download PNG."
  - q: "Will the wedding location QR code expire?"
    a: "No. ZentaPDF makes static QR codes, so the link is stored inside the code itself. It keeps working for as long as the Google Maps link works, with no sign-up or renewal."
  - q: "Can guests without Google Maps use the QR code?"
    a: "Yes. Google says a Maps URL opens in the Google Maps app if it is installed, and in the phone's browser if it is not. Guests still see the pin and can ask for directions."
  - q: "Can I add the QR code to a wedding card or WhatsApp invite?"
    a: "Yes. Download the PNG and place it on your card design, or send it on WhatsApp with the invite. For digital invites, also paste the plain link, because it is hard to scan a code on the same phone you are reading it on."
---

To make a QR code for a wedding or event location, copy the venue's **Google Maps link**, paste it into the **Website** tab of **[QR Code Generator](/qr-code-generator/)**, choose a size and click **Download PNG**. When guests scan the code, Google Maps opens with the venue pin and they can tap for directions. It is free, needs no sign-up and the code never expires.

## Which link to put in the QR code

Any of these three works. We scanned all of them.

| Link type | Example | When to use it |
|---|---|---|
| Google Maps share link | `https://maps.app.goo.gl/...` | The venue is listed on Google Maps |
| Pin from coordinates | `https://www.google.com/maps/search/?api=1&query=18.9220%2C72.8347` | A farmhouse, lawn or home that is not listed, or the listed pin is wrong |
| Directions link | `https://www.google.com/maps/dir/?api=1&destination=18.9220%2C72.8347` | You want guests to go straight to the route |

The last two follow Google's official **Maps URLs** format. Google's developer page says **api=1** must be in the link, the comma between latitude and longitude is written as `%2C`, and the link opens in the Google Maps app on Android and iPhone if the app is installed, or in a browser if it is not.

## Step 1: get the venue link

**If the venue is on Google Maps:**

1. Open Google Maps and search for the venue by name.
2. Check it is the right place. Many halls and lawns have similar names, so match the address and photos.
3. Tap **Share** and copy the link.

**If the venue is not listed, or the pin is at the wrong gate:**

1. In Google Maps, touch and hold the exact spot, such as the main entrance, to drop a pin.
2. Copy the two numbers shown, like 18.9220, 72.8347. The first is latitude and the second is longitude.
3. Put them at the end of this link, with `%2C` in place of the comma: `https://www.google.com/maps/search/?api=1&query=18.9220%2C72.8347`

Open the link on your own phone before you go further. It should drop the pin exactly at the gate you want.

## Step 2: make the QR code

![QR Code Generator with a Google Maps location link in the Website tab](/guides/img/qr-code-for-wedding-location.webp)

1. Open **[QR Code Generator](/qr-code-generator/)**. The **Website** tab is already selected.
2. Delete the sample address in **Website address** and paste your venue link. The QR code updates at once.
3. Under **Size**, pick **2048 px (print)** for cards and banners, or **1024 px** for WhatsApp.
4. Leave **Error correction** on **Medium** unless you add a logo.
5. If you like, change the **Colour** to match your card. Keep it dark on a light background.
6. Click **Download PNG**. Click **SVG** instead if your printer asks for a vector file.

## Our test: which link scans best when small

We made a 1024 px code for each type of link, read it with a QR reader program, and then shrank each picture to act like a small print.

| Link | Length | Medium: grid size | Medium: still read at | Highest: still read at |
|---|---|---|---|---|
| Share link (maps.app.goo.gl) | 41 characters | 29 x 29 squares | 60 px | 60 px |
| Pin from coordinates | 65 characters | 33 x 33 squares | 80 px | 100 px |
| Directions link | 68 characters | 37 x 37 squares | 60 px | 100 px |

All codes were read correctly at full size. The short share link made the simplest pattern and survived the smallest size. With **Highest** error correction, the longer links made a denser code that failed at 80 px. So keep Medium unless you add a logo, and use the short link when you have one.

## Print size and placement

| Where | Size to choose | Tip |
|---|---|---|
| Printed wedding card | 2048 px or SVG | Leave a plain white border around the code |
| Welcome board or standee | SVG | Put it at chest height so people can scan easily |
| WhatsApp or Instagram invite | 1024 px | Also paste the plain link in the message |
| Save the date on email | 1024 px | Add the link as text under the image |

Under the code, print one line such as "Scan for venue location" with the venue name and area. It tells guests what the code does and helps those who cannot scan.

## Common mistakes and fixes

| Mistake | What happens | Fix |
|---|---|---|
| Copying the wrong branch of a hotel or hall | Guests reach another place | Check the address and photos before copying |
| Pin on the back gate or parking lot | Guests go round the building | Drop the pin at the main entrance |
| Light gold code on cream paper | Phones cannot read it | Use a dark colour on a light background |
| Code printed too small or on a fold | Scan fails | Test a printed copy before printing all cards |
| Only the QR code in a WhatsApp invite | Hard to scan on the same phone | Send the link as text too |

## Test before you print

Scan the downloaded code with two phones, one Android and one iPhone, using the normal camera. Then print one test card at the real size and scan that too, before you print all the cards.

To put the code on an A4 page with other details, use [JPG to PDF](/jpg-to-pdf/), which also takes PNG files. If you also want guests to join the venue Wi-Fi or fill an RSVP form, see [how to make a QR code for a Google Form or Wi-Fi](/guides/how-to-make-qr-code-for-google-form-or-wifi/). For a contact card of the family or event manager, see our [vCard QR code](/guides/vcard-qr-code/) guide.
