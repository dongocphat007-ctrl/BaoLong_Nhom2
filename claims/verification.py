"""Accessible anti-bot verification (Smart Challenge + Turnstile / reCAPTCHA v3 support)."""

import json
import secrets
import urllib.parse
import urllib.request

from django.conf import settings

SESSION_QUESTION_KEY = "claim_verify_question"
SESSION_ANSWER_KEY = "claim_verify_answer"


def get_verification_provider():
    """Return active verification provider ('turnstile', 'recaptcha', or 'smart')."""
    if getattr(settings, "TURNSTILE_SITE_KEY", "") and getattr(settings, "TURNSTILE_SECRET_KEY", ""):
        return "turnstile"
    if getattr(settings, "RECAPTCHA_V3_SITE_KEY", "") and getattr(settings, "RECAPTCHA_V3_SECRET_KEY", ""):
        return "recaptcha"
    return "smart"


def ensure_smart_challenge(session, force_new=False):
    """Create or return an accessible session-bound arithmetic verification challenge."""
    if not force_new and session.get(SESSION_QUESTION_KEY) and session.get(SESSION_ANSWER_KEY):
        return {
            "question": session[SESSION_QUESTION_KEY],
            "answer": session[SESSION_ANSWER_KEY],
        }
    left = secrets.randbelow(8) + 2
    right = secrets.randbelow(8) + 1
    question = f"{left} + {right} = ?"
    answer = str(left + right)
    session[SESSION_QUESTION_KEY] = question
    session[SESSION_ANSWER_KEY] = answer
    session.modified = True
    return {"question": question, "answer": answer}


def verify_external_token(provider, token, remote_ip=None):
    """Verify Cloudflare Turnstile or Google reCAPTCHA v3 token server-side."""
    if not token:
        return False
    if provider == "turnstile":
        url = "https://challenges.cloudflare.com/turnstile/v0/siteverify"
        secret = settings.TURNSTILE_SECRET_KEY
    elif provider == "recaptcha":
        url = "https://www.google.com/recaptcha/api/siteverify"
        secret = settings.RECAPTCHA_V3_SECRET_KEY
    else:
        return False

    payload = {"secret": secret, "response": token}
    if remote_ip:
        payload["remoteip"] = remote_ip
    data = urllib.parse.urlencode(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            result = json.loads(resp.read().decode("utf-8"))
    except Exception:
        return False

    if not result.get("success"):
        return False
    if provider == "recaptcha":
        score = float(result.get("score", 0.0))
        return score >= 0.5
    return True


def build_verification_context(request):
    """Build template context for rendering the claim form anti-bot verification box."""
    provider = get_verification_provider()
    challenge = ensure_smart_challenge(request.session)
    return {
        "verify_provider": provider,
        "verify_question": challenge["question"],
        "turnstile_site_key": getattr(settings, "TURNSTILE_SITE_KEY", ""),
        "recaptcha_site_key": getattr(settings, "RECAPTCHA_V3_SITE_KEY", ""),
    }
