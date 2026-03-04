import os
import pandas as pd
import smtplib
import argparse
from email.message import EmailMessage
from jinja2 import Template
from dotenv import load_dotenv

load_dotenv()

def get_professor_last_name(name):
    parts = name.split()
    if len(parts) > 1:
        return parts[-1]
    return name

def send_emails(data_file, template_file, dry_run=True):
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT", 587))
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    sender_name = os.getenv("SENDER_NAME", "Mohammad Daffa Gashandy")
    
    cv_path = os.getenv("CV_PATH")
    proposal_path = os.getenv("PROPOSAL_PATH")
    transcripts_path = os.getenv("TRANSCRIPTS_PATH")

    df = pd.read_csv(data_file)
    
    with open(template_file, 'r', encoding='utf-8') as f:
        template_content = f.read()
    
    lines = template_content.split('\n', 1)
    subject_template_str = lines[0].replace("Subject: ", "")
    body_template_str = lines[1] if len(lines) > 1 else ""

    subject_template = Template(subject_template_str)
    body_template = Template(body_template_str)

    if not dry_run:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
    else:
        print("--- DRY RUN MODE: No emails will be sent ---\n")

    for index, row in df.iterrows():
        prof_name = row['Professor Name']
        prof_email = row['Prof. Email (Official)']
        research_focus = row['Research Paper Title / Technical Focus']
        last_name = get_professor_last_name(prof_name)

        context = {
            'professor_last_name': last_name,
            'research_focus': research_focus
        }

        subject = subject_template.render(context)
        body = body_template.render(context)

        msg = EmailMessage()
        msg['Subject'] = subject
        msg['From'] = f"{sender_name} <{sender_email}>"
        msg['To'] = prof_email
        msg.set_content(body.strip())

        attachments = [cv_path, proposal_path, transcripts_path]
        for path in attachments:
            if path and os.path.exists(path):
                with open(path, 'rb') as f:
                    file_data = f.read()
                    file_name = os.path.basename(path)
                msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)
            else:
                print(f"Warning: Attachment not found at {path}")

        if dry_run:
            print(f"Recipient: {prof_email}")
            print(f"Subject: {subject}")
            print(f"Body Preview:\n{body[:200]}...\n")
            print("-" * 30)
        else:
            server.send_message(msg)
            print(f"Email sent to {prof_name} ({prof_email})")

    if not dry_run:
        server.quit()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch Email Sender")
    parser.add_argument("--send", action="store_true", help="Actually send the emails (default is dry-run)")
    args = parser.parse_args()

    if not os.path.exists("attachments"):
        os.makedirs("attachments")
        print("Created 'attachments' folder. Please place your CV, Proposal, and Transcripts there.")

    send_emails("data.csv", "email_template.txt", dry_run=not args.send)
