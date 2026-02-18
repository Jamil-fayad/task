import re
import html

def sanitize_input(text: str) -> str:
    """
    Sanitizes input text to prevent basic prompt injection and XSS.
    """
    # HTML escape
    text = html.escape(text)
    # Remove potential control characters (basic example)
    text = re.sub(r'[\x00-\x1f\x7f]', '', text)
    return text

def redact_pii(text: str) -> str:
    """
    Redacts basic PII like emails and phone numbers.
    """
    # Redact Email
    text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL REDACTED]', text)
    # Redact Phone (simple US pattern for now)
    text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE REDACTED]', text)
    return text
