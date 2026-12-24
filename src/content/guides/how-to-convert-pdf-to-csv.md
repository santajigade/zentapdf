---
title: "PDF to CSV: Convert a PDF Table or Statement Free"
h1: "How to Convert PDF to CSV (Bank Statements and Tables)"
description: "Convert a PDF to CSV for free: turn the table into Excel first, then save it as CSV in Excel, Google Sheets or LibreOffice, without losing leading zeros."
date: "2026-12-24"
tool: "pdf-to-excel"
tools: ["unlock-pdf", "csv-to-pdf", "excel-to-pdf", "pdf-to-text"]
faqs:
  - q: "Can ZentaPDF convert a PDF straight to CSV?"
    a: "Not in one click. PDF to Excel turns the PDF table into an XLSX file. Then you open it in Excel, Google Sheets or LibreOffice and save it as CSV. It takes about a minute."
  - q: "Why did the leading zeros in my CSV disappear?"
    a: "They are usually still in the file. Excel removes them when you double-click a CSV to open it. Open the CSV in Notepad to check, or import it in Excel with Data, From Text/CSV and set that column to Text."
  - q: "Why does my CSV have only one sheet?"
    a: "A CSV file can hold only one sheet. Excel saves only the active sheet and Google Sheets downloads only the current tab. Choose All in one sheet in PDF to Excel so the whole statement is in one sheet."
  - q: "Can I convert a scanned PDF to CSV?"
    a: "No. A scanned PDF is a picture, so there is no text in it to read. Download the statement again from net banking as a normal PDF, or ask the sender for one."
---

To convert a PDF to CSV, first turn the table into an Excel file with **[PDF to Excel](/pdf-to-excel/)**, choosing **All in one sheet**. Then open that file in Excel, Google Sheets or LibreOffice and save or download it as **CSV**. The PDF is read in your browser, so your bank statement is not uploaded anywhere.

CSV is a plain text file where each row is a line and each column is separated by a comma. Many accounting apps, import screens and online tools ask for CSV instead of XLSX.

## PDF to CSV in two stages

| Stage | Where | What you get |
|---|---|---|
| 1. PDF to Excel | [PDF to Excel](/pdf-to-excel/) on ZentaPDF | An XLSX file with the table as rows and columns |
| 2. Excel to CSV | Excel, Google Sheets or LibreOffice | A .csv file with the same rows, as plain text |

Going through Excel has one plus: you can look at the rows and delete the title lines before saving, so the CSV starts clean.

## Step 1: convert the PDF to Excel

![PDF to Excel after converting a bank statement, with the Download Excel button](/guides/img/how-to-convert-pdf-to-csv.webp)

1. If the PDF has a password, remove it first with [Unlock PDF](/unlock-pdf/) using the password you were given.
2. Open **[PDF to Excel](/pdf-to-excel/)** and click **Choose PDF file**.
3. Pick **All in one sheet**. This matters for CSV, because a CSV file can hold only one sheet.
4. Click **Convert to Excel** and wait for the message that the file is ready.
5. Click **Download Excel**. The file keeps the name of your PDF, ending in .xlsx.

## Step 2: save the Excel file as CSV

**In Microsoft Excel (computer)**

1. Open the XLSX file.
2. Delete any rows above the table header, such as the bank name or account line. Many import screens expect the column names in the first row.
3. Click **File**, then **Save As** (or **Save a Copy**).
4. In the file type list, choose **CSV (Comma delimited)** and click **Save**.
5. If Excel warns that some features may be lost, choose to keep the CSV format. This is normal: a CSV keeps no formatting and only the active sheet.

**In Google Sheets (phone or computer)**

1. Upload the XLSX to Google Drive and open it with Google Sheets.
2. Delete the rows above the header.
3. Click **File**, then **Download**, then **Comma-separated values (.csv)**. Only the tab you are on is downloaded.

**In LibreOffice Calc (free)**

1. Open the XLSX file.
2. Click **File**, then **Save As**, and pick **Text CSV (.csv)** as the file type.
3. Click **Use Text CSV Format** when asked, and keep the comma as the field separator.

## Our test: a bank statement PDF to CSV

We made a one page sample statement PDF with 6 columns: Date, Narration, Ref No, Withdrawal, Deposit and Balance. Amounts were printed in Indian style like 45,000.00, and reference numbers had leading zeros like 000412345678.

PDF to Excel with All in one sheet said **"Done! Excel file ready, 11 rows in 1 sheet, 1 table with borders and merged cells (7.2 KB)."** We then saved the XLSX as CSV with LibreOffice. This is how the rows came out:

| In the PDF | In the CSV file |
|---|---|
| 45,000.00 | 45000 |
| 1,250.00 | 1250 |
| 000412345678 (Ref No) | 000412345678 |
| 01-10-2026 | 01-10-2026 |
| Closing balance: 36,063.00 (a line of text) | "Closing balance: 36,063.00" |

The amounts became plain numbers without commas, which is what most import tools need. The reference numbers kept their leading zeros because PDF to Excel saves such codes as text. A text line with a comma inside is put in double quotes, which is how CSV keeps it in one column.

Before using the CSV, we deleted the two title rows at the top and the closing balance line at the bottom, so only the header and the transactions were left.

## Common mistakes and how to fix them

| Problem | Why it happens | Fix |
|---|---|---|
| Leading zeros gone when you open the CSV | Excel turns codes into numbers when you double-click a CSV | Open the file in Notepad to check, or import it with Data, From Text/CSV and set the column to Text |
| Long numbers look like 4.12E+11 | Excel shows long numbers in short form | Same fix as above: import the column as Text |
| Only some pages are in the CSV | You chose One sheet per page, and only one sheet was saved | Convert again with All in one sheet |
| Title rows at the top of the CSV | The bank name and account line came from the PDF | Delete those rows before saving as CSV |
| "No text was found in this PDF" | The PDF is a scanned image | Download the statement again as a normal PDF |
| Two columns joined into one | The table had no lines and only small gaps | Split that column in Excel before saving |

A quick check: count the transactions in the CSV and compare the last balance with the closing balance on the PDF. If they match, nothing went missing.

## When you need CSV, Excel or text

| You want to | Use |
|---|---|
| Import transactions into accounting or budget software | CSV |
| Add up, filter or make charts yourself | XLSX from [PDF to Excel](/pdf-to-excel/) |
| Copy only the words, not the table | [PDF to Text](/pdf-to-text/) |
| Turn a CSV back into a neat PDF to share | [CSV to PDF](/csv-to-pdf/) |

Import rules are different in every app, such as which columns it needs and which date format it reads. Check the import instructions of your software before you upload the CSV.

For more about the first step, including how Indian amounts like 1,23,456.50 are read, see our guide on [how to convert PDF to Excel](/guides/how-to-convert-pdf-to-excel/). If your statement is locked, our guide on [how to remove a password from a PDF](/guides/how-to-unlock-pdf/) shows how to open it first.
