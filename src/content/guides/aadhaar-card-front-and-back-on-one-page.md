---
title: "Aadhaar Card Front and Back on One Page: Free PDF"
h1: "How to Put Aadhaar Card Front and Back on One Page (PDF)"
description: "Put both sides of your Aadhaar card on one A4 page for free. Crop two phone photos, make a PDF, then place them side by side at real card size for printing."
date: "2026-12-30"
tool: "pages-per-sheet"
tools: ["crop-image", "jpg-to-pdf", "unlock-pdf", "pdf-to-jpg"]
faqs:
  - q: "How do I put the front and back of my Aadhaar card on one page?"
    a: "Crop a photo of each side with Crop Image, join the two photos with JPG to PDF, then open that PDF in Pages per Sheet and choose 2 or 8. Click Create PDF and download one A4 page with both sides."
  - q: "How do I print the Aadhaar card at its real size?"
    a: "In Pages per Sheet, choose 8, set Margin to 17 mm and keep Space between at 5 mm. In our test each side came out about 85.4 x 54.1 mm on A4. Print at Actual size or 100%, not Fit to page."
  - q: "Can I do this on my phone?"
    a: "Yes. All three tools work in Chrome on Android and Safari on iPhone. The files are made in your browser and are not uploaded to our server."
  - q: "Will a bank or office accept this page?"
    a: "Each bank, college or office sets its own rules for ID copies. Ask them if a printout of both sides on one page is fine and whether you need to self attest it."
---

Many forms, banks and offices ask for an Aadhaar copy with **both sides on one page**. You can make that page yourself from two phone photos, for free, using three ZentaPDF tools.

> **Short answer:** crop a photo of each side in **[Crop Image](/crop-image/)**, join them with **[JPG to PDF](/jpg-to-pdf/)**, then open the PDF in **[Pages per Sheet](/pages-per-sheet/)**, choose **2** (big) or **8** (card size) and click **Create PDF**.

## What you need

- A clear photo of the **front** and the **back** of your Aadhaar card. Put the card on a dark table, in good light, and take the photo from straight above so the edges are not slanted.
- A phone or computer with Chrome, Edge, Firefox or Safari.

Have the e-Aadhaar PDF and not the card? See the section on e-Aadhaar further down.

## Step 1: Crop each photo to the card

1. Open **[Crop Image](/crop-image/)** and click **Choose image**. Pick the photo of the front.
2. Keep the shape on **Free**. Drag the box so it covers only the card, and drag the corner to resize it. You can also type exact pixel values in **Left**, **Top**, **Width** and **Height**.
3. Click **Crop image**, then **Download image**. The file is saved with -cropped in the name, for example front-cropped.jpg.
4. Click **New image** and do the same for the back.

In our test, a 1600 x 1200 photo cropped to the card gave a 1100 x 694 pixel image of about 50 KB for each side. Crop tight, because any table left around the card gets printed too. Our guide on [cropping an image](/guides/how-to-crop-image/) has more tips.

## Step 2: Join the two photos into a PDF

1. Open **[JPG to PDF](/jpg-to-pdf/)** and click **Choose images**. Select both cropped photos.
2. Check the order: the front should be first. Use the up and down arrows to fix it.
3. Set **Page size** to **Same as image** and **Margin** to **None**. This gives a PDF where each page is just the card.
4. Click **Convert to PDF**. You will see "Done! 2 images converted to PDF."
5. Click **Download PDF**. With two images the file is saved as **images.pdf**.

## Step 3: Put both sides on one A4 page

![Pages per Sheet with 8 per sheet and a 17 mm margin, showing the front and back of a sample ID card side by side on one A4 page](/guides/img/aadhaar-card-front-and-back-on-one-page.webp)

1. Open **[Pages per Sheet](/pages-per-sheet/)** and choose the images.pdf file.
2. Under **Pages per sheet**, click **2** for large cards one above the other, or **8** for card size side by side. The preview on the right shows the first sheet.
3. Keep **Paper** on **A4** and **Thin border around each page** ticked. The border gives you a line to cut along.
4. For real card size, move **Margin** to **17 mm** and leave **Space between** at **5 mm**.
5. Click **Create PDF**, then **Download PDF**. The file is saved as images-pages-per-sheet.pdf.

## Which layout to choose

We ran a sample card (photo cropped to 1100 x 694 pixels) through each option and measured the A4 result.

| Pages per sheet | Margin | Where the two sides go | Size of each side on A4 | Good for |
|---|---|---|---|---|
| 2 | 8 mm (default) | One above the other, full width | About 194 x 122 mm | Uploading, easy to read |
| 8 | 8 mm (default) | Side by side in the top row | About 94.5 x 59.6 mm | Printing, a little bigger than the card |
| 8 | 17 mm | Side by side in the top row | About 85.4 x 54.1 mm | Printing at card size |

An Aadhaar PVC card is about the size of an ATM card, and the standard ATM card size (called ID-1) is 85.6 x 54 mm. So print the last row if you want a copy the size of the real card. The rest of the A4 sheet stays blank.

## Printing it at the right size

- In the print window, choose **Actual size** or **Scale 100%**. **Fit to page** or **Shrink** will make the cards smaller.
- Choose **A4** as the paper size in the printer settings too.
- After the first print, check one side with a ruler. It should be close to 8.5 cm wide.
- For a black and white copy, run the file through [Grayscale PDF](/pdf-to-grayscale/) first.

## If you have the e-Aadhaar PDF

The e-Aadhaar you download from UIDAI is locked, and the card part is near the bottom of the page.

1. Open the file in **[Unlock PDF](/unlock-pdf/)** with the password. If you are not sure what it is, see our [Aadhaar PDF password guide](/guides/aadhaar-card-pdf-password/).
2. Turn the page into an image with **[PDF to JPG](/pdf-to-jpg/)**.
3. Open that image in **Crop Image** twice: once to crop the front, once for the back.
4. Then follow Steps 2 and 3 above.

## Common mistakes and fixes

| Problem | Fix |
|---|---|
| Back side comes first | In JPG to PDF, move the front to the top with the arrows before converting |
| Table or fingers show around the card | Crop again, closer to the card edges |
| Cards print too small | Print at Actual size or 100%, not Fit to page |
| Text is blurry | Take a new photo in daylight, without flash glare, and hold the phone steady |
| Cards are huge on the page | You chose 2 per sheet. Use 8 per sheet for card size |
| Portal says file too large | Run the final PDF through [Compress PDF](/compress-pdf/) |

Your Aadhaar shows your number, address and photo. Share the page only where it is asked for. For more ways to fit pages on one sheet, see [how to print multiple pages on one sheet](/guides/how-to-print-multiple-pages-on-one-sheet/).
