import os
from datetime import datetime
from loguru import logger

try:
    from twilio.rest import Client as TwilioClient
    TWILIO_AVAILABLE = True
except ImportError:
    TWILIO_AVAILABLE = False
    logger.warning("Twilio not installed.")

class WhatsAppHandler:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID", "")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN", "")
        self.from_number = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+14155238886")
        if TWILIO_AVAILABLE and self.account_sid and "xxx" not in self.account_sid:
            try:
                self.client = TwilioClient(self.account_sid, self.auth_token)
                self.mock_mode = False
                logger.info("WhatsApp ready: " + self.from_number)
            except Exception as e:
                logger.warning("Twilio failed: " + str(e))
                self.client = None
                self.mock_mode = True
        else:
            self.client = None
            self.mock_mode = True
            logger.warning("WhatsApp: MOCK MODE")

    def send_message(self, to_phone, body):
        if not to_phone.startswith("whatsapp:"):
            to_phone = "whatsapp:" + to_phone
        if len(body) > 1600:
            body = body[:1580] + "\n\n[truncated]"
        if self.mock_mode:
            logger.info("[MOCK WhatsApp] TO:" + to_phone + "\n" + body)
            return {"status": "sent_mock", "to": to_phone}
        try:
            msg = self.client.messages.create(body=body, from_=self.from_number, to=to_phone)
            return {"status": "sent", "message_sid": msg.sid}
        except Exception as e:
            logger.error("WhatsApp failed: " + str(e))
            return {"status": "error", "error": str(e)}

    def send_confirmation(self, to_phone, customer_name, ticket_id, category):
        cat = category.replace("_", " ").title()
        body = ("Hello " + customer_name + "!\n\n"
                "*TechCorp Support*\nTicket received!\n"
                "*ID:* #" + ticket_id[:8].upper() + "\n"
                "*Category:* " + cat + "\n"
                "*Status:* Processing\n\n"
                "AI responds within 5 minutes.\n_TechCorp | 24/7_")
        return self.send_message(to_phone, body)

    def send_ai_response(self, to_phone, customer_name, ticket_id, ai_response):
        body = ("Hello " + customer_name + "!\n\n"
                "*TechCorp Response* #" + ticket_id[:8].upper() + "\n\n"
                + ai_response + "\n\n"
                "Need help? Email: support@techcorp.io\n_TechCorp | 24/7_")
        return self.send_message(to_phone, body)

    def parse_incoming_webhook(self, form_data):
        try:
            body = form_data.get("Body", "").strip()
            from_number = form_data.get("From", "")
            if not body or not from_number:
                return None
            return {
                "channel": "whatsapp",
                "channel_message_id": form_data.get("MessageSid", ""),
                "customer_phone": from_number.replace("whatsapp:", ""),
                "customer_name": form_data.get("ProfileName", "Customer"),
                "customer_email": None,
                "subject": "WhatsApp from " + form_data.get("ProfileName", "Customer"),
                "content": body,
                "received_at": datetime.utcnow().isoformat(),
            }
        except Exception as e:
            logger.error("Webhook parse failed: " + str(e))
            return None