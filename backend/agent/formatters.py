def format_for_channel(message: str, channel: str, ticket_id: str = None) -> str:
    if channel == "email":
        return _format_email(message, ticket_id)
    elif channel == "whatsapp":
        return _format_whatsapp(message)
    else:
        return _format_web(message, ticket_id)


def _format_email(message: str, ticket_id: str = None) -> str:
    lower = message.lower()
    has_signoff = any(s in lower for s in ["best regards", "best,", "regards,", "sincerely"])
    if not has_signoff:
        ticket_ref = f"\nTicket Reference: #{ticket_id}" if ticket_id else ""
        return (message + f"\n\nBest regards,\nTechCorp Support Team{ticket_ref}\n\n---\n"
                "This message was handled by our AI support system.")
    return message


def _format_whatsapp(message: str) -> str:
    MAX = 1500
    message = message.replace("Dear Customer,", "").replace("Best regards,", "").replace("TechCorp Support Team", "").strip()
    if len(message) > MAX:
        truncated = message[:MAX]
        last = truncated.rfind(". ")
        message = (truncated[:last + 1] if last > MAX * 0.7 else truncated) + "\n\nNeed more details? Just ask!"
    if "human" not in message.lower() and len(message) + 40 < MAX:
        message += "\n\nType *human* anytime to reach a person."
    return message


def _format_web(message: str, ticket_id: str = None) -> str:
    message = message.replace("Dear Customer,", "Hi there,")
    if ticket_id and ticket_id not in message:
        message += f"\n\n---\nYour ticket reference: #{ticket_id}"
    return message


def split_whatsapp_messages(text: str, max_length: int = 1600) -> list:
    if len(text) <= max_length:
        return [text]
    messages = []
    remaining = text
    while remaining:
        if len(remaining) <= max_length:
            messages.append(remaining)
            break
        chunk = remaining[:max_length]
        bp = chunk.rfind(". ")
        if bp == -1:
            bp = chunk.rfind("\n")
        if bp == -1:
            bp = max_length
        messages.append(remaining[:bp + 1].strip())
        remaining = remaining[bp + 1:].strip()
    return messages


def estimate_sentiment(text: str) -> float:
    t = text.lower()
    very_neg = ["lawyer", "sue", "lawsuit", "fraud", "terrible", "garbage", "useless",
                "incompetent", "ridiculous", "unacceptable", "furious", "never again"]
    neg = ["frustrated", "angry", "upset", "annoyed", "disappointed", "broken",
           "not working", "failed", "error", "wrong", "bad", "problem", "issue"]
    pos = ["thank", "thanks", "great", "excellent", "love", "amazing", "perfect",
           "wonderful", "helpful", "appreciate", "solved", "fixed", "working now"]
    vn = sum(1 for k in very_neg if k in t)
    n = sum(1 for k in neg if k in t)
    p = sum(1 for k in pos if k in t)
    if vn >= 2: return 0.1
    if vn == 1: return 0.2
    if n >= 3: return 0.3
    if n >= 1 and p == 0: return 0.4
    if n == 0 and p == 0: return 0.5
    if p >= 2: return 0.8
    if p >= 1: return 0.65
    return 0.5
