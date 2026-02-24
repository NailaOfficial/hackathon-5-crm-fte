import pytest
from unittest.mock import AsyncMock, patch


class TestAgentFormatters:
    def test_email_format_adds_signoff(self):
        from agent.formatters import format_for_channel
        result = format_for_channel("Here is how to reset your password.", "email", "TICKET-001")
        assert "TechCorp" in result or "regards" in result.lower() or "TICKET-001" in result

    def test_whatsapp_format_truncates_long(self):
        from agent.formatters import format_for_channel
        result = format_for_channel("A" * 2000, "whatsapp", "TICKET-002")
        assert len(result) <= 1600

    def test_web_format_includes_ticket(self):
        from agent.formatters import format_for_channel
        result = format_for_channel("Here is the solution.", "web_form", "TICKET-003")
        assert "TICKET-003" in result

    def test_sentiment_very_negative(self):
        from agent.formatters import estimate_sentiment
        score = estimate_sentiment("I will sue you immediately! Lawyer involved!")
        assert score < 0.3

    def test_sentiment_positive(self):
        from agent.formatters import estimate_sentiment
        score = estimate_sentiment("Thank you so much! Great help, working perfectly now!")
        assert score > 0.6

    def test_sentiment_neutral(self):
        from agent.formatters import estimate_sentiment
        score = estimate_sentiment("I need help with my account login.")
        assert 0.3 <= score <= 0.7


class TestChannelHandlers:
    def test_whatsapp_phone_extraction(self):
        from channels.whatsapp_handler import WhatsAppHandler
        import asyncio
        handler = WhatsAppHandler()
        result = asyncio.get_event_loop().run_until_complete(handler.process_webhook({
            "MessageSid": "SM123", "From": "whatsapp:+12025551234",
            "Body": "Hello", "ProfileName": "Test"
        }))
        assert result["customer_phone"] == "+12025551234"
        assert result["channel"] == "whatsapp"

    def test_gmail_extract_email(self):
        from channels.gmail_handler import GmailHandler
        h = GmailHandler()
        assert h._extract_email("John Smith <john@example.com>") == "john@example.com"
        assert h._extract_email("plain@example.com") == "plain@example.com"


class TestProjectStructure:
    def test_all_tools_exported(self):
        from agent.tools import ALL_TOOLS
        names = [t.name for t in ALL_TOOLS]
        for required in ["search_knowledge_base", "create_ticket", "get_customer_history",
                         "escalate_to_human", "send_response"]:
            assert required in names

    def test_channel_enum(self):
        from agent.tools import Channel
        assert Channel.EMAIL == "email"
        assert Channel.WHATSAPP == "whatsapp"
        assert Channel.WEB_FORM == "web_form"

    def test_kafka_topics(self):
        from kafka_client import TOPICS
        for t in ["tickets_incoming", "escalations", "metrics", "dlq"]:
            assert t in TOPICS

    def test_system_prompt_sections(self):
        from agent.prompts import CUSTOMER_SUCCESS_SYSTEM_PROMPT
        p = CUSTOMER_SUCCESS_SYSTEM_PROMPT
        assert "EMAIL" in p
        assert "WHATSAPP" in p
        assert "create_ticket" in p
        assert "NEVER" in p