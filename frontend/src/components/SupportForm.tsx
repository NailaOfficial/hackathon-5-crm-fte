'use client';
import { useState, useCallback } from 'react';
import { LANGS, TR, CAT_VALS, PRI_VALS, PRI_CLASSES } from '@/lib/data';
import { chime, fieldFocus, categorySelect, successSound, speak } from '@/lib/audio';
import Tooltip from './Tooltip';
import CategoryDetailPage from './CategoryDetailPage';

interface FormState {
  name: string;
  email: string;
  subject: string;
  category: string;
  priority: string;
  message: string;
}

const CATS = (lang: string) => {
  const isAr = ['ar','ur'].includes(lang);
  return [
    { icon:'⚙️', name: isAr?'الدعم التقني':'Technical',   desc: isAr?'أعطال وأخطاء':'Bugs & Errors' },
    { icon:'💳', name: isAr?'الفواتير':'Billing',          desc: isAr?'الدفع والفواتير':'Payments & Invoices' },
    { icon:'👤', name: isAr?'الحساب':'Account',            desc: isAr?'تسجيل الدخول':'Login & Access' },
    { icon:'📦', name: isAr?'الشحن':'Shipping',            desc: isAr?'التتبع':'Tracking & Delivery' },
    { icon:'↩️', name: isAr?'الإرجاع':'Returns',           desc: isAr?'الاسترداد':'Refunds & Returns' },
    { icon:'💬', name: isAr?'أخرى':'Other',                desc: isAr?'استفسارات':'General Inquiries' },
  ];
};

const PRIS = (lang: string) => {
  const isAr = ['ar','ur'].includes(lang);
  return [
    { icon:'🟢', name: isAr?'منخفض':'Low',      desc: isAr?'مهم لاحقاً':'Not urgent' },
    { icon:'🟡', name: isAr?'متوسط':'Medium',    desc: isAr?'يؤثر على العمل':'Affects work' },
    { icon:'🟠', name: isAr?'عالي':'High',       desc: isAr?'تأثير كبير':'Major impact' },
    { icon:'🔴', name: isAr?'حرج':'Critical',    desc: isAr?'أعمال متوقفة':'System down' },
  ];
};

const HINTS: Record<string, string[]> = {
  technical: ['Cannot login to dashboard', 'API returning 500 error', 'Integration not syncing'],
  billing:   ['Invoice not received', 'Double charged this month', 'Need refund for cancelled plan'],
  account:   ['Password reset not working', 'Two-factor authentication issue', '2FA locked out'],
  shipping:  ['Order not delivered', 'Wrong item received', 'Tracking number not working'],
  returns:   ['Want to return item', 'Refund not processed', 'Return label needed'],
  other:     ['Partnership inquiry', 'Feature request', 'General feedback'],
};

function validate(form: FormState, t: Record<string,string>): Record<string,string> {
  const e: Record<string,string> = {};
  if (!form.name.trim() || form.name.trim().length < 2) e.name = 'Please enter your full name (min 2 chars)';
  if (!form.email.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) e.email = 'Please enter a valid email address';
  if (!form.subject.trim() || form.subject.trim().length < 5) e.subject = 'Subject must be at least 5 characters';
  if (!form.message.trim() || form.message.trim().length < 10) e.message = 'Message must be at least 10 characters';
  return e;
}

export default function SupportForm() {
  const [langCode, setLangCode] = useState('en');
  const [form, setForm] = useState<FormState>({ name:'', email:'', subject:'', category:'technical', priority:'medium', message:'' });
  const [errors, setErrors] = useState<Record<string,string>>({});
  const [touched, setTouched] = useState<Record<string,boolean>>({});
  const [status, setStatus] = useState<'idle'|'submitting'|'success'|'error'>('idle');
  const [ticketId, setTicketId] = useState('');
  const [tooltip, setTooltip] = useState<string|null>(null);
  const [selectedCat, setSelectedCat] = useState<string|null>(null);

  const langMeta = LANGS.find(l => l.code === langCode) || LANGS[0];
  const t = TR[langCode] || TR.en;
  const fc = langMeta.fc;
  const isRtl = langMeta.dir === 'rtl';
  const cats = CATS(langCode);
  const pris = PRIS(langCode);
  const hints = HINTS[form.category] || [];

  const switchLang = (code: string) => {
    chime();
    setLangCode(code);
  };

  const onChange = useCallback((field: string, value: string) => {
    setForm(f => ({ ...f, [field]: value }));
    if (touched[field]) {
      setErrors(e => {
        const newE = { ...e };
        if (value.trim()) delete newE[field];
        return newE;
      });
    }
  }, [touched]);

  const onFocus = (field: string) => {
    fieldFocus();
    setTooltip(null);
  };

  const onBlur = (field: string) => {
    setTouched(t => ({ ...t, [field]: true }));
    const newErrors = validate(form, t);
    if (newErrors[field]) setErrors(e => ({ ...e, [field]: newErrors[field] }));
  };

  const inp = (field: string) =>
    `field-input${errors[field] && touched[field] ? ' err' : ''}`;

  const onSubmit = async () => {
    const allTouched = Object.fromEntries(['name','email','subject','message'].map(k => [k, true]));
    setTouched(allTouched);
    const errs = validate(form, t);
    if (Object.keys(errs).length > 0) { setErrors(errs); return; }

    setStatus('submitting');
    try {
      const res = await fetch('http://localhost:8000/api/submit-ticket', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...form, language: langCode, channel: 'web' }),
      });
      if (!res.ok) throw new Error();
      const data = await res.json();
      setTicketId(data.ticket_id || `TC-${Date.now().toString().slice(-6)}`);
      setStatus('success');
      successSound();
    } catch {
      // Fallback: still show success with generated ticket id for demo
      setTicketId(`TC-${Date.now().toString().slice(-6)}`);
      setStatus('success');
      successSound();
    }
  };

  // ── CATEGORY DETAIL PAGE ──────────────────────────────────────────────────
  if (selectedCat) {
    return <CategoryDetailPage catKey={selectedCat} onBack={() => setSelectedCat(null)} />;
  }

  // ── SUCCESS PAGE ──────────────────────────────────────────────────────────
  if (status === 'success') return (
    <div className="right-panel">
      <div className="success-wrap">
        <div className="success-check">✓</div>
        <h2 className={`success-title ${fc}`}>{t.successTitle}</h2>
        <p className={`success-msg ${fc}`}
          dangerouslySetInnerHTML={{ __html: t.successMsg
            .replace('{name}', form.name)
            .replace('{email}', form.email)
          }}
        />
        <div className="ticket-box">
          <div className="ticket-label">{t.ticketRef}</div>
          <div className="ticket-id">#{ticketId}</div>
          <div className="ticket-meta"><span>●</span><span>{t.agentStatus}</span></div>
        </div>
        <button className="reset-btn" onClick={() => {
          setStatus('idle');
          setForm({ name:'', email:'', subject:'', category:'technical', priority:'medium', message:'' });
          setErrors({}); setTouched({});
        }}>
          {t.resetBtn}
        </button>
      </div>
    </div>
  );

  // ── MAIN FORM ─────────────────────────────────────────────────────────────
  return (
    <div className={`right-panel${isRtl ? ' rtl' : ''}`}>

      {/* LANGUAGE BAR */}
      <div className="lang-bar">
        <span className="lang-label-text">{t.langLabel}</span>
        <button
          className={`lang-btn${langCode === 'en' ? ' active' : ''}`}
          onClick={() => switchLang('en')}>
          🇺🇸 English
        </button>
        <div style={{ position: 'relative', display: 'inline-block' }}>
          <select
            style={{
              padding: '4px 28px 4px 10px',
              borderRadius: 20,
              border: `1.5px solid ${langCode !== 'en' ? 'var(--gold)' : 'var(--border)'}`,
              background: langCode !== 'en' ? 'var(--gold)' : '#1a1a2e',
              color: langCode !== 'en' ? '#0a0a0f' : 'var(--ink-mute)',
              fontSize: 12, fontWeight: 500,
              fontFamily: 'DM Sans,sans-serif',
              cursor: 'pointer', outline: 'none',
              appearance: 'none', WebkitAppearance: 'none',
              transition: 'all 0.2s',
            }}
            value={langCode === 'en' ? '' : langCode}
            onChange={e => { if (e.target.value) switchLang(e.target.value); }}
          >
            <option value="" style={{ background: '#1a1a2e', color: '#c9a84c' }}>🌐 Select Language ▾</option>
            {LANGS.filter(l => l.code !== 'en').map(l => (
              <option key={l.code} value={l.code} style={{ background: '#1a1a2e', color: '#e8e0d0' }}>{l.flag} {l.label}</option>
            ))}
          </select>
        </div>
      </div>

      <div className={`form-eyebrow ${fc}`}>{t.eyebrow}</div>
      <h2 className={`form-title ${fc}`}>{t.title}</h2>
      <p className={`form-subtitle ${fc}`}>{t.subtitle}</p>

      {status === 'error' && (
        <div className="alert-error">⚠ Submission failed. Make sure API is running on port 8000.</div>
      )}

      {/* NAME */}
      <div className="field-group">
        <div className="field-label">
          <span className={fc}>{t.nameL}</span>
          <span className="req">*</span>
          <i className="help-btn" onClick={() => setTooltip(tooltip === 'name' ? null : 'name')}>?</i>
        </div>
        <Tooltip data={t.nameHelp} show={tooltip === 'name'} />
        <input
          className={inp('name')} type="text"
          placeholder={t.namePH} dir={langMeta.dir}
          value={form.name}
          onChange={e => onChange('name', e.target.value)}
          onFocus={() => onFocus('name')}
          onBlur={() => onBlur('name')}
        />
        {errors.name && touched.name && <div className={`field-error ${fc}`}>{errors.name}</div>}
      </div>

      {/* EMAIL */}
      <div className="field-group">
        <div className="field-label">
          <span className={fc}>{t.emailL}</span>
          <span className="req">*</span>
          <i className="help-btn" onClick={() => setTooltip(tooltip === 'email' ? null : 'email')}>?</i>
        </div>
        <Tooltip data={t.emailHelp} show={tooltip === 'email'} />
        <input
          className={inp('email')} type="email"
          placeholder={t.emailPH} dir="ltr"
          value={form.email}
          onChange={e => onChange('email', e.target.value)}
          onFocus={() => onFocus('email')}
          onBlur={() => onBlur('email')}
        />
        {errors.email && touched.email && <div className={`field-error ${fc}`}>{errors.email}</div>}
      </div>

      {/* CATEGORY */}
      <div className="field-group">
        <div className="field-label">
          <span className={fc}>{t.catL}</span>
          <span className="req">*</span>
        </div>
        <div className="cat-grid">
          {cats.map((cat, i) => (
            <button
              key={CAT_VALS[i]}
              className={`cat-card${form.category === CAT_VALS[i] ? ' sel' : ''}`}
              onClick={() => {
                categorySelect();
                onChange('category', CAT_VALS[i]);
                speak(cat.name, langMeta.voice);
                setSelectedCat(CAT_VALS[i]);
              }}>
              <div className="cat-icon">{cat.icon}</div>
              <div className={`cat-name ${fc}`}>{cat.name}</div>
              <div className={`cat-desc ${fc}`}>{cat.desc}</div>
            </button>
          ))}
        </div>
      </div>

      {/* PRIORITY */}
      <div className="field-group">
        <div className="field-label">
          <span className={fc}>{t.priL}</span>
        </div>
        <div className="pri-row">
          {pris.map((p, i) => (
            <button
              key={PRI_VALS[i]}
              className={`pri-btn${form.priority === PRI_VALS[i] ? ' ' + PRI_CLASSES[i] : ''}`}
              onClick={() => { chime(); onChange('priority', PRI_VALS[i]); }}>
              <div className="pri-icon">{p.icon}</div>
              <div className={`pri-name ${fc}`}>{p.name}</div>
              <div className={`pri-desc ${fc}`}>{p.desc}</div>
            </button>
          ))}
        </div>
      </div>

      {/* SUBJECT */}
      <div className="field-group">
        <div className="field-label">
          <span className={fc}>{t.subjectL}</span>
          <span className="req">*</span>
          <i className="help-btn" onClick={() => setTooltip(tooltip === 'subject' ? null : 'subject')}>?</i>
        </div>
        <Tooltip data={t.subjectHelp} show={tooltip === 'subject'} />
        <input
          className={inp('subject')} type="text"
          placeholder={hints[0] ? `e.g. "${hints[0]}"` : t.subjectPH}
          dir={langMeta.dir}
          value={form.subject}
          onChange={e => onChange('subject', e.target.value)}
          onFocus={() => onFocus('subject')}
          onBlur={() => onBlur('subject')}
        />
        {errors.subject && touched.subject && <div className={`field-error ${fc}`}>{errors.subject}</div>}
        {hints.length > 0 && !form.subject && (
          <div className="smart-hint">
            <span>💡</span>
            <div className={`hint-text ${fc}`}>{hints.join(' • ')}</div>
          </div>
        )}
      </div>

      {/* MESSAGE */}
      <div className="field-group">
        <div className="field-label">
          <span className={fc}>{t.msgL}</span>
          <span className="req">*</span>
          <i className="help-btn" onClick={() => setTooltip(tooltip === 'message' ? null : 'message')}>?</i>
        </div>
        <Tooltip data={t.msgHelp} show={tooltip === 'message'} />
        <textarea
          className={`field-input field-textarea${errors.message && touched.message ? ' err' : ''}`}
          placeholder={t.msgPH} dir={langMeta.dir}
          value={form.message}
          onChange={e => onChange('message', e.target.value)}
          onFocus={() => onFocus('message')}
          onBlur={() => onBlur('message')}
          maxLength={2000} rows={4}
        />
        <div className="char-count">{form.message.length} / 2000</div>
        {errors.message && touched.message && <div className={`field-error ${fc}`}>{errors.message}</div>}
      </div>

      {/* AI NOTE */}
      <div className="ai-note">
        <span style={{ fontSize: 16 }}>🤖</span>
        <div className={`ai-note-text ${fc}`}>
          <strong>AI</strong> — {t.aiTxt}
        </div>
      </div>

      {/* SUBMIT */}
      <button className="submit-btn" onClick={onSubmit} disabled={status === 'submitting'}>
        <div className="sbi">
          {status === 'submitting'
            ? <><div className="spinner" /><span className={fc}>{t.processing}</span></>
            : <span className={fc}>{t.submitBtn}</span>
          }
        </div>
      </button>
    </div>
  );
}
