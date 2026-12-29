---
title: "AIS PDF Password: Format, Example and 26AS Password"
h1: "AIS PDF Password: How to Open Your Annual Information Statement"
description: "The AIS PDF password is your PAN in small letters plus date of birth as DDMMYYYY, like aaaaa1234a21011991. See the 26AS password, mistakes and fixes."
date: "2026-12-29"
tool: "unlock-pdf"
tools: ["protect-pdf", "merge-pdf", "compress-pdf", "pdf-to-jpg"]
faqs:
  - q: "What is the password of the AIS PDF?"
    a: "Your PAN in small letters, then your date of birth as DDMMYYYY, with no space. The Income Tax Department's own example is aaaaa1234a21011991 for PAN AAAAA1234A and birth date 21 January 1991."
  - q: "What is the AIS password for a company or firm?"
    a: "The Income Tax Department says non individual taxpayers use the date of incorporation or formation as DDMMYYYY in place of the date of birth, after the PAN."
  - q: "What is the Form 26AS password?"
    a: "EZTax says the 26AS PDF has no password and only the text file from TRACES is locked, with your date of birth as DDMMYYYY. An older TaxGuru article says the 26AS file uses the date of birth. If one fails, try the other."
  - q: "How do I remove the password from my AIS PDF?"
    a: "Open Unlock PDF, choose the AIS file, type the password, click Unlock PDF and then Download PDF. You get a copy that opens without a password."
---

The Annual Information Statement (AIS) you download from the income tax e-filing portal is a locked PDF. It lists your salary, interest, dividends, share sales and TDS for the year, and it opens only with a password.

> **Short answer:** type your **PAN in small letters**, then your **date of birth as DDMMYYYY**, with no space. The department's own example: PAN AAAAA1234A and birth date 21 January 1991 gives **aaaaa1234a21011991**.

## AIS PDF password format

This is the rule given on incometaxindia.gov.in, the Income Tax Department's site.

| Part | How to type it | Example |
|---|---|---|
| PAN | All 10 characters, letters in small case | aaaaa1234a |
| Date of birth | Day, month, full year, 8 digits, no slashes | 21011991 |
| Full password | PAN + date of birth | aaaaa1234a21011991 |

More examples (all made up):

| PAN | Date of birth | Password |
|---|---|---|
| BQRPS5678L | 5 March 1975 | bqrps5678l05031975 |
| CKNPT4321M | 1 January 2001 | cknpt4321m01012001 |
| AAACR1234B (company) | Incorporated 10 April 2012 | aaacr1234b10042012 |

For a company, firm or other non individual, the department says to use the date of incorporation or formation in place of the date of birth. Use the date that the department has for your PAN.

An older NSDL help article (2023) writes the PAN in capital letters. The department's page says small letters, so try that first.

## Which tax PDFs use which password

| Document | Password | Source |
|---|---|---|
| AIS PDF | PAN in small letters + DDMMYYYY | Income Tax Department |
| TIS (Taxpayer Information Summary) | Same as AIS | EZTax, Taxmann |
| AIS JSON file | Same as AIS | EZTax |
| ITR-V acknowledgement | Same format. See our [ITR PDF password guide](/guides/itr-pdf-password/) | Tax sites |
| Form 26AS PDF | No password, says EZTax. Date of birth DDMMYYYY, says TaxGuru (2018) | Not on an official page |
| Form 26AS text file from TRACES | Date of birth as DDMMYYYY, like 21011991 | EZTax, TaxGuru |
| Form 16 from your employer | Different. See our [Form 16 PDF password guide](/guides/form-16-pdf-password/) | Employer or TRACES |

## How to download your AIS PDF

1. Log in at incometax.gov.in with your PAN and password.
2. Click **Services**, then **Annual Information Statement (AIS)**. The department's FAQ also gives another way: **e-File**, then **Income Tax Returns**, then **View AIS**.
3. Click **Proceed**.
4. Click the **AIS** tab, choose the financial year and click the **AIS** tile.
5. Click the download option and choose **PDF**. JSON and CSV are also offered, according to the department's FAQ.
6. Open the file and type the password in small letters with no spaces.

**On a phone:** open the PDF from Downloads or the Files app, type the password and tap OK. Many phone keyboards start with a capital letter, so check that the first letter of the PAN is small.

The portal changes its menus from time to time. If a button has a different name, follow the help text on the portal.

## Why the AIS password is not working

We made a test PDF locked with aaaaa1234a21011991, the department's example password. Then we typed common wrong guesses into our [Unlock PDF](/unlock-pdf/) tool. Every wrong one was refused with "That password is not correct. Please try again."

| What was typed | Opened? | Why |
|---|---|---|
| AAAAA1234A21011991 | No | PAN in capitals. It must be small letters |
| aaaaa1234a210191 | No | Year typed as 2 digits. It needs all 4 |
| aaaaa1234a2101 | No | Year left out |
| aaaaa1234a01211991 | No | Month typed before date (MMDD) |
| aaaaa1234a21/01/1991 | No | Slashes in the date |
| aaaaa1234a 21011991 | No | A space between PAN and date |
| 21011991 | No | Date of birth alone is the 26AS text file rule, not AIS |
| aaaaa1234a21011991 | Yes | Small letters, then DDMMYYYY |

Other things to check:

- **Caps Lock.** Turn it off before typing.
- **Letter O and zero.** Characters 6 to 9 of a PAN are always digits, so type zero there.
- **Someone else's AIS.** If you download it for a parent or spouse, use their PAN and their date of birth.
- **Broken download.** If you see an error and not a password box, download the AIS again or try [Repair PDF](/repair-pdf/).

## Save a copy without the password

Your CA, a loan officer or a family member filing for you may ask for your AIS. If you know the password, you can give them a copy that opens without one.

![Unlock PDF asking for the AIS password, with aaaaa1234a21011991 typed in](/guides/img/ais-pdf-password.webp)

1. Open **[Unlock PDF](/unlock-pdf/)**.
2. Click **Choose PDF file** and pick your AIS.
3. The tool says "This PDF needs a password to open." Type the password. Tick **Show** to check what you typed.
4. Click **Unlock PDF**. You will see "Done! The password and restrictions were removed."
5. Click **Download PDF**. In our test, my-ais.pdf was saved as **my-ais-unlocked.pdf**.

The unlocking happens in your browser, so your AIS is not uploaded to our server. Your original file stays as it is. Only unlock statements that are yours or that you are allowed to use.

## What to do next with your AIS

| You need | Use |
|---|---|
| AIS and 26AS in one file for your CA | [Merge PDF](/merge-pdf/) after unlocking each one |
| A smaller file for an email | [Compress PDF](/compress-pdf/) |
| A picture of one page | [PDF to JPG](/pdf-to-jpg/) |
| Password back on before sharing | [Protect PDF](/protect-pdf/) |

Your AIS shows your PAN, bank interest and investments, so share it only where it is needed. Before filing, compare it with your Form 16 and bank statements, and give feedback on the portal if an entry is wrong. For other locked files, see [how to unlock a PDF](/guides/how-to-unlock-pdf/).
