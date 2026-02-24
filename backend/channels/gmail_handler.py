# =============================================================================
# channels/gmail_handler.py - Email via SMTP (Gmail App Password)
# =============================================================================
import os, smtplib, email, imaplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.header import decode_header
from loguru import logger

class GmailHandler:
    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")
        self.from_name = os.getenv("SMTP_FROM_NAME", "TechCorp Support")
        self.from_email = os.getenv("SMTP_FROM_EMAIL", self.smtp_user)
        self.mock_mode = not (self.smtp_user and self.smtp_password)
        if self.mock_mode:
            logger.warning("Email: MOCK MODE (set SMTP_USER and SMTP_PASSWORD in .env)")
        else:
            logger.info(f"Email ready: {self.smtp_user}")

    def send_reply(self, to_email, subject, body, html_body=None):
        if self.mock_mode:
            logger.info(f"[MOCK EMAIL] TO:{to_email} SUBJECT:{subject}\n{body}")
            return {"status": "sent_mock", "to": to_email}
        try:
            msg = MIMEMultipart("alternative")
            msg["From"] = f"{self.from_name} <{self.from_email}>"
            msg["To"] = to_email
            msg["Subject"] = subject if subject.startswith("Re:") else f"Re: {subject}"
            msg.attach(MIMEText(body, "plain", "utf-8"))
            if html_body:
                msg.attach(MIMEText(html_body, "html", "utf-8"))
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as s:
                s.ehlo(); s.starttls(); s.login(self.smtp_user, self.smtp_password)
                s.sendmail(self.from_email, to_email, msg.as_string())
            logger.info(f"Email sent to {to_email}")
            return {"status": "sent", "to": to_email}
        except smtplib.SMTPAuthenticationError:
            logger.error("Email auth failed! Use Gmail App Password in .env")
            return {"status": "error", "error": "auth_failed"}
        except Exception as e:
            logger.error(f"Email failed: {e}")
            return {"status": "error", "error": str(e)}

    def send_confirmation_email(self, to_email, customer_name, ticket_id, category, subject):
        subj = f"[TechCorp Support] Ticket #{ticket_id[:8].upper()} Received"
        body = f"""Hello {customer_name},

Thank you for contacting TechCorp Support!

TICKET DETAILS
--------------
Ticket ID : {ticket_id[:8].upper()}
Category  : {category.replace('_', ' ').title()}
Subject   : {subject}
Status    : Processing

Our AI agent will respond to this email within 5 minutes.

For urgent help:
  WhatsApp : +1 (415) 555-0100
  Web Form : http://localhost:5500/web-form/index.html

Best regards,
TechCorp AI Support Team | Available 24/7
"""
        html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{{font-family:'Segoe UI',sans-serif;background:#f5f5f5;margin:0;padding:20px;}}
.c{{max-width:560px;margin:0 auto;background:white;border-radius:12px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,0.08);}}
.h{{background:#0a0a0f;padding:28px 32px;text-align:center;color:white;font-size:20px;font-weight:300;letter-spacing:2px;}}
.h span{{color:#c9a84c;}}.b{{padding:32px;}}
.box{{background:#f8f7f4;border:1px solid #e8e5df;border-radius:8px;padding:20px;margin:16px 0;}}
.tid{{font-size:28px;font-weight:700;color:#c9a84c;text-align:center;letter-spacing:3px;margin:8px 0;}}
.row{{display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid #eee;font-size:13px;}}
.row:last-child{{border-bottom:none;}}.lbl{{color:#888;}}.val{{font-weight:500;}}
.f{{background:#f8f7f4;padding:16px;text-align:center;font-size:11px;color:#888;}}
</style></head><body><div class="c">
<div class="h">Tech<span>Corp</span> | AI Support</div>
<div class="b">
<h2 style="color:#1a1a2e;margin:0 0 8px;">Hello {customer_name}! </h2>
<p style="color:#555;font-size:13px;">Your request is received. AI agent responds within <strong>5 minutes</strong>.</p>
<div class="box">
<div class="tid">{ticket_id[:8].upper()}</div>
<div class="row"><span class="lbl">Category</span><span class="val">{category.replace('_', ' ').title()}</span></div>
<div class="row"><span class="lbl">Subject</span><span class="val">{subject[:40]}</span></div>
<div class="row"><span class="lbl">Submitted</span><span class="val">{datetime.utcnow().strftime('%d %b %Y, %H:%M')} UTC</span></div>
</div>
<p style="font-size:12px;color:#555;">Urgent? WhatsApp: <strong>+1 (415) 555-0100</strong></p>
</div>
<div class="f">TechCorp AI Support | 24/7 | GIAIC Hackathon 5</div>
</div></body></html>"""
        return self.send_reply(to_email, subj, body, html)

    def send_ai_response_email(self, to_email, customer_name, ticket_id, subject, ai_response, category):
        subj = f"[TechCorp Support] #{ticket_id[:8].upper()} - {subject}"
        body = f"""Hello {customer_name},

Thank you for contacting TechCorp Support. Here is our response:

{"="*50}
{ai_response}
{"="*50}

Ticket : #{ticket_id[:8].upper()}
Category: {category.replace('_', ' ').title()}

Not resolved? Reply to this email or WhatsApp: +1 (415) 555-0100

Best regards,
TechCorp AI Support | Available 24/7
"""
        html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{{font-family:'Segoe UI',sans-serif;background:#f5f5f5;margin:0;padding:20px;}}
.c{{max-width:560px;margin:0 auto;background:white;border-radius:12px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,0.08);}}
.h{{background:#0a0a0f;padding:28px;text-align:center;color:white;font-size:20px;font-weight:300;letter-spacing:2px;}}
.h span{{color:#c9a84c;}}.b{{padding:32px;}}
.resp{{background:#f8f7f4;border-left:4px solid #c9a84c;padding:20px;border-radius:0 8px 8px 0;font-size:13px;line-height:1.8;color:#2a2a3a;white-space:pre-wrap;}}
.f{{background:#f8f7f4;padding:16px;text-align:center;font-size:11px;color:#888;}}
</style></head><body><div class="c">
<div class="h">Tech<span>Corp</span> | AI Support</div>
<div class="b">
<h2 style="color:#1a1a2e;margin:0 0 8px;">Hello {customer_name}!</h2>
<p style="color:#555;font-size:13px;">Here is our response to your support request:</p>
<div class="resp">{ai_response}</div>
<p style="font-size:12px;color:#888;margin-top:16px;">Ticket #{ticket_id[:8].upper()} | {category.replace('_',' ').title()}</p>
<p style="font-size:12px;color:#555;">Not satisfied? WhatsApp: <strong>+1 (415) 555-0100</strong></p>
</div>
<div class="f">TechCorp AI Support | 24/7 | GIAIC Hackathon 5</div>
</div></body></html>"""
        return self.send_reply(to_email, subj, body, html)

    def fetch_unread_emails(self, max_count=10):
        if self.mock_mode:
            return []
        try:
            emails = []
            with imaplib.IMAP4_SSL("imap.gmail.com") as imap:
                imap.login(self.smtp_user, self.smtp_password)
                imap.select("INBOX")
                _, msg_ids = imap.search(None, "UNSEEN")
                for msg_id in msg_ids[0].split()[-max_count:]:
                    _, msg_data = imap.fetch(msg_id, "(RFC822)")
                    msg = email.message_from_bytes(msg_data[0][1])
                    subject = ""
                    for part, charset in decode_header(msg["Subject"] or ""):
                        subject += part.decode(charset or "utf-8") if isinstance(part, bytes) else part
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            if part.get_content_type() == "text/plain":
                                body = part.get_payload(decode=True).decode("utf-8", errors="replace"); break
                    else:
                        body = msg.get_payload(decode=True).decode("utf-8", errors="replace")
                    emails.append({
                        "channel": "email",
                        "channel_message_id": msg["Message-ID"] or str(msg_id),
                        "customer_email": email.utils.parseaddr(msg["From"])[1],
                        "customer_name": email.utils.parseaddr(msg["From"])[0] or "Customer",
                        "subject": subject.strip(), "content": body.strip(),
                        "received_at": datetime.utcnow().isoformat(),
                    })
                    imap.store(msg_id, "+FLAGS", "\\Seen")
            return emails
        except Exception as e:
            logger.error(f"Fetch emails failed: {e}"); return []
