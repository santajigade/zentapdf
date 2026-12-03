---
title: "Extract Pages from PDF: Save Only the Pages You Need"
h1: "How to Extract Pages from a PDF and Save Them as a New File"
description: "Extract pages from a PDF for free. Click the pages or type ranges like 2-3, 6, then download a new PDF with only those pages. Works on phone and PC."
date: "2026-12-03"
tool: "extract-pages"
tools: ["split-pdf", "remove-pages", "reorder-pdf-pages", "merge-pdf"]
faqs:
  - q: "How do I extract only some pages from a PDF?"
    a: "Open Extract Pages on ZentaPDF and choose your PDF. Click the pages you want, or type them like 2-3, 6 and click Select. Then click Extract pages and Download PDF."
  - q: "Can I change the order of the extracted pages?"
    a: "No. The pages are saved in the same order as in the original file, even if you type 6 before 2. Use Reorder Pages on the new PDF if you need a different order."
  - q: "Will the text and quality stay the same?"
    a: "Yes. The pages are copied as they are, not turned into images. Text stays selectable and the quality does not change. In our test, text from the extracted pages could still be copied."
  - q: "Does the original PDF change?"
    a: "No. Your original file stays as it is. You get a new file with -extracted added to the name, for example statement-extracted.pdf."
---

To extract pages from a PDF, open **[Extract Pages](/extract-pages/)**, choose the file, click the pages you want to keep (or type them like **2-3, 6**) and click **Extract pages**. Then click **Download PDF**. You get a new PDF with only those pages. It is free, works on a phone or computer and the file is not uploaded anywhere.

## When you need only a few pages

Often a PDF has far more pages than you need to send. For example:

- A college sends all semester marksheets in one PDF and a form asks for only one of them.
- A bank statement runs to 12 pages and someone needs just the last 3 months.
- A long e-book or study material where you want one chapter on your phone.
- A scanned file with your documents and someone else's, where you want to share only yours.

Sending the full file can be a problem. It may be over the upload limit, or it may have pages you do not want to share.

## Extract, split or remove: which one to use

ZentaPDF has a few tools that sound alike. Pick by what you want to end up with.

| What you want | Tool to use |
|---|---|
| One new PDF with only the pages you pick | [Extract Pages](/extract-pages/) |
| Several separate PDFs, for example one per page or one per range | [Split PDF](/split-pdf/) |
| The same PDF with a few pages deleted | [Remove Pages](/remove-pages/) |
| The same pages in a different order | [Reorder Pages](/reorder-pdf-pages/) |

If you want to keep fewer pages than you throw away, extract. If you want to throw away just one or two pages, remove. Our guide on [removing pages from a PDF](/guides/how-to-remove-pages-from-pdf/) covers that one, and [splitting a PDF](/guides/how-to-split-pdf-into-separate-pages/) covers making many files at once.

## How to extract pages from a PDF

![Extract Pages tool with pages 2, 3 and 6 selected and the Download PDF button](/guides/img/how-to-extract-pages-from-pdf.webp)

1. Open **[Extract Pages](/extract-pages/)** in Chrome, Edge, Firefox or Safari.
2. Click **Choose PDF file**, or drag the PDF into the box. The tool shows a small picture of every page. It says "Loading page 3 of 12" and so on while it reads them.
3. Click each page you want to keep. A selected page gets a coloured border and a tick next to its number. Click it again to unselect it.
4. Or type the pages in the box **Select pages (e.g. 1-3, 7)** and click **Select** (or press Enter). This is faster for long files.
5. Check the counter next to the buttons, for example **3 selected**. Use **All** to select every page or **None** to clear the selection.
6. Click **Extract pages**.
7. When you see **Done! Your new PDF is ready**, click **Download PDF**.

If the file is called statement.pdf, the new one is saved as **statement-extracted.pdf**. To work on another file, click **New file**.

## How to type page numbers

For a long PDF, typing is quicker. The box understands these:

| You type | Pages selected |
|---|---|
| 5 | Only page 5 |
| 2-4 | Pages 2, 3 and 4 |
| 1-3, 9 | Pages 1, 2, 3 and 9 |
| 10-end | Page 10 to the last page |
| 8-4 | Pages 4 to 8 (the tool fixes the order) |

Separate pages and ranges with a comma. If you type a page that is not in the file, the tool tells you how many pages the PDF has, so you can correct it.

The pages are always saved in the order they appear in the original file. Typing "6, 2" still puts page 2 first. If you need a different order, open the new file in [Reorder Pages](/reorder-pdf-pages/).

## What stays the same in the new PDF

The pages are copied as they are, not turned into pictures, so:

- Text stays sharp and you can still select and copy it.
- Page size and the direction of each page stay the same.
- Your original PDF is not changed in any way.

The new file is usually smaller because it has fewer pages. If it is still too big for a portal, use [Compress PDF](/compress-pdf/) on it. Size limits are set by each exam, bank or government site, so check their official instructions before you upload.

## Extract pages on a phone

**On Android**

1. Open Extract Pages in Chrome and tap **Choose PDF file**.
2. Pick the PDF from **Files**, **Downloads** or WhatsApp documents.
3. Tap the pages you want, or type them in the box and tap **Select**.
4. Tap **Extract pages**, then **Download PDF**. The file goes to your Downloads folder.

**On iPhone**

1. Open the page in Safari and tap **Choose PDF file**, then **Browse** or **Choose File**.
2. Select your pages, tap **Extract pages** and then **Download PDF**.
3. The file is saved in the **Files** app, usually in Downloads.

Menu names can be a little different on some phones. Very large PDFs with hundreds of pages work best on a computer, as they can be slow on older phones.

## Common problems

| Problem | What to do |
|---|---|
| "This PDF is password-protected" | Remove the password first with [Unlock PDF](/unlock-pdf/), using the password you know |
| "Please select at least one page" | Click a page or type page numbers and click Select before you extract |
| You need pages from two PDFs in one file | Extract from each, then join them with [Merge PDF](/merge-pdf/) |
| You need every page as a separate file | Use [Split PDF](/split-pdf/) instead |
