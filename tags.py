def normalize_tag(text):
    normalized = text.strip().lower()

    if not normalized:
        raise ValueError("Tag cannot be empty")

    return normalized
