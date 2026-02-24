# TechCorp Product Documentation

## Overview
TechCorp is a B2B SaaS platform providing enterprise customer relationship management and support automation tools.

## Products

### TechCorp CRM Pro
- **Price**: $29/month (Starter), $79/month (Pro), $199/month (Enterprise)
- **Features**: Contact management, deal pipeline, email automation, analytics dashboard
- **Integrations**: Slack, Gmail, Outlook, Salesforce, HubSpot, Zapier

### TechCorp Support AI
- **Response Time**: < 3 seconds via AI, < 15 minutes via human agent
- **Languages**: English, Urdu, Arabic, Chinese, Spanish, French, German, Hindi, Japanese, Portuguese
- **Channels**: Web form, Email (support@techcorp.io), WhatsApp (+1 415-555-0100)

## Common Issues & Resolutions

### Login / Authentication
- **Forgot Password**: Visit /reset-password, enter email, check inbox within 5 minutes
- **2FA Issues**: Use backup codes (Settings > Security > Backup Codes), or contact support
- **SSO Problems**: Ensure domain is whitelisted by IT admin; check SAML configuration

### Billing
- **Invoices**: Download from Settings > Billing > Invoice History
- **Refund Policy**: Full refund within 30 days of charge; partial refunds prorated after that
- **Payment Methods**: Visa, Mastercard, Amex, PayPal, bank transfer (Enterprise only)
- **Tax**: VAT/GST applied per billing country; tax-exempt customers submit certificate

### Technical / API
- **API Base URL**: https://api.techcorp.io/v2
- **Rate Limits**: 1000 req/min (Starter), 5000 req/min (Pro), unlimited (Enterprise)
- **Webhooks**: Configure at Settings > Developer > Webhooks; supports retry up to 3 times
- **Status Page**: https://status.techcorp.io — uptime 99.97% last 90 days

### Data & Privacy
- **Data Export**: Settings > Privacy > Export Data (JSON/CSV, within 24 hours)
- **Data Deletion**: 30-day grace period after account cancellation before permanent deletion
- **GDPR / CCPA**: Full compliance; DPA available on request from legal@techcorp.io

## SLAs
| Priority   | AI Response | Human Response | Resolution |
|------------|-------------|----------------|------------|
| Critical   | < 3 sec     | < 5 min        | < 1 hour   |
| High       | < 3 sec     | < 15 min       | < 4 hours  |
| Medium     | < 3 sec     | < 1 hour       | < 24 hours |
| Low        | < 3 sec     | < 4 hours      | < 72 hours |

## Contact
- **Support Email**: support@techcorp.io
- **WhatsApp**: +1 (415) 555-0100
- **Sales**: sales@techcorp.io
- **Legal**: legal@techcorp.io
- **Status**: https://status.techcorp.io
