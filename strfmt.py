def slugify(text: str) -> str:
    """Minimal slug helper for bounty org-A matrix tests."""
    return "-".join(text.lower().split())
