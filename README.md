# 📄 PDF Analyzer — AI-Powered Document Understanding Tool

*(Originally developed for analyzing Greek ESPA funding calls, but works with **any** PDF document.)*

## 📌 Overview

The **PDF Analyzer** is a lightweight, AI-powered desktop application built with **Python**, **Tkinter**, and **Google Gemini 2.0 Flash**.
It allows users to:

* Upload any PDF through a simple GUI
* Automatically generate a structured summary
* Chat with the document (ask questions, clarifications, follow-ups)
* Keep a persistent conversation session with memory
* Work entirely locally, except for the AI processing

No command line is required. Everything happens through an intuitive interface.

---

# 🚀 Features

### 📝 PDF Summary

After uploading a PDF, the application sends it securely to Gemini and returns a **clean, structured summary**, especially optimized for long reports or ESPA-style funding documents.

### 💬 Chat with Document

Ask questions like:

* “Τι χρηματοδοτείται;”
* “Ποιες επιχειρήσεις είναι επιλέξιμες;”
* “Ποια είναι τα deadlines;”
* “Explain paragraph 3 in simple terms.”

### 🖥️ Full GUI (No Terminal Needed)

Tabs for Summary & Chat, Clear Status Bar, Exit Button, File Selection dialog.

### 🔒 Clean-Up on Exit

When you close the application, it *automatically deletes your uploaded file from Google’s API storage*.

### 🛡 Security Notes

* Your API key **never** leaves your machine
* The PDF is kept in Google’s upload area only during processing
* The app deletes the file automatically when closing the program

---

# 📦 Installation Guide (Universal)

## 1️⃣ Install Python 3.10 or later

Download from: [https://www.python.org/downloads/](https://www.python.org/downloads/)

Verify installation:

```bash
python --version
```

---

## 2️⃣ Create & Activate Virtual Environment *(recommended)*

### Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Obtain Google Gemini API Key

Create one from:

[https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

⚠ IMPORTANT:
**Do NOT store this key in files. Do NOT commit it to GitHub.**

---

# ▶️ Running the Application

```bash
python pdf_Analyzer.py
```

The GUI will open automatically.

---

# 🖥️ User Manual

## 1️⃣ Enter your API Key

* Go to the **API Key** field at the top of the window
* **You cannot use Ctrl+V**
* To paste your key, you must use **Right-Click → “Επικόλληση (Paste)”**
  (This is intentional for security reasons.)

If the key is valid, processing can begin.

---

## 2️⃣ Select a PDF File

Click **“Επιλογή Αρχείου”**
A file dialog appears → choose any `.pdf`.

The filename will appear next to the button.

---

## 3️⃣ Start Analysis

Click **“🚀 Ανάλυση”**.

The app will:

1. Upload the file securely
2. Wait until processing is complete
3. Generate a structured summary
4. Display it in the **Summary** tab
5. Enable the **Chat** tab for interaction

A status bar at the bottom updates continuously:

* “⏳ Γίνεται upload & processing…”
* “📝 Δημιουργία περίληψης…”
* “✅ Η ανάλυση ολοκληρώθηκε.”
* “❌ Σφάλμα.”

---

## 4️⃣ Chat with the Document

* Go to the **Chat** tab
* Type your question
* Press **Enter** or click **“Αποστολή”**

The conversation stays active until the application closes.

---

## 5️⃣ Closing the Application

Click **“✖ Έξοδος”**

The program will:

1. Ask for confirmation
2. Delete your uploaded file from Google
3. Close safely

---

# 🧩 Application Layout (GUI)

### Top Section — Settings & File Input

* **API Key Field**

  * Secure input (masked)
  * Paste only via right-click context menu
* **PDF File Field**

  * Shows selected filename
* **Buttons**:

  * *Επιλογή Αρχείου*
  * *Ανάλυση*

### Center Section — Tabs

* **📄 Summary Tab**

  * Read-only text panel, auto-formatted
* **💬 Chat Tab**

  * Conversation history
  * Input field for questions
  * *Αποστολή* button

### Status Bar

Shows real-time progress and messages.

### Exit Button

Bottom-right corner.

---

# 🔧 Configuration File (Optional)

The app stores your latest API key in:

```
analyzer_settings.json
```

This file is automatically ignored by `.gitignore`.

---

# 🛑 Troubleshooting

### ❌ “Το API key δεν είναι σωστό”

* Ensure it is active
* Paste it ONLY with right-click → Paste
* Don’t include spaces or invisible characters

---

### ❌ “Δεν επιλέχθηκε αρχείο”

You must upload a **PDF** before pressing “Ανάλυση”.

---

### ❌ “AI processing failed”

Possible reasons:

* Unstable internet
* Very large PDF
* API temporarily overloaded

Try again after a few seconds.

---

### ❌ The summary tab stays empty

Check the status bar for errors.
If the PDF is scanned (image-only), Gemini may not extract text well.

---

### ❌ Chat is not responding

* The first message can take a moment
* API key may have expired
* Check terminal for exceptions

---

# 📘 Roadmap (Placeholders)

* [ ] Export summary to PDF/Markdown
* [ ] Add option for multi-document comparison
* [ ] Add persistent conversation history
* [ ] Add OCR fallback for scanned PDFs

---

# 🙌 Acknowledgements

Powered by **Google Gemini 2.0 Flash**.

---

# ✔ README Completed


