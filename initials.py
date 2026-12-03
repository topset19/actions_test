def initials(name):
    """Return the uppercase first character of each whitespace-separated word."""
    return "".join(word[0].upper() for word in name.split())
