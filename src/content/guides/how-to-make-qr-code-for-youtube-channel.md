---
title: "YouTube QR Code: Make One Free for Your Channel"
h1: "How to Make a QR Code for Your YouTube Channel"
description: "Make a free YouTube QR code for your channel in a minute. Pick the right link, add a subscribe prompt if you want, and download a print-ready PNG or SVG."
date: "2026-12-19"
tool: "qr-code-generator"
tools: ["png-to-jpg", "jpg-to-pdf", "reduce-image-size-in-kb", "barcode-generator"]
faqs:
  - q: "Will my YouTube QR code expire?"
    a: "No. ZentaPDF makes static codes, so your channel link is stored inside the code itself. It keeps working as long as that link opens your channel."
  - q: "Which link should I use, @handle or channel ID?"
    a: "The @handle link is shorter and easier to read on a print. The channel ID link (youtube.com/channel/UC...) does not depend on your handle, so it still works if you change your handle later."
  - q: "Can a QR code make people subscribe straight away?"
    a: "No code can subscribe anyone by itself. Adding ?sub_confirmation=1 to your channel link asks the viewer to confirm a subscription when the link opens in a browser. The YouTube app may open your channel without that prompt."
  - q: "Can I put a YouTube style logo in the middle?"
    a: "The tool lets you add any image as a centre logo and switches to the highest error correction by itself. Your own channel logo is the safer choice, because the YouTube logo is a Google trademark with its own usage rules."
---

To make a QR code for your YouTube channel, copy your channel link (like https://www.youtube.com/@yourhandle), paste it into the **Website** tab of **[QR Code Generator](/qr-code-generator/)** and click **Download PNG**. It is free, needs no sign up and the code never expires. Use the **2048 px (print)** size or **SVG** if the code is going on a poster, visiting card or video end screen.

## Step 1: pick the right channel link

YouTube gives one channel more than one address. All of them open the same channel, but they make different QR codes. These examples come from YouTube's own help page on channel URLs.

| Link type | Example | Good for |
|---|---|---|
| Handle URL | youtube.com/@youtubecreators | Most people. Short and easy to read |
| Channel ID URL | youtube.com/channel/UCUZHFZ9jIKrLroW8LcyJEQQ | Prints you will keep for years, as it does not use your handle |
| Old custom URL | youtube.com/c/YouTubeCreators | Only if you already have one. YouTube no longer lets you set new ones |
| Subscribe link | youtube.com/@youtubecreators?sub_confirmation=1 | Asking viewers to subscribe (see below) |

To find your handle URL, open YouTube Studio and go to **Customization** and then **Basic info**. Your handle URL is shown under **Handle**. On a phone, open your channel in the YouTube app, use its share option and copy the link. If the copied link has extra text after a question mark (like ?si=...), you can delete it. The link still opens your channel and the code gets simpler.

Paste the link into your phone browser once before you make the code, to check that it opens your channel and not someone else's.

## Step 2: make the YouTube QR code

![QR Code Generator with a YouTube channel link, red colour and a play button logo in the centre](/guides/img/how-to-make-qr-code-for-youtube-channel.webp)

1. Open **[QR Code Generator](/qr-code-generator/)**. The **Website** tab is already selected.
2. Delete the sample address in **Website address** and paste your channel link.
3. The preview on the right updates at once.
4. Optional: set the **Colour** of the code and the **Background**. A dark red code on white works well. Keep the code dark and the background light.
5. Choose the **Size**: **1024 px** for screens and WhatsApp, **2048 px (print)** for printing.
6. Optional: under **Logo in centre**, choose your channel logo. **Error correction** switches to **Highest** and stays locked while the logo is on.
7. Click **Download PNG**. Without a logo you can also click **SVG**, which stays sharp at any print size. The SVG button is greyed out while a logo is added.
8. Scan the downloaded file with your phone and check that your channel opens.

## Our test: three links, three sizes

We made codes for YouTube's own Creators channel with the tool and checked every downloaded file with a QR reader program. All of them opened the exact link we typed.

| Link used | QR grid at Medium | PNG 512 px | PNG 1024 px | PNG 2048 px | SVG |
|---|---|---|---|---|---|
| @youtubecreators (40 characters) | 29 x 29 | 8.6 KB | 26 KB | 91 KB | 1.6 KB |
| @youtubecreators?sub_confirmation=1 | 33 x 33 | 9.0 KB | 27 KB | 91 KB | 2.0 KB |
| channel/UCUZHFZ9jIKrLroW8LcyJEQQ | 33 x 33 | 9.0 KB | 27 KB | 91 KB | 2.0 KB |

The handle link gave the simplest code, 29 x 29 squares. The longer links needed 33 x 33. Fewer squares means bigger dots in the same space, so the handle code is a little easier to scan from far away or when printed small.

We also made a dark red (#cc0000) 1024 px code with a play button logo in the middle. It downloaded as qr-code-url.png (32 KB) and scanned without any trouble.

## Want viewers to subscribe? Add ?sub_confirmation=1

If you add **?sub_confirmation=1** to the end of your channel link, YouTube shows a box asking the viewer to confirm a subscription to your channel. People who already subscribe just see your channel as usual.

Example: https://www.youtube.com/@yourhandle?sub_confirmation=1

This works best when the link opens in a web browser. If the viewer's phone opens the link in the YouTube app, the app may simply show your channel without the box. Test it on your own phone and on a friend's phone before printing a big batch.

## Where to use your YouTube QR code

- Shop counter, classroom notice board or coaching centre poster: print the 2048 px PNG or the SVG with a line like "Watch our videos on YouTube".
- Visiting cards and pamphlets: use the SVG, so the code stays sharp when printed small.
- The last frame of a video, a Reel or a WhatsApp status: the 1024 px PNG is enough.
- A PDF brochure or course handout: put the PNG into a PDF with **[JPG to PDF](/jpg-to-pdf/)**, which takes PNG files too.

## Common mistakes and fixes

| Mistake | What happens | Fix |
|---|---|---|
| Link to one video instead of the channel | People land on that video, not your channel page | Copy the link from your channel page, not from a video |
| Handle typed without the @ | The link may not open your channel | Use youtube.com/@yourhandle, with the @ |
| Light code on a light background | Phones cannot read it | Dark code on a light background |
| Code printed too small | Scans fail from a distance | Print bigger and leave a white border around it |
| Handle changed after printing | The printed code may stop opening your channel | Use the channel ID link for long-life prints, or make a new code |

Need the code as a JPG for a form or a site with a size limit? Convert it with **[PNG to JPG](/png-to-jpg/)** or shrink it with **[Reduce Image Size in KB](/reduce-image-size-in-kb/)**. The same tool makes codes for other platforms too, see [how to make a QR code for Instagram](/guides/how-to-make-qr-code-for-instagram/) and [how to make a QR code for a Google Form or Wi-Fi](/guides/how-to-make-qr-code-for-google-form-or-wifi/).
