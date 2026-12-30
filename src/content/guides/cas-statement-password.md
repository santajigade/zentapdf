---
title: "CAS Statement Password: NSDL, CDSL and CAMS PDF"
h1: "CAS Statement Password: How to Open Your NSDL, CDSL or CAMS CAS PDF"
description: "The NSDL or CDSL CAS password is your PAN in capital letters, like ABCDE1234F. A CAS from CAMS or KFintech opens with the password you typed in the request form."
date: "2026-12-30"
tool: "unlock-pdf"
tools: ["protect-pdf", "merge-pdf", "compress-pdf", "pdf-to-excel"]
faqs:
  - q: "What is the password of the CAS PDF from NSDL or CDSL?"
    a: "It is the PAN of the first or sole demat account holder, in capital letters. For PAN ABCDE1234F, type ABCDE1234F. Both NSDL and CDSL say this in their CAS FAQs."
  - q: "What is the password of the CAMS or KFintech CAS?"
    a: "It is the password you typed yourself in the Password and Confirm Password boxes when you asked for the statement on the CAMS website. It is not your PAN and not your email password, unless you chose that."
  - q: "I forgot the password I set on CAMS. What now?"
    a: "There is no way to read it back from the file. Ask for the statement again on the CAMS website, choose a new password and write it down before you click Submit."
  - q: "How do I remove the password from my CAS PDF?"
    a: "Open Unlock PDF, choose the CAS file, type the password, click Unlock PDF and then Download PDF. You get a copy, like my-cas-unlocked.pdf, that opens without a password."
---

A CAS (Consolidated Account Statement) shows your shares and mutual funds in one PDF, and it is always locked with a password. Which password depends on who sent it.

> **Short answer:** a CAS from **NSDL or CDSL** opens with your **PAN in capital letters**, like **ABCDE1234F**. A CAS you asked for on **CAMS** (CAMS + KFintech) opens with the **password you typed in the request form**.

## Which CAS do you have?

Check who sent the email, or the logo at the top of the PDF.

| CAS from | What it covers | Password | Source |
|---|---|---|---|
| NSDL | Demat holdings and mutual funds | PAN of the first or sole holder in CAPITAL letters | NSDL CAS FAQ |
| CDSL | Demat holdings and mutual funds | PAN of the first or sole holder in CAPITAL letters | CDSL CAS FAQ |
| CAMS + KFintech (mail back request) | Mutual funds | The password you set in the request form | Scripbox, ClearTax |
| MFCentral or your broker app | Varies | Check the email that came with the file | Not on an official page |

You get the depository CAS from only one of the two. NSDL's FAQ says it comes from the depository where you opened your first demat account.

## NSDL and CDSL CAS password

Type all 10 characters of the PAN, letters in capitals, with no spaces. Use the PAN of the **first holder**. For a joint account, a second holder's PAN will not open it.

| PAN of first holder | Password |
|---|---|
| ABCDE1234F | ABCDE1234F |
| bqrps5678l (written in small letters) | BQRPS5678L |
| CKNPT4321M | CKNPT4321M |

Unlike the [AIS PDF password](/guides/ais-pdf-password/), there is no date of birth at the end. CAS is the PAN alone, in capitals.

**When it comes:** NSDL and CDSL both say the CAS is sent every month in which you had a transaction. If there were none, you get one every six months, in April and October. Lost the email? CDSL lets you download past CAS from the CAS section of its website. NSDL lets you see them after you log in to its IDeAS service.

## CAMS and KFintech CAS password

This one has no fixed format. You choose it yourself while asking for the statement:

1. Open camsonline.com and find **Statements** under the investor services menu.
2. Choose **CAS - CAMS + KFintech**.
3. Pick the statement type (**Summary** or **Detailed**), the period and which folios to include.
4. Type your email and PAN.
5. Type a **Password** and type it again in **Confirm Password**.
6. Click **Submit**. The PDF comes to your registered email.

CAMS uses that password only to lock the file, and ClearTax says it shouldn't be your email password. Menu names on the CAMS site change from time to time, so follow what the page shows.

## Why the CAS password is not working

We locked a sample CAS with PAN ABCDE1234F, the way NSDL and CDSL do. Then we typed common guesses into our [Unlock PDF](/unlock-pdf/) tool. Every wrong one was refused with "That password is not correct. Please try again."

| What was typed | Opened? | Why |
|---|---|---|
| abcde1234f | No | Small letters. It needs capitals |
| ABCDE1234F01011990 | No | Date of birth added. CAS has none |
| ABCDE 1234F | No | A space in the middle |
| ABCDE1234F (with a space at the end) | No | Extra space from copy and paste |
| ABCDEI234F | No | Letter I typed in place of the digit 1 |
| 01011990 | No | Date of birth alone |
| ABCDE1234F | Yes | Full PAN in capitals |

We also locked a sample CAMS CAS with **Sunita@2026** as the chosen password. **sunita@2026**, **Sunita2026** and the PAN were all refused. Only the exact password opened it, so capitals and symbols matter here too.

Other things to check:

- If the CAS is for a parent or spouse, use their PAN, not yours.
- In a joint account, use the first holder's PAN, even if you are the second holder.
- If you forgot the password you set on CAMS, you can't get it back. Ask for the CAS again with a new password.
- If you see an error and no password box, the file may be broken. Download it again or try [Repair PDF](/repair-pdf/).

## Save a copy without the password

Your CA, a loan officer or a family member may need your CAS. If you know the password, you can make a copy that opens straight away.

![Unlock PDF asking for the CAS password, with ABCDE1234F typed in](/guides/img/cas-statement-password.webp)

1. Open **[Unlock PDF](/unlock-pdf/)** on your phone or computer.
2. Click **Choose PDF file** and pick your CAS.
3. The tool says "This PDF needs a password to open." Type the password. Tick **Show** to check it.
4. Click **Unlock PDF**. You will see "Done! The password and restrictions were removed."
5. Click **Download PDF**. In our test, my-cas.pdf was saved as **my-cas-unlocked.pdf**.

**On a phone:** many keyboards start with a capital letter and then switch to small letters. Turn on caps lock (tap Shift twice) before typing the PAN.

The file is unlocked in your browser and is not uploaded to our server. Your original CAS stays as it is. Unlock only statements that are yours or that you are allowed to use.

## What to do next with your CAS

| You need | Use |
|---|---|
| NSDL or CDSL CAS and CAMS CAS in one file | [Merge PDF](/merge-pdf/) after unlocking each one |
| Holdings in a spreadsheet | [PDF to Excel](/pdf-to-excel/) |
| A smaller file for email | [Compress PDF](/compress-pdf/) |
| A password back on before you share it | [Protect PDF](/protect-pdf/) |

A CAS shows your PAN, folio numbers and the value of your investments, so share it only where it is needed. For other locked files, see [how to unlock a PDF](/guides/how-to-unlock-pdf/).
