from email_parser import parse_email
from report_generator import generate_report

email_data = parse_email("../sample_emails/phishing_email.txt")

risk_score = 0

if "amaz0n" in email_data["sender"]:
    risk_score += 50

if len(email_data["urls"]) > 0:
    risk_score += 50

report = f"""
===== PHISHING ANALYSIS REPORT =====

Sender: {email_data['sender']}
Receiver: {email_data['receiver']}
Subject: {email_data['subject']}
URLs: {email_data['urls']}

Risk Score: {risk_score}
"""

print(report)

generate_report(report)