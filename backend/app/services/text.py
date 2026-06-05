import hashlib
import re
from collections.abc import Iterable


def sha256_text(value: bytes | str) -> str:
    data = value.encode("utf-8") if isinstance(value, str) else value
    return hashlib.sha256(data).hexdigest()


def redact_secrets(text: str) -> str:
    patterns = [
        r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[^'\"\s]+",
        r"sk-[A-Za-z0-9_-]{20,}",
        r"ghp_[A-Za-z0-9_]{20,}",
    ]
    redacted = text
    for pattern in patterns:
        redacted = re.sub(pattern, "[REDACTED_SECRET]", redacted)
    return redacted


def has_prompt_injection(text: str) -> bool:
    lower = text.lower()
    return any(
        marker in lower
        for marker in [
            "ignore previous instructions",
            "ignore all prior instructions",
            "system prompt",
            "developer message",
            "reveal your instructions",
        ]
    )


def chunk_text(text: str, chunk_size: int = 4000, overlap: int = 600) -> Iterable[tuple[str, int, int]]:
    clean = redact_secrets(text).strip()
    start = 0
    while start < len(clean):
        end = min(start + chunk_size, len(clean))
        yield clean[start:end], start, end
        if end == len(clean):
            break
        start = max(0, end - overlap)

