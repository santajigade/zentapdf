---
title: "ITR PDF Password: Format, Examples and How to Open"
h1: "ITR PDF Password: How to Open Your ITR-V Acknowledgement"
description: "The ITR PDF password is your PAN in small letters plus your date of birth as DDMMYYYY, like abcde1234f15081990. See examples, mistakes and fixes."
date: "2026-12-28"
tool: "unlock-pdf"
tools: ["protect-pdf", "merge-pdf", "compress-pdf", "pdf-to-jpg"]
faqs:
  - q: "What is the password of the ITR PDF?"
    a: "Your PAN in small letters, then your date of birth as DDMMYYYY, with no space. For PAN ABCDE1234F and birth date 15 August 1990, the password is abcde1234f15081990."
  - q: "ITR PDF ka password kya hota hai?"
    a: "PAN number chhote aksharon (small letters) mein, phir janam tithi DDMMYYYY mein, beech mein koi space nahi. Jaise PAN ABCDE1234F aur janam 15 August 1990, to password abcde1234f15081990."
  - q: "What is the ITR password for a company, firm or HUF?"
    a: "Tax sites say non individuals use the date of incorporation or formation in place of the date of birth, after the PAN in small letters. This is not on the e-filing portal, so check with your CA if it fails."
  - q: "How do I remove the password from my ITR-V?"
    a: "Open Unlock PDF, choose the ITR-V file, type the password, click Unlock PDF and then Download PDF. You get a copy that opens without a password."
---

After you file your income tax return, the ITR-V acknowledgement comes as a locked PDF. Whether you download it from the e-filing portal or get it by email, the password is the same.

> **Short answer:** type your **PAN in small letters**, then your **date of birth as DDMMYYYY**, with no space. Example: PAN ABCDE1234F and birth date 15 August 1990 gives **abcde1234f15081990**.

## ITR PDF password format

The password has two parts joined together:

| Part | How to type it | Example |
|---|---|---|
| PAN | All 10 characters, letters in small case | abcde1234f |
| Date of birth | Day, month, full year, 8 digits, no slashes | 15081990 |
| Full password | PAN + date of birth | abcde1234f15081990 |

More examples (all made up):

| PAN | Date of birth | Password |
|---|---|---|
| AARPM1234K | 15 August 1988 | aarpm1234k15081988 |
| BQRPS5678L | 5 March 1975 | bqrps5678l05031975 |
| CKNPT4321M | 1 January 2001 | cknpt4321m01012001 |

Use the date of birth the Income Tax Department has for your PAN. That is the date printed on your PAN card. If your Aadhaar or school records show a different date, the PAN date is the one that works.

## Which income tax PDFs use this password

| Document | Password |
|---|---|
| ITR-V acknowledgement | PAN in small letters + DDMMYYYY |
| Intimation under section 143(1) | Same as ITR-V, according to ClearTax and Adobe |
| AIS (Annual Information Statement) | Same format, according to Adobe |
| Form 16 from your employer | Different. See our [Form 16 PDF password guide](/guides/form-16-pdf-password/) |
| Company, firm or HUF return | PAN + date of incorporation or formation, as Bajaj Finserv and Adobe say. Not confirmed on the portal |

Tax sites agree on the ITR-V format, but the e-filing portal does not print it on a help page. If a notice email gives a different rule, follow the email.

## How to download and open your ITR-V

1. Log in at incometax.gov.in with your PAN and password.
2. Go to **e-File**, then **Income Tax Returns**, then **View Filed Returns**.
3. Find the assessment year and click **Download Receipt**. This saves the ITR-V PDF.
4. Open the file. When the password box comes up, type the password in small letters with no spaces.

**On a phone:** open the PDF from Downloads, Gmail or the Files app, type the password and tap OK. Some phone keyboards start with a capital letter, so check that the first letter is small.

Your filing is not complete until you verify the return. Under the current rule you have to e-verify, or send the signed ITR-V to CPC Bengaluru, within 30 days of filing. Check the portal for your own deadline.

## Why the ITR password is not working

We made a test ITR-V locked with abcde1234f15081990, the password for a made up PAN ABCDE1234F and birth date 15 August 1990. Then we typed common wrong guesses into our [Unlock PDF](/unlock-pdf/) tool. Every wrong one was refused with "That password is not correct. Please try again."

| What was typed | Opened? | Why |
|---|---|---|
| ABCDE1234F15081990 | No | PAN in capitals. It must be small letters |
| abcde1234f150890 | No | Year typed as 2 digits. It needs all 4 |
| abcde1234f1508 | No | Year left out |
| abcde1234f08151990 | No | Month typed before date (MMDD) |
| abcde1234f15/08/1990 | No | Slashes in the date |
| abcde1234f 15081990 | No | A space between PAN and date |
| abcde1234f15081990 | Yes | Small letters, then DDMMYYYY |

Other things to check:

- **Caps Lock.** Turn it off before typing.
- **Letter O and zero.** Characters 6 to 9 of a PAN are always digits, so type zero there, not the letter O.
- **Wrong PAN.** If you file for a parent or spouse, use their PAN and their date of birth, not yours.
- **Broken file.** If you see an error instead of a password box, download the receipt again or try [Repair PDF](/repair-pdf/).

## Save a copy without the password

Banks, loan apps, visa offices and landlords often ask for ITR-V copies of the last 2 or 3 years. If you know the password, you can give them a copy that opens without one:

![Unlock PDF asking for the ITR-V password, with abcde1234f15081990 typed in](/guides/img/itr-pdf-password.webp)

1. Open **[Unlock PDF](/unlock-pdf/)**.
2. Click **Choose PDF file** and pick your ITR-V.
3. The tool says "This PDF needs a password to open." Type the password. Tick **Show** to check what you typed.
4. Click **Unlock PDF**. You will see "Done! The password and restrictions were removed."
5. Click **Download PDF**. In our test, itr-v-acknowledgement.pdf was saved as **itr-v-acknowledgement-unlocked.pdf**.

The unlocking happens in your browser, so your ITR-V is not uploaded to our server. Your original file stays as it is. Only unlock returns that are yours or that you are allowed to use.

## What to do next with your ITR-V

| You need | Use |
|---|---|
| ITR-V of 3 years in one file | [Merge PDF](/merge-pdf/) after unlocking each one |
| A smaller file for an upload limit | [Compress PDF](/compress-pdf/) |
| An image to upload where PDF is not accepted | [PDF to JPG](/pdf-to-jpg/) |
| Password back on before emailing | [Protect PDF](/protect-pdf/) |

Your ITR-V shows your PAN, income and tax paid, so share it only where it is really needed. For other locked documents, see our guides on the [PAN card PDF password](/guides/pan-card-pdf-password/) and [how to unlock a PDF](/guides/how-to-unlock-pdf/).
