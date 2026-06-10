from __future__ import annotations

from .models import RawContentItem
from .utils import content_fingerprint


class ContentDeduplicator:
    """Deduplicate mirrored/reposted content with deterministic fingerprints."""

    def deduplicate(self, items: list[RawContentItem]) -> list[RawContentItem]:
        seen: set[str] = set()
        result: list[RawContentItem] = []
        for item in items:
            fingerprint = content_fingerprint(item.title, item.caption, item.author_name, item.poi_name or "")
            if fingerprint in seen:
                continue
            seen.add(fingerprint)
            result.append(item)
        return result


class ComplianceSanitizer:
    """Minimize personal data before persistence."""

    def sanitize_comments(self, comments: list[str], max_comments: int = 20) -> list[str]:
        return [comment[:120] for comment in comments[:max_comments]]
