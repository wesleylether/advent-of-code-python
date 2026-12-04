from hashlib import md5 as _md5


def md5(text: str, rounds: int = 1) -> str:
    """Hex MD5 digest of `text`, hashed `rounds` times (key stretching)."""
    for _ in range(rounds):
        text = _md5(text.encode()).hexdigest()
    return text
