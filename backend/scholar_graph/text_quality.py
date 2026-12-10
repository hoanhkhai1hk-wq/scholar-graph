"""Detect unusable font encodings without classifying non-Latin text as broken."""
import unicodedata


def unusable_text(text):
    if len(text.strip()) < 32:
        return False
    controls = sum(unicodedata.category(c) == 'Cc' and c not in '\n\r\t' for c in text)
    return controls > max(4, len(text) * .02)
