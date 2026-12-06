---
title: "ODS to PDF: Convert an ODS Spreadsheet to PDF Free"
h1: "How to Convert an ODS File to PDF (Without LibreOffice)"
description: "Convert an ODS spreadsheet to PDF for free on phone or PC, no LibreOffice needed. Every sheet gets its own page and the header row repeats on each page."
date: "2026-12-06"
tool: "ods-to-pdf"
tools: ["excel-to-pdf", "csv-to-pdf", "odt-to-pdf", "merge-pdf"]
faqs:
  - q: "How do I convert an ODS file to PDF?"
    a: "Open ODS to PDF on ZentaPDF and click Choose ODS spreadsheet. Pick the page size, orientation and text size, click Convert to PDF and then Download PDF."
  - q: "What is an ODS file?"
    a: "ODS is the OpenDocument Spreadsheet format. It is the normal save format of LibreOffice Calc and Apache OpenOffice Calc, much like XLSX is for Microsoft Excel."
  - q: "Will the colours and borders of my sheet be kept?"
    a: "No. The PDF shows your data as a clean table with the values from each cell. Cell colours, fonts, column widths, charts and pictures are not copied. If you need the exact look, open the file in LibreOffice and use File, Export as PDF."
  - q: "Are formulas shown in the PDF?"
    a: "The PDF shows the results of the formulas as they were saved in the file, formatted like in the sheet, not the formulas themselves."
---

To convert an ODS file to PDF, open **[ODS to PDF](/ods-to-pdf/)**, click **Choose ODS spreadsheet**, pick the page size, orientation and text size, and click **Convert to PDF**. Then click **Download PDF**. Each sheet starts on a new page and the header row repeats on every page. It is free, needs no LibreOffice and the file is not uploaded.

## What is an ODS file

ODS stands for OpenDocument Spreadsheet. It is the file you get when you save a sheet in **LibreOffice Calc** or **Apache OpenOffice Calc**, so marks lists, fee records or stock sheets made in these free office suites reach you as .ods files.

But many people don't have LibreOffice on their phone or PC. A PDF opens everywhere, looks the same on every device, and is the format most portals and offices ask for.

## Ways to convert ODS to PDF

| Method | Needs | Keeps colours and borders | Works on a phone |
|---|---|---|---|
| ZentaPDF [ODS to PDF](/ods-to-pdf/) | Only a browser | No, gives a clean table | Yes |
| LibreOffice Calc: File, Export as PDF | LibreOffice installed | Yes | No |
| Open in Excel, then Save As PDF | Microsoft Excel | Mostly | Depends on the app |
| Upload to Google Sheets, then Download as PDF | Google account, file uploaded | Mostly | Yes |

For a neat, printable PDF of the data, the browser tool is quickest. If colours, borders and charts matter, export from LibreOffice Calc on a computer.

## How to convert ODS to PDF

![ODS to PDF converter showing a class marks spreadsheet converted to a 3 page PDF with a preview of the first page](/guides/img/how-to-convert-ods-to-pdf.webp)

1. Open **[ODS to PDF](/ods-to-pdf/)** in Chrome, Edge, Firefox or Safari.
2. Click **Choose ODS spreadsheet** and pick your .ods file. You can also drop it into the box.
3. Under **Page settings**, choose:
   - **Page size**: A4 or US Letter. Use A4 in India.
   - **Orientation**: Automatic, Portrait or Landscape. Automatic picks one for you.
   - **Text size**: Small, Normal or Large.
4. Click **Convert to PDF**.
5. You see how many pages the PDF has, its size and a preview of the first page.
6. Click **Download PDF**. The name stays the same, so marks.ods becomes marks.pdf.
7. Not happy with the layout? Click **Change settings**, pick other options and convert again. Click **New file** to start with another sheet.

## What we got in our test

We made a class marks sheet in ODS format with two sheets. The first, "Term 1 marks", had 40 students and 9 columns (roll number, name, five subjects, total and percentage). The second, "Summary", had the class average, highest and lowest marks for each subject.

With the default settings (A4, Automatic, Normal), we got a **3 page PDF of 35 KB**:

- Page 1: the sheet name "Term 1 marks" as a heading, then roll numbers 1 to 27.
- Page 2: roll numbers 28 to 40, with the column names repeated at the top.
- Page 3: the Summary sheet on its own page.

Automatic chose landscape here because the sheet had many columns. The text in the PDF could be selected and copied.

Then we tried other settings on the same file:

| Orientation | Text size | Pages |
|---|---|---|
| Automatic | Normal | 3 |
| Landscape | Normal | 3 |
| Portrait | Normal | 2 |
| Portrait | Large | 3 |
| Portrait | Small | 2 |

Portrait fits more rows on each page of a long list. Landscape keeps a wide sheet with many columns readable.

## What changes in the PDF

The tool reads the value in every cell and lays the values out as a table:

| In your ODS file | In the PDF |
|---|---|
| Numbers, text and dates | Kept, formatted as in the sheet |
| Formulas | The saved results are shown, not the formulas |
| More than one sheet | Each sheet starts on a new page, with its name as a heading |
| First row | Used as the header and repeated on every page |
| Empty rows and empty columns on the right | Left out |
| Cell colours, fonts, borders, column widths | Not kept, you get a plain table |
| Charts and pictures | Not included |

This works well for data sheets like a marks list, an attendance register or a price list. For a designed report with charts, use LibreOffice.

## Convert on a phone

**On Android**

1. Open ODS to PDF in Chrome and tap **Choose ODS spreadsheet**.
2. Pick the file from **Files** or **Downloads**.
3. Tap **Convert to PDF**, then **Download PDF**.

**On iPhone**

1. Open the page in Safari and tap **Choose ODS spreadsheet**, then pick the file from the **Files** app.
2. Tap **Convert to PDF** and **Download PDF**. Safari saves the PDF in Files, usually in Downloads.

Menu names can be a little different on some phones.

## Common problems and fixes

| Problem | Fix |
|---|---|
| "Please choose a ODS spreadsheet" | The file is not .ods. For .xlsx or .xls use [Excel to PDF](/excel-to-pdf/), for .csv use [CSV to PDF](/csv-to-pdf/) |
| "This file could not be opened" | The file may be damaged or password protected. Open it in LibreOffice, remove the password and save again |
| Columns are squeezed | Choose Landscape and Small text |
| Too many pages | Try Portrait and Small text, or delete empty and unwanted columns first |
| Need one PDF from several ODS files | Convert each file, then join them with [Merge PDF](/merge-pdf/) |

Have an OpenDocument text file too? Our guide on [how to convert ODT to PDF](/guides/how-to-convert-odt-to-pdf/) covers that. For Excel files that must fit on one page, see [how to convert Excel to PDF on one page](/guides/how-to-convert-excel-to-pdf-on-one-page/).
