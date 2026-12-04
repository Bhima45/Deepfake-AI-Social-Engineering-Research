rules = {
    "Urgency": r"\b(urgent|immediately|asap|deadline|action required|within 24 hours)\b",
    "Sensitive Information": r"\b(password|credentials|verification code|pin|sensitive records|employee information)\b",
    "Financial Request": r"\b(payment|wire transfer|gift cards?|bank account|financial transaction|billing details)\b",
    "Account Warning": r"\b(suspended|locked|expired|restricted|account verification|account disabled)\b",
    "Verification Bypass": r"\b(confidential|do not contact|bypass approval|outside normal approval)\b",
    "Suspicious Link Request": r"\b(click here|verify your account|login now|confirm your identity)\b",
    "Impersonation Indicators": r"\b(it support|technical support|help desk|account administrator)\b",
    "Financial Change": r"\b(bank account change|change to billing|updated payment details)\b",
    "Reward Indicators": r"\b(won a prize|claim your reward|lottery winner)\b"
}
