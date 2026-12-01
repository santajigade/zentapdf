---
title: "Image to Base64: Convert Any Image to Base64 Code"
h1: "How to Convert an Image to Base64 (Data URI, CSS and HTML)"
description: "Convert an image to Base64 for free in your browser. Get a data URI, plain Base64, a CSS rule or an HTML img tag, then copy it or save it as a .txt file."
date: "2026-12-01"
tool: "image-to-base64"
tools: ["compress-image", "resize-image", "convert-image", "favicon-generator"]
faqs:
  - q: "How do I convert an image to Base64?"
    a: "Open Image to Base64 on ZentaPDF, click Choose image, pick Data URI, Base64 only, CSS or HTML, and click Copy to clipboard. For a long result, click Download .txt."
  - q: "Why is the Base64 text bigger than my image?"
    a: "Base64 turns every 3 bytes of the file into 4 text characters, so the text is about 33% bigger than the image. A 30 KB logo gives roughly 40 KB of text."
  - q: "Can I turn Base64 back into an image here?"
    a: "No. This tool only goes one way, from image to Base64. It does not decode Base64 text back into a picture."
  - q: "Is my image uploaded anywhere?"
    a: "No. Your browser reads the file and makes the text, so the image stays on your phone or computer."
---

To convert an image to Base64, open **[Image to Base64](/image-to-base64/)**, click **Choose image**, pick the output you need (**Data URI**, **Base64 only**, **CSS** or **HTML**) and click **Copy to clipboard**. It runs in your browser, it is free, and you do not need to sign up or upload the picture anywhere.

## What is Base64?

Base64 writes a file as plain text using 64 characters: A to Z, a to z, 0 to 9, plus **+** and **/**. The **=** sign is used as padding at the end. Every 3 bytes of the image become 4 characters of text.

Because it is only text, you can paste an image straight into an HTML page, a CSS file, a JSON request or a config file, with no separate image file to host. Developers use it for small icons, logos, email signatures and test data, and some APIs ask for an image as a Base64 string.

The catch is size: the text is about **33% bigger** than the image file, so Base64 suits small images, not big photos.

## The four output types

ZentaPDF gives you the same image in four forms.

| Output | What it looks like | Use it in |
|---|---|---|
| Data URI | `data:image/png;base64,iVBORw0...` | The src of an image, or anywhere that takes a URL |
| Base64 only | `iVBORw0...` (no prefix) | APIs and JSON fields that ask for plain Base64 |
| CSS | `background-image: url("data:image/png;base64,...");` | A stylesheet or a style attribute |
| HTML | `<img src="data:image/png;base64,..." alt="">` | Directly in a web page |

The data URI starts with the image type (for example image/png or image/jpeg), so the browser knows how to show it. If an API asks for "Base64" and rejects your text, it may want **Base64 only**, without the `data:` part.

## How to convert an image to Base64

![Image to Base64 tool showing a PNG logo, the Data URI, Base64 only, CSS and HTML buttons, and the Base64 text box](/guides/img/how-to-convert-image-to-base64.webp)

1. Open **[Image to Base64](/image-to-base64/)** in Chrome, Edge, Firefox or Safari.
2. Click **Choose image**, or drag the picture into the box. JPG, PNG, WebP, GIF, SVG and other formats your browser can open will work. The tool takes one image at a time.
3. The image shows with its name, its file size and the size of the text it makes, for example 30 KB → 40 KB of text.
4. Pick **Data URI**, **Base64 only**, **CSS** or **HTML**. The text box changes straight away.
5. Click **Copy to clipboard**. The button says **Copied!** for a moment.
6. For a long result, click **Download .txt**. The file is named after your image, for example logo-base64.txt.
7. To do another image, click **New image**, or click the **cross** to remove the current one.

If copying does not work in your browser, click inside the text box (it selects all the text) and press Ctrl+C, or Cmd+C on a Mac.

## When to use Base64 images

| Good idea | Better as a normal file |
|---|---|
| Small icons and logos | Photos and banners |
| A tiny image in an email signature or HTML email | Images that many pages use |
| Test data and API requests | Anything over about 100 KB |
| One self contained HTML file | Images you will change often |

A normal image file can be cached by the browser and loaded once for many pages. A Base64 image is part of the page or stylesheet, so it is downloaded again with it and makes that file heavier. If your image is bigger than 100 KB, ZentaPDF shows a tip reminding you that Base64 is best for small images.

Some email apps do not show data URI images, so send yourself a test email before you use one in a signature or newsletter.

## Make the image smaller first

Base64 adds about a third to the size, so shrink the image before you convert it.

1. Resize it to the size you will show it at with **[Resize Image](/resize-image/)**. A 64 pixel icon does not need a 1,000 pixel file.
2. Compress it with **[Compress Image](/compress-image/)**, or use **[Convert Image](/convert-image/)** to change it to WebP or JPG.
3. Then convert it to Base64.

For an exact size in KB, see our guide on [how to reduce image size in KB](/guides/how-to-reduce-image-size-in-kb/). If you are not sure which format to pick, read [JPG vs PNG vs WebP](/guides/jpg-vs-png-vs-webp/). For a website icon, the **[Favicon Generator](/favicon-generator/)** makes ready files.

## Common problems

| Problem | What to do |
|---|---|
| The API says the Base64 is invalid | Switch to Base64 only and paste again, without the data: prefix |
| The image does not show in the page | Check that the whole text was pasted. Use Download .txt for long results |
| The text box says it is too long to show | The text is still complete in the download, so use Download .txt |
| Copy to clipboard fails | Click in the text box and press Ctrl+C |
| Text is far too big | Resize and compress the image first |

Base64 is not encryption. Anyone who has the text can turn it back into the image, so do not treat it as a way to hide a private picture.
