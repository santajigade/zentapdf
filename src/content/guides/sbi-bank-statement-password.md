---
title: "SBI Bank Statement Password: Format and How to Open"
h1: "SBI Bank Statement Password: How to Open the PDF"
description: "The SBI statement PDF password depends on how you got the file. See the email format, the ESTMT code you choose, common mistakes and how to remove the password."
date: "2026-12-26"
tool: "unlock-pdf"
tools: ["compress-pdf", "pdf-to-excel", "protect-pdf", "merge-pdf"]
faqs:
  - q: "What is the password of an SBI bank statement PDF sent by email?"
    a: "Most guides say it is the last 5 digits of your registered mobile number followed by your date of birth as DDMMYY. Example: mobile ending 54321 and birth date 15 August 1990 gives 54321150890. Always check the text of the email first."
  - q: "SBI statement ka password kya hota hai?"
    a: "Email wale statement mein aam taur par registered mobile number ke aakhri 5 ank aur phir janam tithi DDMMYY mein. ESTMT SMS se mangaya ho to wahi 4 ank ka code jo aapne SMS mein bheja tha."
  - q: "What is the password if I asked for the statement by SMS?"
    a: "When you send the ESTMT SMS, you add a 4 digit code of your own choice. SBI says this code is used to protect the PDF, so that same code opens it."
  - q: "How do I remove the password from my SBI statement?"
    a: "Open Unlock PDF, choose the statement, type the password and click Unlock PDF, then Download PDF. The new copy opens without a password, so keep it safe."
---

SBI does not use one password for every statement. The password depends on how the PDF reached you: by the monthly email, by the ESTMT SMS, or as a download from OnlineSBI or YONO.

> **Short answer:** for an emailed SBI account statement, the password is usually the **last 5 digits of your registered mobile number + your date of birth as DDMMYY**. Example: mobile 98765 54321 and birth date 15 August 1990 gives **54321150890**. If you asked for the statement by SMS, the password is the **4 digit code you chose**.

## SBI statement password by type

SBI's own pages confirm only one rule, the ESTMT code. The other formats come from guides such as ClearTax, CreditMantri and Easemoney, and they do not fully agree. Easemoney says to look for the password instructions at the bottom of the statement email, so read that first.

| How you got the statement | Password | Source |
|---|---|---|
| ESTMT SMS (last 6 months by email) | The 4 digit code you typed in the SMS | SBI official page |
| Regular e-statement by email | Last 5 mobile digits + DOB as DDMMYY | ClearTax, CreditMantri, Easemoney and others |
| YONO statement sent by email | DOB as DDMM + @ + last 4 mobile digits, for example 1508@4321 | ClearTax, CreditMantri, Easemoney |
| Downloaded in OnlineSBI or YONO | Guides disagree. Some say no password, ClearTax says the 11 digit account number | Not confirmed |
| SBI credit card statement | Different rules from the card company. See below | Not confirmed |

## The ESTMT code you choose

SBI's "SBI Quick" page (updated April 2026) explains how to get the last 6 months of your savings account statement by email:

1. Register once from the mobile number linked to the account. Send **REG &lt;account number&gt;** to **07208933148**.
2. Send **ESTMT &lt;account number&gt; &lt;code&gt;** to **917208933145**. The code is any 4 digit number you like, for example 4582.
3. SBI emails the statement to your registered email ID as a password protected PDF.
4. Open the PDF with the same 4 digit code.

An older SBI page lists different numbers (09223588888 and 09223488888). Check the current SBI Quick page before you send the SMS. If you forgot the code, just send the ESTMT SMS again with a new one.

## How to open the statement

**On a phone**

1. Open the PDF from Gmail, Downloads or the Files app.
2. When the password box comes up, type the password with no spaces.
3. Tap OK.

**On a computer**

1. Double click the PDF. It opens in your browser or PDF reader.
2. Type the password and press Enter.

## Why the password is not working

We made a test statement locked with 54321150890, the email format for the made up mobile 98765 54321 and birth date 15 August 1990. Then we typed the common wrong guesses into our [Unlock PDF](/unlock-pdf/) tool. Every wrong one was refused with "That password is not correct. Please try again."

| What was typed | Opened? | Why |
|---|---|---|
| 4321150890 | No | Only 4 mobile digits, the rule needs 5 |
| 5432115081990 | No | Year typed in full (1990) instead of 90 |
| 15089054321 | No | Birth date typed before the mobile digits |
| 9876554321150890 | No | Full mobile number instead of the last 5 digits |
| 54321 150890 | No | A space was typed in the middle |
| 54321150890 | Yes | Last 5 mobile digits, then DDMMYY |

Other things to check:

- **Changed mobile number.** Try the last 5 digits of the number registered with SBI when the statement was made, not your new number.
- **Date of birth in bank records.** Use the date SBI has for you. If it was entered wrongly at account opening, ask your branch.
- **Joint account.** Try the mobile number and birth date of the holder who got the email.
- **ESTMT statement.** Use your 4 digit code, not the mobile and birth date format.
- **Broken download.** If you see an error instead of a password box, download the file again or try [Repair PDF](/repair-pdf/).

## SBI credit card statement password

SBI Card is a separate company, and its FAQ page does not give the statement password. Other sites disagree. Airtel and Bajaj Finserv say it is the first four letters of your name in capitals plus your birth date and month, for example RAHU1508. ClearTax says birth date plus the last 4 digits of the card. Because they differ, read the email that came with the card statement or ask SBI Card customer care.

## Save a copy without the password

Loan apps, visa forms and CA offices often want a statement that opens without a password. If you know the password, you can make one:

![Unlock PDF asking for the SBI statement password, with 54321150890 typed in](/guides/img/sbi-bank-statement-password.webp)

1. Open **[Unlock PDF](/unlock-pdf/)**.
2. Click **Choose PDF file** and pick the SBI statement.
3. The tool says "This PDF needs a password to open." Type the password. Tick **Show** to see what you typed.
4. Click **Unlock PDF**. You will see "Done! The password and restrictions were removed."
5. Click **Download PDF**. In our test, sbi-statement.pdf was saved as **sbi-statement-unlocked.pdf**.

Your original file stays as it is. The unlocking happens in your browser, so the statement is not uploaded to our server. Only unlock statements that are yours or that you are allowed to use.

## What to do next with the statement

| You need | Use |
|---|---|
| Several months in one file | [Merge PDF](/merge-pdf/) after unlocking each month |
| A smaller file for an upload limit | [Compress PDF](/compress-pdf/) |
| Transactions in Excel | [PDF to Excel](/pdf-to-excel/), see our [PDF to Excel guide](/guides/how-to-convert-pdf-to-excel/) |
| Password back on before emailing | [Protect PDF](/protect-pdf/) |

## Keep your statement safe

A bank statement shows your balance, transactions and account number. Delete unlocked copies from shared or cyber cafe computers, and share them only where they are really needed. For other banks and documents, see our guides on the [HDFC Bank statement password](/guides/hdfc-bank-statement-password/) and [removing a password from any PDF](/guides/how-to-unlock-pdf/).
