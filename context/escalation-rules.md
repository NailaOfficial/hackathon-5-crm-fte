# Escalation Rules for AI Agent

## IMMEDIATE ESCALATION (No exceptions)
- Legal: "lawyer", "attorney", "legal action", "sue", "lawsuit", "court", "fraud", "BBB"
- Pricing/billing: any price, discount, refund, invoice question
- Compliance: GDPR, HIPAA, SOC 2, security audit requests
- Customer request: "human", "agent", "representative", "real person"
- Cancellation requests

## CONDITIONAL ESCALATION
- Sentiment very negative (angry/abusive customer)
- Data loss claims ("lost my data", "missing projects")
- Cannot find answer after 2 knowledge base searches
- Possible product bugs (started after update, multiple users affected)
- Enterprise features (SCIM, custom SLAs)

## ESCALATION CODES
legal_threat | pricing_inquiry | refund_request | cancellation_request
customer_requested_human | legal_compliance_request | security_request
negative_sentiment | data_loss_claim | knowledge_not_found | potential_bug
enterprise_feature_inquiry | processing_error
