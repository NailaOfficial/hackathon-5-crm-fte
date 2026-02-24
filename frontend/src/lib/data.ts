// ─── LANGUAGES ────────────────────────────────────────────────────────────────
export const LANGS = [
  { code:'en', flag:'🇺🇸', label:'English',    dir:'ltr', voice:'en-US', fc:''     },
  { code:'ur', flag:'🇵🇰', label:'اردو',        dir:'rtl', voice:'ur-PK', fc:'fc-ur'},
  { code:'ar', flag:'🇸🇦', label:'العربية',     dir:'rtl', voice:'ar-SA', fc:'fc-ar'},
  { code:'zh', flag:'🇨🇳', label:'中文',         dir:'ltr', voice:'zh-CN', fc:'fc-zh'},
  { code:'es', flag:'🇪🇸', label:'Español',     dir:'ltr', voice:'es-ES', fc:''     },
  { code:'fr', flag:'🇫🇷', label:'Français',    dir:'ltr', voice:'fr-FR', fc:''     },
  { code:'de', flag:'🇩🇪', label:'Deutsch',     dir:'ltr', voice:'de-DE', fc:''     },
  { code:'hi', flag:'🇮🇳', label:'हिंदी',        dir:'ltr', voice:'hi-IN', fc:''     },
  { code:'ja', flag:'🇯🇵', label:'日本語',        dir:'ltr', voice:'ja-JP', fc:'fc-ja'},
  { code:'pt', flag:'🇧🇷', label:'Português',   dir:'ltr', voice:'pt-BR', fc:''     },
];

// ─── TRANSLATIONS ──────────────────────────────────────────────────────────────
export const TR: Record<string, Record<string, string>> = {
  en: {
    langLabel:'Language:',eyebrow:'INTELLIGENT SUPPORT SYSTEM',
    title:'How can we help you today?',subtitle:'Our AI agent will review your request and respond within seconds.',
    nameL:'Full Name',namePH:'Enter your full name',
    emailL:'Email Address',emailPH:'your@email.com',
    catL:'Support Category',priL:'Priority Level',
    subjectL:'Subject',subjectPH:'Briefly describe your issue',
    msgL:'Message',msgPH:'Describe your issue in detail...',
    aiTxt:'Your message will be processed by our AI within 3 seconds. For complex issues, a human agent will follow up.',
    submitBtn:'🚀  Submit Support Request',processing:'Processing...',
    successTitle:'Request Submitted Successfully!',
    successMsg:'Thank you, <strong>{name}</strong>! We\'ve received your support request and will contact you at <strong>{email}</strong>.',
    ticketRef:'Ticket Reference',agentStatus:'● AI Agent Processing',resetBtn:'Submit Another Request',
    nameHelp:'Please enter your full legal name as it appears on your account.',
    emailHelp:'We\'ll send updates to this email. Please ensure it\'s correct.',
    subjectHelp:'A clear subject helps us route your request to the right team.',
    msgHelp:'Include error codes, screenshots descriptions, and steps to reproduce.',
  },
  ur: {
    langLabel:'زبان:',eyebrow:'ذہین سپورٹ سسٹم',
    title:'آج ہم آپ کی کیسے مدد کر سکتے ہیں؟',subtitle:'ہمارا AI ایجنٹ آپ کی درخواست کا جائزہ لے گا اور چند سیکنڈ میں جواب دے گا۔',
    nameL:'پورا نام',namePH:'اپنا پورا نام درج کریں',
    emailL:'ای میل پتہ',emailPH:'آپ@ای میل.کام',
    catL:'سپورٹ کیٹیگری',priL:'ترجیحی سطح',
    subjectL:'موضوع',subjectPH:'اپنا مسئلہ مختصراً بیان کریں',
    msgL:'پیغام',msgPH:'اپنا مسئلہ تفصیل سے بیان کریں...',
    aiTxt:'آپ کا پیغام 3 سیکنڈ میں AI کے ذریعے پروسیس کیا جائے گا۔',
    submitBtn:'🚀  درخواست جمع کروائیں',processing:'پروسیسنگ...',
    successTitle:'درخواست کامیابی سے جمع ہو گئی!',
    successMsg:'شکریہ، <strong>{name}</strong>! ہم نے آپ کی درخواست موصول کر لی ہے اور <strong>{email}</strong> پر رابطہ کریں گے۔',
    ticketRef:'ٹکٹ حوالہ',agentStatus:'● AI ایجنٹ پروسیسنگ',resetBtn:'نئی درخواست جمع کروائیں',
    nameHelp:'براہ کرم اپنا پورا نام درج کریں جیسا کہ آپ کے اکاؤنٹ پر ہے۔',
    emailHelp:'ہم اس ای میل پر اپڈیٹس بھیجیں گے۔ براہ کرم یقینی بنائیں کہ یہ درست ہے۔',
    subjectHelp:'واضح موضوع ہمیں آپ کی درخواست صحیح ٹیم کو بھیجنے میں مدد دیتا ہے۔',
    msgHelp:'غلطی کوڈ، اسکرین شاٹ کی تفصیل اور مسئلہ دوبارہ پیش آنے کے اقدامات شامل کریں۔',
  },
  ar: {
    langLabel:'اللغة:',eyebrow:'نظام الدعم الذكي',
    title:'كيف يمكننا مساعدتك اليوم؟',subtitle:'سيراجع وكيل الذكاء الاصطناعي طلبك ويرد في غضون ثوانٍ.',
    nameL:'الاسم الكامل',namePH:'أدخل اسمك الكامل',
    emailL:'البريد الإلكتروني',emailPH:'بريدك@مثال.com',
    catL:'فئة الدعم',priL:'مستوى الأولوية',
    subjectL:'الموضوع',subjectPH:'صف مشكلتك باختصار',
    msgL:'الرسالة',msgPH:'صف مشكلتك بالتفصيل...',
    aiTxt:'ستتم معالجة رسالتك بواسطة الذكاء الاصطناعي في غضون 3 ثوانٍ.',
    submitBtn:'🚀  إرسال طلب الدعم',processing:'جارٍ المعالجة...',
    successTitle:'تم إرسال الطلب بنجاح!',
    successMsg:'شكراً، <strong>{name}</strong>! لقد استلمنا طلبك وسنتواصل معك على <strong>{email}</strong>.',
    ticketRef:'رقم التذكرة',agentStatus:'● وكيل الذكاء الاصطناعي يعالج',resetBtn:'إرسال طلب جديد',
    nameHelp:'الرجاء إدخال اسمك الكامل كما يظهر في حسابك.',
    emailHelp:'سنرسل التحديثات إلى هذا البريد الإلكتروني.',
    subjectHelp:'الموضوع الواضح يساعدنا في توجيه طلبك للفريق المناسب.',
    msgHelp:'أضف رموز الخطأ ووصف لقطات الشاشة وخطوات إعادة الإنتاج.',
  },
  zh: {
    langLabel:'语言：',eyebrow:'智能支持系统',
    title:'今天我们能为您做什么？',subtitle:'我们的AI助手将在几秒钟内审核并回复您的请求。',
    nameL:'姓名',namePH:'请输入您的全名',
    emailL:'电子邮件',emailPH:'您的邮箱@example.com',
    catL:'支持类别',priL:'优先级',
    subjectL:'主题',subjectPH:'简要描述您的问题',
    msgL:'消息',msgPH:'详细描述您的问题...',
    aiTxt:'您的消息将在3秒内由AI处理。复杂问题将由人工客服跟进。',
    submitBtn:'🚀  提交支持请求',processing:'处理中...',
    successTitle:'请求提交成功！',
    successMsg:'谢谢，<strong>{name}</strong>！我们已收到您的支持请求，将发送确认至 <strong>{email}</strong>。',
    ticketRef:'工单编号',agentStatus:'● AI助手处理中',resetBtn:'提交新请求',
    nameHelp:'请输入您账户上显示的全名。',
    emailHelp:'我们将向此邮件发送更新通知，请确保正确。',
    subjectHelp:'清晰的主题有助于我们将请求路由到正确的团队。',
    msgHelp:'请包含错误代码、截图描述和重现步骤。',
  },
  es: {
    langLabel:'Idioma:',eyebrow:'SISTEMA DE SOPORTE INTELIGENTE',
    title:'¿Cómo podemos ayudarte hoy?',subtitle:'Nuestro agente de IA revisará su solicitud y responderá en segundos.',
    nameL:'Nombre Completo',namePH:'Ingresa tu nombre completo',
    emailL:'Correo Electrónico',emailPH:'tu@correo.com',
    catL:'Categoría de Soporte',priL:'Nivel de Prioridad',
    subjectL:'Asunto',subjectPH:'Describe brevemente tu problema',
    msgL:'Mensaje',msgPH:'Describe tu problema en detalle...',
    aiTxt:'Tu mensaje será procesado por nuestra IA en 3 segundos.',
    submitBtn:'🚀  Enviar Solicitud de Soporte',processing:'Procesando...',
    successTitle:'¡Solicitud Enviada con Éxito!',
    successMsg:'Gracias, <strong>{name}</strong>! Hemos recibido tu solicitud y nos contactaremos en <strong>{email}</strong>.',
    ticketRef:'Referencia del Ticket',agentStatus:'● Agente IA Procesando',resetBtn:'Enviar Otra Solicitud',
    nameHelp:'Por favor ingresa tu nombre completo como aparece en tu cuenta.',
    emailHelp:'Enviaremos actualizaciones a este correo. Asegúrate de que sea correcto.',
    subjectHelp:'Un asunto claro nos ayuda a dirigir tu solicitud al equipo correcto.',
    msgHelp:'Incluye códigos de error, descripciones de capturas y pasos para reproducir.',
  },
  fr: {
    langLabel:'Langue:',eyebrow:'SYSTÈME DE SUPPORT INTELLIGENT',
    title:'Comment pouvons-nous vous aider aujourd\'hui?',subtitle:'Notre agent IA examinera votre demande et répondra en quelques secondes.',
    nameL:'Nom Complet',namePH:'Entrez votre nom complet',
    emailL:'Adresse Email',emailPH:'votre@email.com',
    catL:'Catégorie de Support',priL:'Niveau de Priorité',
    subjectL:'Sujet',subjectPH:'Décrivez brièvement votre problème',
    msgL:'Message',msgPH:'Décrivez votre problème en détail...',
    aiTxt:'Votre message sera traité par notre IA en 3 secondes.',
    submitBtn:'🚀  Soumettre la Demande',processing:'Traitement...',
    successTitle:'Demande soumise avec succès!',
    successMsg:'Merci, <strong>{name}</strong>! Nous avons reçu votre demande et vous contacterons à <strong>{email}</strong>.',
    ticketRef:'Référence du Ticket',agentStatus:'● Agent IA en traitement',resetBtn:'Soumettre une autre demande',
    nameHelp:'Veuillez entrer votre nom complet tel qu\'il apparaît sur votre compte.',
    emailHelp:'Nous enverrons les mises à jour à cet email.',
    subjectHelp:'Un sujet clair nous aide à diriger votre demande.',
    msgHelp:'Incluez les codes d\'erreur, descriptions de captures et étapes de reproduction.',
  },
  de: {
    langLabel:'Sprache:',eyebrow:'INTELLIGENTES SUPPORT-SYSTEM',
    title:'Wie können wir Ihnen heute helfen?',subtitle:'Unser KI-Agent prüft Ihre Anfrage und antwortet innerhalb von Sekunden.',
    nameL:'Vollständiger Name',namePH:'Geben Sie Ihren vollständigen Namen ein',
    emailL:'E-Mail-Adresse',emailPH:'ihre@email.de',
    catL:'Support-Kategorie',priL:'Prioritätsstufe',
    subjectL:'Betreff',subjectPH:'Beschreiben Sie kurz Ihr Problem',
    msgL:'Nachricht',msgPH:'Beschreiben Sie Ihr Problem ausführlich...',
    aiTxt:'Ihre Nachricht wird innerhalb von 3 Sekunden von unserer KI verarbeitet.',
    submitBtn:'🚀  Support-Anfrage senden',processing:'Verarbeitung...',
    successTitle:'Anfrage erfolgreich eingereicht!',
    successMsg:'Vielen Dank, <strong>{name}</strong>! Wir haben Ihre Anfrage erhalten und werden uns unter <strong>{email}</strong> melden.',
    ticketRef:'Ticket-Referenz',agentStatus:'● KI-Agent verarbeitet',resetBtn:'Weitere Anfrage stellen',
    nameHelp:'Bitte geben Sie Ihren vollständigen Namen ein.',
    emailHelp:'Wir senden Updates an diese E-Mail.',
    subjectHelp:'Ein klarer Betreff hilft uns, Ihre Anfrage weiterzuleiten.',
    msgHelp:'Fügen Sie Fehlercodes, Screenshot-Beschreibungen und Reproduktionsschritte ein.',
  },
  hi: {
    langLabel:'भाषा:',eyebrow:'बुद्धिमान सहायता प्रणाली',
    title:'आज हम आपकी कैसे मदद कर सकते हैं?',subtitle:'हमारा AI एजेंट आपके अनुरोध की समीक्षा करेगा और कुछ ही सेकंड में जवाब देगा।',
    nameL:'पूरा नाम',namePH:'अपना पूरा नाम दर्ज करें',
    emailL:'ईमेल पता',emailPH:'आपका@ईमेल.com',
    catL:'सहायता श्रेणी',priL:'प्राथमिकता स्तर',
    subjectL:'विषय',subjectPH:'अपनी समस्या का संक्षेप में वर्णन करें',
    msgL:'संदेश',msgPH:'अपनी समस्या का विस्तृत विवरण दें...',
    aiTxt:'आपका संदेश 3 सेकंड में हमारी AI द्वारा प्रोसेस किया जाएगा।',
    submitBtn:'🚀  सहायता अनुरोध सबमिट करें',processing:'प्रोसेसिंग...',
    successTitle:'अनुरोध सफलतापूर्वक सबमिट हुआ!',
    successMsg:'धन्यवाद, <strong>{name}</strong>! हमें आपका अनुरोध मिल गया है और हम <strong>{email}</strong> पर संपर्क करेंगे।',
    ticketRef:'टिकट संदर्भ',agentStatus:'● AI एजेंट प्रोसेसिंग',resetBtn:'नया अनुरोध सबमिट करें',
    nameHelp:'कृपया अपना पूरा नाम दर्ज करें।',
    emailHelp:'हम इस ईमेल पर अपडेट भेजेंगे।',
    subjectHelp:'स्पष्ट विषय हमें आपका अनुरोध सही टीम को भेजने में मदद करता है।',
    msgHelp:'त्रुटि कोड, स्क्रीनशॉट विवरण और पुनः उत्पन्न करने के चरण शामिल करें।',
  },
  ja: {
    langLabel:'言語：',eyebrow:'インテリジェントサポートシステム',
    title:'本日はどのようなご用件ですか？',subtitle:'AIエージェントがリクエストを確認し、数秒以内に返信します。',
    nameL:'氏名',namePH:'氏名を入力してください',
    emailL:'メールアドレス',emailPH:'your@email.com',
    catL:'サポートカテゴリ',priL:'優先度',
    subjectL:'件名',subjectPH:'問題を簡潔に説明してください',
    msgL:'メッセージ',msgPH:'問題を詳しく説明してください...',
    aiTxt:'メッセージは3秒以内にAIによって処理されます。',
    submitBtn:'🚀  サポートリクエストを送信',processing:'処理中...',
    successTitle:'リクエストが正常に送信されました！',
    successMsg:'ありがとうございます、<strong>{name}</strong>様！リクエストを受け取りました。<strong>{email}</strong>にご連絡します。',
    ticketRef:'チケット番号',agentStatus:'● AIエージェント処理中',resetBtn:'新しいリクエストを送信',
    nameHelp:'アカウントに登録されているお名前を入力してください。',
    emailHelp:'このメールにアップデートをお送りします。',
    subjectHelp:'明確な件名はリクエストを適切なチームに転送するのに役立ちます。',
    msgHelp:'エラーコード、スクリーンショットの説明、再現手順を含めてください。',
  },
  pt: {
    langLabel:'Idioma:',eyebrow:'SISTEMA DE SUPORTE INTELIGENTE',
    title:'Como podemos ajudá-lo hoje?',subtitle:'Nosso agente de IA revisará sua solicitação e responderá em segundos.',
    nameL:'Nome Completo',namePH:'Digite seu nome completo',
    emailL:'Endereço de Email',emailPH:'seu@email.com',
    catL:'Categoria de Suporte',priL:'Nível de Prioridade',
    subjectL:'Assunto',subjectPH:'Descreva brevemente seu problema',
    msgL:'Mensagem',msgPH:'Descreva seu problema em detalhes...',
    aiTxt:'Sua mensagem será processada por nossa IA em 3 segundos.',
    submitBtn:'🚀  Enviar Solicitação de Suporte',processing:'Processando...',
    successTitle:'Solicitação Enviada com Sucesso!',
    successMsg:'Obrigado, <strong>{name}</strong>! Recebemos sua solicitação e entraremos em contato em <strong>{email}</strong>.',
    ticketRef:'Referência do Ticket',agentStatus:'● Agente IA Processando',resetBtn:'Enviar Outra Solicitação',
    nameHelp:'Por favor, insira seu nome completo como aparece em sua conta.',
    emailHelp:'Enviaremos atualizações para este email.',
    subjectHelp:'Um assunto claro nos ajuda a direcionar sua solicitação.',
    msgHelp:'Inclua códigos de erro, descrições de capturas e etapas para reproduzir.',
  },
};

// ─── CATEGORY VALUES & DETAILS ────────────────────────────────────────────────
export const CAT_VALS = ['technical','billing','account','shipping','returns','other'];
export const PRI_VALS = ['low','medium','high','critical'];
export const PRI_CLASSES = ['low-sel','med-sel','hi-sel','crit-sel'];

export const CAT_DETAILS: Record<string, {
  hero: { icon: string; tag: string; title: string; desc: string; badge: string; color: string };
  features: { icon: string; title: string; desc: string }[];
  process: { title: string; desc: string }[];
  stats: { val: string; lbl: string }[];
  cta: { title: string; desc: string; btn: string };
}> = {
  technical: {
    hero: { icon:'⚙️', tag:'TECHNICAL SUPPORT', title:'Technical Issue\nResolution', desc:'Our AI-powered technical support team resolves 94% of issues in under 3 minutes.', badge:'● Technical AI Online', color:'#3b82f6' },
    features: [
      { icon:'🔧', title:'Diagnostic Engine', desc:'Automated system diagnostics identify root causes in milliseconds.' },
      { icon:'📊', title:'Real-time Monitoring', desc:'Continuous monitoring of your account and services.' },
      { icon:'🤖', title:'AI Resolution', desc:'Machine learning models trained on 10M+ support tickets.' },
      { icon:'👨‍💻', title:'Expert Escalation', desc:'Seamless handoff to senior engineers when needed.' },
    ],
    process: [
      { title:'Automated Triage', desc:'AI analyzes your issue and categorizes severity within 500ms.' },
      { title:'Solution Matching', desc:'System searches knowledge base for similar resolved cases.' },
      { title:'Guided Resolution', desc:'Step-by-step instructions tailored to your specific setup.' },
      { title:'Verification & Follow-up', desc:'Automated checks confirm resolution; agent follows up if unresolved.' },
    ],
    stats: [
      { val:'94%', lbl:'First Contact Resolution' },
      { val:'<3min', lbl:'Average Handle Time' },
      { val:'99.9%', lbl:'System Uptime' },
      { val:'24/7', lbl:'Availability' },
    ],
    cta: { title:'Ready to resolve your technical issue?', desc:'Our AI agent is standing by.', btn:'Submit Technical Request' },
  },
  billing: {
    hero: { icon:'💳', tag:'BILLING SUPPORT', title:'Billing &\nPayment Help', desc:'Secure, fast resolution for all billing inquiries with bank-level encryption.', badge:'● Billing AI Online', color:'#10b981' },
    features: [
      { icon:'🔒', title:'Bank-Level Security', desc:'256-bit encryption protects all payment data.' },
      { icon:'⚡', title:'Instant Refunds', desc:'Eligible refunds processed within 2-5 business days.' },
      { icon:'📋', title:'Invoice Management', desc:'Access, download, and dispute any invoice easily.' },
      { icon:'🔄', title:'Auto-Reconciliation', desc:'AI matches payments and resolves discrepancies automatically.' },
    ],
    process: [
      { title:'Account Verification', desc:'Secure identity verification to protect your financial data.' },
      { title:'Issue Identification', desc:'AI scans billing records to identify the specific discrepancy.' },
      { title:'Resolution Processing', desc:'Automated adjustment or refund processing initiated.' },
      { title:'Confirmation', desc:'Email confirmation sent with transaction details.' },
    ],
    stats: [
      { val:'2-5d', lbl:'Refund Processing' },
      { val:'100%', lbl:'Secure Transactions' },
      { val:'<2min', lbl:'Query Resolution' },
      { val:'$0', lbl:'Hidden Fees' },
    ],
    cta: { title:'Billing issue? We\'ll fix it fast.', desc:'Secure resolution guaranteed.', btn:'Submit Billing Request' },
  },
  account: {
    hero: { icon:'👤', tag:'ACCOUNT SUPPORT', title:'Account &\nAccess Management', desc:'Comprehensive account support with identity verification and access recovery.', badge:'● Account AI Online', color:'#8b5cf6' },
    features: [
      { icon:'🔑', title:'Access Recovery', desc:'Regain access to your account in minutes with AI verification.' },
      { icon:'🛡️', title:'Security Hardening', desc:'AI-driven security recommendations for your account.' },
      { icon:'⚙️', title:'Profile Management', desc:'Update account details with guided, secure workflows.' },
      { icon:'📱', title:'Multi-Factor Setup', desc:'Enable advanced authentication with step-by-step guidance.' },
    ],
    process: [
      { title:'Identity Verification', desc:'Multi-factor identity check ensures account security.' },
      { title:'Access Restoration', desc:'Secure account access restored through verified channels.' },
      { title:'Security Audit', desc:'AI scans for vulnerabilities and suspicious activity.' },
      { title:'Prevention Setup', desc:'Configure preventive measures to avoid future issues.' },
    ],
    stats: [
      { val:'<5min', lbl:'Access Recovery' },
      { val:'99.8%', lbl:'Verification Success' },
      { val:'0', lbl:'Data Breaches' },
      { val:'24/7', lbl:'Security Monitoring' },
    ],
    cta: { title:'Account issue? We secure it instantly.', desc:'Your data is protected.', btn:'Submit Account Request' },
  },
  shipping: {
    hero: { icon:'📦', tag:'SHIPPING SUPPORT', title:'Shipping &\nDelivery Tracking', desc:'Real-time tracking and proactive delivery management for all orders.', badge:'● Shipping AI Online', color:'#f59e0b' },
    features: [
      { icon:'📍', title:'Live Tracking', desc:'Real-time GPS tracking for all shipments worldwide.' },
      { icon:'📧', title:'Proactive Alerts', desc:'Automated notifications for every status change.' },
      { icon:'🔄', title:'Rerouting', desc:'AI can redirect packages to alternate addresses or pickup points.' },
      { icon:'🌍', title:'Global Coverage', desc:'Support for 180+ countries with local carrier integration.' },
    ],
    process: [
      { title:'Order Verification', desc:'Confirm order details and shipping address accuracy.' },
      { title:'Carrier Contact', desc:'AI directly contacts carrier APIs for real-time status.' },
      { title:'Issue Resolution', desc:'Lost or delayed packages escalated to carrier claims team.' },
      { title:'Delivery Confirmation', desc:'Signature capture or photo confirmation on delivery.' },
    ],
    stats: [
      { val:'98.5%', lbl:'On-Time Delivery' },
      { val:'180+', lbl:'Countries Covered' },
      { val:'<1hr', lbl:'Issue Resolution' },
      { val:'24/7', lbl:'Tracking Support' },
    ],
    cta: { title:'Track or resolve a shipping issue?', desc:'Real-time carrier data available.', btn:'Submit Shipping Request' },
  },
  returns: {
    hero: { icon:'↩️', tag:'RETURNS SUPPORT', title:'Returns &\nRefund Processing', desc:'Hassle-free returns with AI-powered eligibility checks and instant approvals.', badge:'● Returns AI Online', color:'#ef4444' },
    features: [
      { icon:'✅', title:'Instant Eligibility', desc:'AI checks return eligibility against policy in milliseconds.' },
      { icon:'📸', title:'Photo Verification', desc:'Upload photos for damage claims with automated assessment.' },
      { icon:'🏷️', title:'Label Generation', desc:'Pre-paid return labels generated and emailed instantly.' },
      { icon:'💰', title:'Fast Refunds', desc:'Refunds initiated upon label scan at carrier facility.' },
    ],
    process: [
      { title:'Eligibility Check', desc:'AI verifies order details against return policy automatically.' },
      { title:'Return Authorization', desc:'Instant RMA number issued for eligible items.' },
      { title:'Label & Packaging', desc:'Return label emailed; packaging instructions provided.' },
      { title:'Refund Processing', desc:'Refund initiated 24hrs after carrier receives item.' },
    ],
    stats: [
      { val:'30-day', lbl:'Return Window' },
      { val:'<24hr', lbl:'Refund Initiation' },
      { val:'95%', lbl:'Approval Rate' },
      { val:'Free', lbl:'Return Shipping' },
    ],
    cta: { title:'Need to return something?', desc:'Fast, hassle-free returns guaranteed.', btn:'Submit Return Request' },
  },
  other: {
    hero: { icon:'💬', tag:'GENERAL SUPPORT', title:'General\nInquiries', desc:'For any question not covered by our standard categories, our AI handles it all.', badge:'● Support AI Online', color:'#6b7280' },
    features: [
      { icon:'🤖', title:'Universal AI', desc:'Trained on comprehensive knowledge base for any question.' },
      { icon:'🔀', title:'Smart Routing', desc:'AI routes complex queries to specialist teams automatically.' },
      { icon:'📚', title:'Knowledge Base', desc:'Access to 50,000+ articles and solutions instantly.' },
      { icon:'🌐', title:'Multilingual', desc:'Support in 10 languages with native-level understanding.' },
    ],
    process: [
      { title:'Request Analysis', desc:'AI analyzes query intent and identifies best resolution path.' },
      { title:'Knowledge Search', desc:'Comprehensive search of documentation and past resolutions.' },
      { title:'Response Generation', desc:'Personalized response crafted for your specific situation.' },
      { title:'Follow-up', desc:'Satisfaction check 24hrs after resolution.' },
    ],
    stats: [
      { val:'50K+', lbl:'Knowledge Articles' },
      { val:'10', lbl:'Languages Supported' },
      { val:'4.9/5', lbl:'Satisfaction Score' },
      { val:'<3s', lbl:'AI Response Time' },
    ],
    cta: { title:'Any question, any time.', desc:'Our AI handles it all, 24/7.', btn:'Submit General Request' },
  },
};

// ─── TICKERS ──────────────────────────────────────────────────────────────────
export const TICKERS = [
  { i:'📊', t:'System Status:', g:'All Systems Operational' },
  { i:'⚡', t:'Response Time:', g:'< 2.1s avg' },
  { i:'🎫', t:'Tickets Today:', g:'1,247 resolved' },
  { i:'🤖', t:'AI Accuracy:', g:'98.3%' },
  { i:'🌍', t:'Active Agents:', g:'127 online' },
  { i:'⭐', t:'Satisfaction:', g:'4.97 / 5.0' },
  { i:'📬', t:'Email Queue:', g:'0 pending' },
  { i:'💬', t:'WhatsApp:', g:'Active' },
  { i:'🔒', t:'Security:', g:'All Clear' },
  { i:'⏱️', t:'Uptime:', g:'99.97% (30d)' },
];

// ─── CHATBOT REPLIES ──────────────────────────────────────────────────────────
export function getBotReply(msg: string): string {
  const m = msg.toLowerCase();
  if (/hello|hi|hey|salam|مرحبا|hola/.test(m)) return "Hello! I'm TechCorp's AI support agent. How can I help you today? 😊";
  if (/track|shipping|delivery|order/.test(m)) return "I can help with tracking! Please share your order number (e.g. TC-XXXXX) and I'll check the status right away. 📦";
  if (/refund|return|money back/.test(m)) return "Refunds are processed within 2–5 business days after we receive the return. Want me to start a return for you? ↩️";
  if (/password|login|access|account/.test(m)) return "Account access issues are resolved quickly! Click 'Account' in the form, or I can walk you through the reset process now. 🔑";
  if (/billing|invoice|charge|payment/.test(m)) return "Billing concerns are high priority. Our team reviews all disputes within 2 hours. Can you share the invoice number? 💳";
  if (/bug|error|crash|not work|broken/.test(m)) return "I'm sorry you're experiencing a technical issue! Please describe the error message or what happens when the problem occurs. 🔧";
  if (/price|cost|plan|subscription/.test(m)) return "Our plans start at $29/month. Would you like me to show you a detailed comparison? 💰";
  if (/human|agent|person|real/.test(m)) return "I completely understand wanting to speak with a human agent! I'm escalating this now — a specialist will contact you within 15 minutes. 👨‍💻";
  if (/thank|thanks|merci|شكرا|gracias/.test(m)) return "You're very welcome! Is there anything else I can help you with? 😊";
  if (/hours|open|available|24/.test(m)) return "TechCorp support is available 24/7! Our AI responds instantly, and human agents are available around the clock in all time zones. 🌍";
  if (/language|lang|arabic|urdu|spanish/.test(m)) return "We support 10 languages! Use the language selector at the top of the form to switch. 🌐";
  if (/whatsapp|phone|call|sms/.test(m)) return "You can reach us on WhatsApp at +1 (415) 555-0100, or by email at support@techcorp.io. Both channels are monitored 24/7! 💬";
  if (/time|eta|how long/.test(m)) return "Our AI responds in under 3 seconds. Human agent follow-up for complex issues is typically within 15 minutes during business hours. ⏱️";
  return "That's a great question! I'm analyzing your request to find the best solution. In the meantime, please fill out the support form above for the fastest resolution. Our team will respond within 3 seconds! 🚀";
}
