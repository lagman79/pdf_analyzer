# PDF Analyzer — Εργαλείο Ανάλυσης PDF με Τεχνητή Νοημοσύνη
*(Αρχικά δημιουργήθηκε για ανάλυση προκηρύξεων ΕΣΠΑ, αλλά λειτουργεί με οποιοδήποτε PDF.)*

## 📌 Εισαγωγή
Το PDF Analyzer είναι μια ελαφριά, εύχρηστη εφαρμογή για επιτραπέζιους υπολογιστές, κατασκευασμένη με Python, Tkinter και Google Gemini 2.0 Flash.
Επιτρέπει στον χρήστη:
- Να ανεβάζει PDF μέσω GUI
- Να λαμβάνει δομημένη περίληψη
- Να συζητά με το περιεχόμενο του εγγράφου
- Να έχει session memory
- Χωρίς καμία χρήση terminal

## 🚀 Βασικά Χαρακτηριστικά
- Δομημένη περίληψη PDF
- Chat με το έγγραφο
- Καθαρό GUI με tabs & status bar
- Αυτόματος καθαρισμός αρχείων από το API
- Ασφαλής διαχείριση API key

## 📦 Εγκατάσταση
### 1️⃣ Python 3.10+
### 2️⃣ Virtual environment
Windows:
```
python -m venv venv
venv\Scripts\activate
```
macOS/Linux:
```
python3 -m venv venv
source venv/bin/activate
```
### 3️⃣ Dependencies
```
pip install -r requirements.txt
```
### 4️⃣ Gemini API Key
Από: https://aistudio.google.com/app/apikey

## ▶️ Εκτέλεση
```
python pdf_Analyzer.py
```

## 🖥️ Οδηγίες Χρήσης
### 1️⃣ API Key
- Το πεδίο API Key ΔΕΝ δέχεται Ctrl+V.
- Επικόλληση γίνεται ΜΟΝΟ με **δεξί κλικ → Επικόλληση (Paste)**.

### 2️⃣ Επιλογή PDF
Πατήστε «Επιλογή Αρχείου».

### 3️⃣ Ανάλυση
Πατήστε «🚀 Ανάλυση».  
Η εφαρμογή:
1. Ανεβάζει το PDF
2. Δημιουργεί περίληψη
3. Την εμφανίζει στο tab «Περίληψη»
4. Ενεργοποιεί το Chat

### 4️⃣ Chat
Πληκτρολογήστε ερώτηση → Enter ή «Αποστολή».

### 5️⃣ Έξοδος
Με «✖ Έξοδος» γίνεται cleanup στο API.

## 🛑 Troubleshooting
- Λάθος API key → Επικολλήστε με δεξί κλικ.
- Δεν επιλέχθηκε αρχείο → Πρέπει να επιλέξετε PDF πρώτα.
- Processing failed → Δίκτυο / μεγάλο αρχείο / overload.
- Κενή περίληψη → Σκαναρισμένο PDF.
- Chat δεν απαντά → Μπορεί να καθυστερεί η πρώτη απάντηση.

## 📘 Roadmap
- Εξαγωγή περίληψης
- Συγκριτική ανάλυση PDF
- Ιστορικό συνομιλίας
- OCR fallback

## 🙌 Ευχαριστίες
Powered by Google Gemini 2.0 Flash.
