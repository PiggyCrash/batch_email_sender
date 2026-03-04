# Batch Email Sender - Usage Guide

A Python tool to send personalized emails based on a CSV dataset.

## 📋 Prerequisites
- Python 3.x installed.
- Gmail account with **2-Step Verification** enabled.
- [App Password](https://myaccount.google.com/apppasswords) created.

## 🚀 Setup

1. **Install Requirements**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   - Create a `.env` file (copy `.env.example`).
   - Fill in `SENDER_EMAIL` and `SENDER_PASSWORD` (16-char app password).

3. **Prepare Attachments**:
   - Place your files in the `attachments/` folder:
     - `CV.pdf`
     - `Research_Proposal_Outline.pdf`
     - `Academic_Transcripts.pdf`

4. **Prepare Data**:
   - Update `data.csv` with professor details. Ensure you use **commas** as separators.

## 🛠️ Running the Program

### 1. Dry Run (Preview)
Always test first! This prints the emails to the console without sending them.
```bash
python main.py
```

### 2. Send Emails
When you are ready to send the batch:
```bash
python main.py --send
```

---
**Note**: If you change the filenames of your attachments, update the paths in the `.env` file.
