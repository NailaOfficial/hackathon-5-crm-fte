-- Migration: 002_add_seed_data
-- Created: 2026-02-22
-- Description: Seed initial data for testing

-- ─── SEED CUSTOMERS ──────────────────────────────────────────────────────────
INSERT INTO customers (name, email, phone, language, company, plan) VALUES
('Ahmed Khan', 'ahmed.khan@techcorp.io', '+92-300-1234567', 'ur', 'TechCorp', 'enterprise'),
('Sarah Johnson', 'sarah.j@startup.com', '+1-415-555-0101', 'en', 'StartupXYZ', 'pro'),
('Mohammed Ali', 'm.ali@business.ae', '+971-50-1234567', 'ar', 'Dubai Tech', 'pro'),
('Li Wei', 'li.wei@company.cn', '+86-138-0013-8000', 'zh', 'Shanghai Co', 'starter'),
('Maria Garcia', 'maria.g@empresa.es', '+34-600-123-456', 'es', 'Empresa SA', 'starter')
ON CONFLICT (email) DO NOTHING;

-- ─── SEED TICKETS ────────────────────────────────────────────────────────────
INSERT INTO tickets (id, name, email, subject, message, category, priority, status, channel, ai_response, satisfaction_score) VALUES
('TC-SEED01', 'Ahmed Khan', 'ahmed.khan@techcorp.io', 'API integration not working', 'Getting 401 error when calling the REST API with valid credentials.', 'technical', 'high', 'resolved', 'web', 'Issue identified as expired API key. Please regenerate from Settings > API Keys.', 5),
('TC-SEED02', 'Sarah Johnson', 'sarah.j@startup.com', 'Invoice missing for November', 'Did not receive November invoice. Need for tax purposes.', 'billing', 'medium', 'resolved', 'email', 'Invoice TC-INV-2025-11 has been resent to sarah.j@startup.com.', 5),
('TC-SEED03', 'Mohammed Ali', 'm.ali@business.ae', 'Cannot access dashboard after password reset', 'Reset password but still getting login error on dashboard.', 'account', 'critical', 'resolved', 'whatsapp', 'Cache cleared and session reset. Please try logging in with incognito mode.', 4),
('TC-SEED04', 'Li Wei', 'li.wei@company.cn', 'Order TC-ORD-789 not delivered', 'Order placed 5 days ago, no tracking update since day 1.', 'shipping', 'high', 'open', 'web', 'Contacted carrier DHL. Package delayed at customs. Expected delivery in 2 days.', NULL),
('TC-SEED05', 'Maria Garcia', 'maria.g@empresa.es', 'Want to return defective product', 'Product stopped working after 2 days. Need return label.', 'returns', 'medium', 'open', 'email', 'Return authorized. Label sent to maria.g@empresa.es. Refund in 5 business days.', NULL)
ON CONFLICT (id) DO NOTHING;
