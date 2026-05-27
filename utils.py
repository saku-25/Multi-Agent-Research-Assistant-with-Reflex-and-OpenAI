import json
from typing import Any

# Robust Error Handling
class OlostepError(RuntimeError):
    """Raised when an Olostep SDK request fails."""
    pass

# Helper function to compress huge API responses
def compact_json(data: Any, max_chars: int = 8000) -> str:
    text = json.dumps(data, ensure_ascii=False, indent=2, default=str)
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n... [truncated]"
    
def normalize_search_links(links: list[dict[str, Any]], limit: int = 5) -> list[dict[str, Any]]:
    rows = []
    for link in links[:limit]:
        markdown = link.get("markdown_content") or ""
        rows.append({
            "title": link.get("title") or "Untitled",
            "url": link.get("url") or "",
            "markdown_chars": len(markdown),
            "markdown_preview": markdown[:1500] if markdown else "",
        })
    return rows