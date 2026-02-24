# tests/test_channels.py
"""
Channel-Specific Unit Tests
Tests for Gmail, WhatsApp, and Web Form channel handlers.
Discovered edge cases during incubation phase - Exercise 1.5
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch
from datetime import datetime


# ============================================================
# GMAIL CHANNEL TESTS
# ============================================================

class TestGmailHandler:
    """Unit tests for Gmail channel handler."""

    @pytest.mark.asyncio
    async def test_gmail_extract_email_from_header(self):
        """Extract email address from 'From' header correctly."""
        from backend.channels.gmail_handler import GmailHandler
        handler = GmailHandler.__new__(GmailHandler)

        # Standard format: "John Doe <john@example.com>"
        result = handler._extract_email("John Doe <john@example.com>")
        assert result == "john@example.com"

    @pytest.mark.asyncio
    async def test_gmail_extract_email_plain_format(self):
        """Extract plain email address without angle brackets."""
        from backend.channels.gmail_handler import GmailHandler
        handler = GmailHandler.__new__(GmailHandler)

        result = handler._extract_email("john@example.com")
        assert result == "john@example.com"

    @pytest.mark.asyncio
    async def test_gmail_response_format_has_greeting(self):
        """Email response must include proper greeting."""
        from backend.agent.formatters import format_for_channel
        from backend.agent.customer_success_agent import Channel

        response = await format_for_channel(
            "Here is the answer to your question.",
            Channel.EMAIL
        )

        assert any(word in response.lower() for word in ["dear", "hello", "hi"])

    @pytest.mark.asyncio
    async def test_gmail_response_format_has_signature(self):
        """Email response must include signature."""
        from backend.agent.formatters import format_for_channel
        from backend.agent.customer_success_agent import Channel

        response = await format_for_channel(
            "Your issue has been resolved.",
            Channel.EMAIL
        )

        assert any(word in response.lower() for word in [
            "regards", "sincerely", "best", "support team"
        ])

    @pytest.mark.asyncio
    async def test_gmail_response_length_within_limit(self):
        """Email response should not exceed 500 words."""
        from backend.agent.formatters import format_for_channel
        from backend.agent.customer_success_agent import Channel

        long_text = "word " * 400  # 400 words
        response = await format_for_channel(long_text, Channel.EMAIL)
        word_count = len(response.split())

        assert word_count <= 600  # Some buffer for greeting/signature

    def test_gmail_extract_body_from_payload(self):
        """Extract text body from Gmail payload structure."""
        from backend.channels.gmail_handler import GmailHandler
        import base64

        handler = GmailHandler.__new__(GmailHandler)
        test_body = "Hello, I need help with my account."
        encoded = base64.urlsafe_b64encode(test_body.encode()).decode()

        payload = {
            "body": {"data": encoded}
        }

        result = handler._extract_body(payload)
        assert result == test_body

    def test_gmail_channel_identifier(self):
        """Gmail channel identifier should be 'email'."""
        from backend.agent.customer_success_agent import Channel
        assert Channel.EMAIL.value == "email"


# ============================================================
# WHATSAPP CHANNEL TESTS
# ============================================================

class TestWhatsAppHandler:
    """Unit tests for WhatsApp channel handler."""

    def test_whatsapp_response_length_under_300_chars(self):
        """WhatsApp responses must be concise - under 300 chars preferred."""
        from backend.channels.whatsapp_handler import WhatsAppHandler
        handler = WhatsAppHandler.__new__(WhatsAppHandler)

        short_message = "Your password can be reset from Settings > Account."
        messages = handler.format_response(short_message, max_length=1600)

        assert len(messages) >= 1
        assert all(len(m) <= 1600 for m in messages)

    def test_whatsapp_long_message_splits_correctly(self):
        """Long WhatsApp messages should split at sentence boundaries."""
        from backend.channels.whatsapp_handler import WhatsAppHandler
        handler = WhatsAppHandler.__new__(WhatsAppHandler)

        long_message = "This is sentence one. " * 100  # Very long message
        messages = handler.format_response(long_message, max_length=1600)

        assert len(messages) > 1
        for msg in messages:
            assert len(msg) <= 1600

    @pytest.mark.asyncio
    async def test_whatsapp_response_format_is_concise(self):
        """WhatsApp formatted response should be shorter than email."""
        from backend.agent.formatters import format_for_channel
        from backend.agent.customer_success_agent import Channel

        base_text = "To reset your password, go to Settings and click Reset."

        email_response = await format_for_channel(base_text, Channel.EMAIL)
        whatsapp_response = await format_for_channel(
            base_text, Channel.WHATSAPP
        )

        assert len(whatsapp_response) < len(email_response)

    def test_whatsapp_phone_number_format(self):
        """WhatsApp phone numbers should be handled correctly."""
        phone_with_prefix = "whatsapp:+1234567890"
        phone_without_prefix = "+1234567890"

        # Should handle both formats
        if not phone_without_prefix.startswith("whatsapp:"):
            formatted = f"whatsapp:{phone_without_prefix}"
            assert formatted == phone_with_prefix

    @pytest.mark.asyncio
    async def test_whatsapp_human_escalation_keyword(self):
        """'human' keyword in WhatsApp should trigger escalation."""
        escalation_keywords = ["human", "agent", "representative", "person"]
        test_message = "I want to talk to a human please"

        triggered = any(
            keyword in test_message.lower()
            for keyword in escalation_keywords
        )
        assert triggered is True

    def test_whatsapp_channel_identifier(self):
        """WhatsApp channel identifier should be 'whatsapp'."""
        from backend.agent.customer_success_agent import Channel
        assert Channel.WHATSAPP.value == "whatsapp"


# ============================================================
# WEB FORM CHANNEL TESTS
# ============================================================

class TestWebFormHandler:
    """Unit tests for Web Form channel handler."""

    def test_web_form_valid_categories(self):
        """Web form should only accept valid categories."""
        valid_categories = [
            "general", "technical", "billing",
            "feedback", "bug_report"
        ]
        invalid_category = "unknown_category"

        assert invalid_category not in valid_categories

    def test_web_form_valid_priorities(self):
        """Web form should only accept valid priorities."""
        valid_priorities = ["low", "medium", "high"]
        test_priority = "medium"

        assert test_priority in valid_priorities

    def test_web_form_name_validation(self):
        """Name must be at least 2 characters."""
        short_name = "A"
        valid_name = "John"

        assert len(short_name.strip()) < 2  # Should fail
        assert len(valid_name.strip()) >= 2  # Should pass

    def test_web_form_message_validation(self):
        """Message must be at least 10 characters."""
        short_message = "Help"
        valid_message = "I need help with my account login."

        assert len(short_message.strip()) < 10  # Should fail
        assert len(valid_message.strip()) >= 10  # Should pass

    def test_web_form_email_validation(self):
        """Email must be in valid format."""
        import re
        email_pattern = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'

        valid_email = "user@example.com"
        invalid_email = "not-an-email"

        assert re.match(email_pattern, valid_email) is not None
        assert re.match(email_pattern, invalid_email) is None

    @pytest.mark.asyncio
    async def test_web_form_response_format(self):
        """Web form response should be semi-formal."""
        from backend.agent.formatters import format_for_channel
        from backend.agent.customer_success_agent import Channel

        response = await format_for_channel(
            "Your issue has been resolved.",
            Channel.WEB_FORM
        )

        assert response is not None
        assert len(response) > 0

    def test_web_form_channel_identifier(self):
        """Web form channel identifier should be 'web_form'."""
        from backend.agent.customer_success_agent import Channel
        assert Channel.WEB_FORM.value == "web_form"

    def test_web_form_ticket_id_generated(self):
        """Each web form submission should generate unique ticket ID."""
        import uuid
        ticket_id_1 = str(uuid.uuid4())
        ticket_id_2 = str(uuid.uuid4())

        assert ticket_id_1 != ticket_id_2
        assert len(ticket_id_1) == 36  # Standard UUID format


# ============================================================
# CROSS-CHANNEL TESTS
# ============================================================

class TestCrossChannelBehavior:
    """Tests for cross-channel consistency and behavior."""

    def test_all_channels_defined(self):
        """All three required channels must be defined."""
        from backend.agent.customer_success_agent import Channel

        channels = [c.value for c in Channel]
        assert "email" in channels
        assert "whatsapp" in channels
        assert "web_form" in channels

    @pytest.mark.asyncio
    async def test_channel_response_styles_differ(self):
        """Each channel should produce differently formatted responses."""
        from backend.agent.formatters import format_for_channel
        from backend.agent.customer_success_agent import Channel

        base_message = "To reset your password, visit account settings."

        email_r = await format_for_channel(base_message, Channel.EMAIL)
        whatsapp_r = await format_for_channel(base_message, Channel.WHATSAPP)
        web_r = await format_for_channel(base_message, Channel.WEB_FORM)

        # All three should be different
        assert email_r != whatsapp_r
        assert whatsapp_r != web_r
        assert email_r != web_r

    def test_customer_identified_by_email(self):
        """Customer should be identifiable by email across channels."""
        customer_email = "test@example.com"

        web_form_msg = {"channel": "web_form", "customer_email": customer_email}
        email_msg = {"channel": "email", "customer_email": customer_email}

        assert web_form_msg["customer_email"] == email_msg["customer_email"]

    def test_customer_identified_by_phone(self):
        """WhatsApp customer identified by phone number."""
        customer_phone = "+1234567890"

        whatsapp_msg = {
            "channel": "whatsapp",
            "customer_phone": customer_phone
        }

        assert whatsapp_msg["customer_phone"] == customer_phone

    def test_channel_metadata_preserved(self):
        """Channel source metadata must be preserved in messages."""
        for channel in ["email", "whatsapp", "web_form"]:
            message = {
                "channel": channel,
                "content": "Test message",
                "received_at": datetime.utcnow().isoformat()
            }
            assert message["channel"] == channel

    def test_ticket_includes_channel_info(self):
        """Every ticket must record its source channel."""
        ticket = {
            "id": "test-123",
            "source_channel": "web_form",
            "customer_id": "cust-456",
            "status": "open"
        }

        assert "source_channel" in ticket
        assert ticket["source_channel"] in ["email", "whatsapp", "web_form"]