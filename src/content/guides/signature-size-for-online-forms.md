---
title: "Signature Size for Online Forms: Pixels, KB and Fixes"
h1: "Signature Size for Online Forms: Pixels, KB and How to Fix It"
description: "Signature size for online forms explained: 140 x 60 pixels and 10 to 20 KB in bank notices, why a tiny file fails the minimum, and how to fix it for free."
date: "2027-01-01"
tool: "reduce-image-size-in-kb"
tools: ["crop-image", "compress-image-to-20kb", "resize-image", "heic-to-jpg"]
faqs:
  - q: "What is the signature size for online forms?"
    a: "There is no single size. The bank recruitment notices we read (IPPB and Punjab & Sind Bank) ask for 140 x 60 pixels as the preferred size and a file of 10 to 20 KB in JPG or JPEG. Other exams and portals set their own rules, so always read the notice of your form."
  - q: "Why is my 140 x 60 signature only 4 KB?"
    a: "An image that small holds very little data, so even at high quality it stays tiny. In our test a 140 x 60 signature came out at 4.1 KB. If the form needs at least 10 KB, leave the pixel boxes empty and let the tool pick a bigger size that lands between 10 and 20 KB."
  - q: "Can I sign in capital letters?"
    a: "Not for the bank notices we read. Both say a signature in capital letters will not be accepted, and that the signature must be the applicant's own, done with a black ink pen on white paper."
  - q: "Is my signature uploaded to ZentaPDF?"
    a: "No. Crop Image and Reduce Image Size in KB work inside your browser, so the photo of your signature stays on your phone or computer."
---

Most online forms want your signature as a **small JPG file**, usually with a size in pixels and a limit in KB. The bank recruitment notices we checked ask for **140 x 60 pixels (preferred) and 10 to 20 KB**. To make that file, crop the photo of your signature in **[Crop Image](/crop-image/)**, then set the KB target in **[Reduce Image Size in KB](/reduce-image-size-in-kb/)**. It is free and nothing is uploaded.

> **Every portal sets its own rules.** Exams, banks, universities and government sites all have different limits. Use this guide to make the file, but take the numbers from the official notice of the form you are filling.

## What the official bank notices say

We read two recent official documents: the online application guidelines of **India Post Payments Bank (IPPB)** and the apprentice scanning guidelines of **Punjab & Sind Bank**. Their signature rules match:

| Rule | What the notices say |
|---|---|
| Size in pixels | 140 x 60 pixels (preferred) |
| File size | 10 KB to 20 KB, not more than 20 KB |
| Format | JPG or JPEG |
| Pen and paper | Black ink pen on white paper |
| Capital letters | Signature in capital letters is not accepted |
| Who signs | The applicant only, not any other person |
| Scanning | At least 200 DPI (Punjab & Sind Bank) |

Both also warn that if your signature at the exam or document check does not match the uploaded one, you can be disqualified. So sign the way you normally sign.

Note that the pixel size is only **preferred**, while the KB range is a firm limit. Our test below shows why that matters.

For the photo rules in the same forms, see our guide on [passport size photos for online forms](/guides/passport-size-photo-for-online-forms/).

## Take a good photo of your signature

1. Sign three or four times on plain white A4 paper with a black pen. Pick the best one.
2. Put the paper on a table near a window, in daylight.
3. Hold the phone straight above the paper, so the signature is not slanted.
4. Keep your hand and the phone's shadow off the paper.
5. If your iPhone saves HEIC files, change them with [HEIC to JPG](/heic-to-jpg/) first.

## Step 1: Crop close to the signature

![Reduce Image Size in KB with a cropped signature compressed to about 20 KB](/guides/img/signature-size-for-online-forms.webp)

1. Open **[Crop Image](/crop-image/)** and click **Choose image**.
2. Keep the shape on **Free**. None of the ready shapes (1:1, 4:3, 3:2, 16:9, 9:16) is as wide as 140 x 60.
3. Drag the box over the signature, with a little white space on every side. Use the round handle at the bottom right to change its size.
4. For exact numbers, type them under **Exact position**: Left, Top, Width and Height. A Width about 2.3 times the Height gives the same shape as 140 x 60.
5. Click **Crop image**, then **Download image**.

The file is saved with **-cropped** in the name.

## Step 2: Bring it to the KB limit

1. Open **[Reduce Image Size in KB](/reduce-image-size-in-kb/)** and choose the cropped file.
2. Type **20** in **Target size (KB)**, or click the **20 KB** button.
3. Leave **Width px** and **Height px** empty for now (see the test below).
4. Click **Compress image**. The line next to the file shows the old size, the new size and the pixels.
5. Click **Download image**. The result is always a JPG.

[Compress Image to 20KB](/compress-image-to-20kb/) does the same with the target fixed at 20 KB.

## Our test: why 140 x 60 can be too small

We photographed a signature on white paper (3000 x 4000 pixels, 552 KB), cropped it to 1800 x 772 pixels (99 KB) and tried three settings with a 20 KB target.

| File and settings | Result | Fits 10 to 20 KB? |
|---|---|---|
| Cropped file, Width 140, Height 60 | 140 x 60, **4.1 KB** | No, under 10 KB |
| Whole photo, not cropped, Width 140, Height 60 | 140 x 60, **2.9 KB**, signature small in the middle | No |
| Cropped file, pixel boxes empty | 900 x 386, **19.5 KB** | Yes |

What the test showed:

- A 140 x 60 image is so small that it came out at about 4 KB even at the highest quality. The tool cannot add KB, so it will not reach a 10 KB minimum at that size.
- With the pixel boxes empty, the tool kept the shape and made the picture smaller only until it fitted under 20 KB. That gave 900 x 386 pixels, the same shape as 140 x 60, at 19.5 KB.
- Skipping the crop wasted the space. When you type both width and height, the tool cuts from the centre to fill that shape, so a lot of paper stayed around a tiny signature.

So if the notice says 140 x 60 is only preferred, a file in the right KB range and the right shape is the safer choice. If your form says the pixel size is a must, type it, and check the KB it shows.

## Signature size in cm

At 200 DPI, 140 x 60 pixels is about 1.8 x 0.8 cm (pixels = cm / 2.54 x DPI). If a form gives both cm and pixels, follow the pixels.

## Common mistakes and fixes

| Problem | Fix |
|---|---|
| File is under the minimum KB | Leave width and height empty, or type a bigger pixel size |
| File is over 20 KB | Lower the target, for example 18 KB, and try again |
| Signature looks faint | Sign again with a darker black pen and take the photo in daylight |
| Grey or yellow background | Retake near a window; lamp light makes paper look yellow |
| Ends of the signature cut off | Crop first with space on all sides, then compress |
| Signed in capital letters | Sign again in your normal running signature |

## On a phone

Both tools work in Chrome on Android and Safari on iPhone. Tap **Choose image** and pick the photo from your gallery. Files download to **Downloads** on Android and the **Files** app on iPhone.

For more about KB targets for photos and signatures, read [how to reduce image size in KB](/guides/how-to-reduce-image-size-in-kb/).
