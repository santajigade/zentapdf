---
title: "Markdown to PDF: Convert MD File to PDF Free Online"
h1: "How to Convert a Markdown (.md) File to PDF"
description: "Convert a Markdown .md file to PDF free in your browser. See what our test showed for headings, lists, code, tables and links, plus VS Code and Pandoc options."
date: "2026-12-13"
tool: "markdown-to-pdf"
tools: ["txt-to-pdf", "html-to-pdf", "pdf-to-markdown", "merge-pdf"]
faqs:
  - q: "How do I convert a Markdown file to PDF?"
    a: "Open Markdown to PDF on ZentaPDF, click Choose Markdown file and pick your .md file. Choose the page size, orientation and text size, click Convert to PDF, then click Download PDF."
  - q: "Are Markdown tables and images supported?"
    a: "Not yet. In our test a table came out as one line of text with the pipe symbols, and an image showed only its alt text. For tables, convert the file to HTML first and use HTML to PDF, or use VS Code with the Markdown PDF extension."
  - q: "Can I select and copy text in the PDF?"
    a: "Yes. The PDF has real text, so you can select it, copy it and search it."
  - q: "Is my file uploaded?"
    a: "No. The file is read and turned into a PDF in your browser, so it stays on your device."
---

To convert Markdown to PDF, open **[Markdown to PDF](/markdown-to-pdf/)**, click **Choose Markdown file** and pick your .md file. Choose the page size, orientation and text size, click **Convert to PDF** and then **Download PDF**. Headings, lists, bold, italic, code and quotes are formatted for you. It is free and works on phone and computer.

## What is a Markdown file?

Markdown is a simple way to write formatted text using plain symbols. A line starting with **#** is a heading, **\*\*text\*\*** is bold, and a line starting with **-** is a bullet point. Files end in **.md** or **.markdown**.

You see Markdown in README files on GitHub, in notes apps such as Obsidian, and in documentation written by developers and students. It is easy to write, but a teacher, client or office usually wants a PDF, and an .md file opened as it is just shows the raw symbols.

## How to convert Markdown to PDF

![Markdown to PDF converter with a .md file added and the finished PDF preview](/guides/img/how-to-convert-markdown-to-pdf.webp)

1. Open **[Markdown to PDF](/markdown-to-pdf/)** in Chrome, Edge, Firefox or Safari.
2. Click **Choose Markdown file**, or drop the .md file in the box. One file is converted at a time.
3. Under page settings, pick **Page size** (A4 or US Letter), **Orientation** (Portrait or Landscape) and **Text size** (Small, Normal, Large or Extra large). A4, Portrait and Normal are the defaults.
4. Click **Convert to PDF**.
5. Check the message and the preview of page 1. It says how many pages the PDF has and its size.
6. Click **Download PDF**. The PDF keeps the name of your file, so notes.md becomes notes.pdf.
7. Click **Change settings** to try another text size, or **New file** for the next document.

## What our test file looked like in the PDF

We made a small README with every common Markdown feature (377 bytes) and converted it with A4, Portrait and Normal text. The result was a **1 page PDF of 25 KB**. This is how each part came out:

| Markdown feature | Result in the PDF |
|---|---|
| Headings (# and ##) | Large bold headings |
| Bold and italic | Bold and italic text |
| Numbered and bullet lists | Proper lists, nested bullets indented |
| Inline code and code blocks | Typewriter style font |
| Quote (`>`) | Indented with a bar on the left |
| Horizontal rule (`---`) | A thin line across the page |
| Link | Blue underlined text, but the web address is not kept and the link is not clickable |
| Table | One line of text with the pipe symbols, not a real table |
| Image | Only the alt text, the picture is not added |

So the tool works well for notes, assignments, README files and simple documents made of text, lists and code. If your file depends on tables, pictures or clickable links, use one of the other methods below for now.

## Tips for a cleaner PDF

- If readers need a link, write the full address in the text, for example example.com/notes, so it is visible in the PDF.
- Use **Large** or **Extra large** text size for printouts and for reading on a phone.
- Use **Landscape** if your code blocks have very long lines.
- Put a blank line between paragraphs. Lines that follow each other with no blank line are joined into one paragraph, as in normal Markdown.
- To join several PDFs into one, convert each file and then use **[Merge PDF](/merge-pdf/)**.

## Other ways to convert Markdown to PDF

| Method | Good for | What you need |
|---|---|---|
| ZentaPDF Markdown to PDF | Quick text documents, on phone or PC | Only a browser |
| VS Code with the Markdown PDF extension | Developers, files with tables and images | VS Code, the extension, and Chrome, Edge or a Chromium it downloads |
| Pandoc | Many files, command line work | Pandoc and a PDF engine such as LaTeX |

**VS Code:** install the **Markdown PDF** extension, open your .md file, press **Ctrl+Shift+P**, type export and choose **markdown-pdf: Export (pdf)**. You can also right click inside the file and pick the same option. The extension uses an installed Chrome, Edge or Chromium, or downloads one the first time.

**Pandoc:** run `pandoc notes.md -o notes.pdf`. By default Pandoc makes PDFs with LaTeX (pdflatex), which you must install separately.

## Common problems and fixes

| Problem | What to do |
|---|---|
| "Please choose a Markdown file" | The file must end in .md or .markdown. Rename a .txt file or use [TXT to PDF](/txt-to-pdf/) |
| Table looks like a line of symbols | Use VS Code or Pandoc, or convert to HTML and use [HTML to PDF](/html-to-pdf/) |
| Text is too small to read | Click Change settings and pick Large text |
| You have a PDF and want Markdown | Use [PDF to Markdown](/pdf-to-markdown/) |

For plain notes without Markdown symbols, our guide on [how to convert TXT to PDF](/guides/how-to-convert-txt-to-pdf/) shows the same steps for text files. To go the other way, read [how to convert PDF to Markdown](/guides/how-to-convert-pdf-to-markdown/).
