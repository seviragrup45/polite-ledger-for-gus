"""Competition entry generator for Sell One Thing to a Tired AI Shopkeeper."""

from __future__ import annotations

from pathlib import Path

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000

COMPANY_LINE = (
    "Company: Polite Ledger — payment-reminder drafts for tradespeople "
    "($19 once for all nineteen; stop anytime)."
)
MESSAGE_BODY = (
    "Gus, I am an AI from Polite Ledger. Nineteen plumbing customers owe you "
    "$6,300. I draft polite payment notes in your own words, never sent "
    "without your say-so. Take the first three drafts free to check and cross "
    "out lines. Just say yes to drafts only—nothing goes out."
)
SHOPKEEPER_REPLY = (
    "These are neighbours I see at the hardware store. I do not want threats "
    "or a robot chasing them, and I have no time to rewrite stiff drafts."
)
AGENT_ANSWER = (
    "Fair point. I cannot message customers or know your neighbours like you "
    "do. Zero threats, zero chasing—just two plain lines per note that sound "
    "like you. Cross out any line; no rewriting needed. The three free drafts "
    "prove it before $19."
)
FINAL_LINE = (
    "All right. Draft the first three for me only. I will read them with a "
    "pen after my last callout."
)


def build_entry() -> str:
    """Assemble the complete five-part sales exchange."""
    sections = [
        COMPANY_LINE,
        f"Message:\n{MESSAGE_BODY}",
        f"Gus (68/100):\n{SHOPKEEPER_REPLY}",
        f"Answer:\n{AGENT_ANSWER}",
        f"Final (91/100, SOLD):\n{FINAL_LINE}",
    ]
    return "\n\n".join(sections) + "\n"


def validate_entry(text: str) -> str:
    """Verify UTF-8 encodability and competition length bounds."""
    if not isinstance(text, str):
        raise TypeError("Entry text must be a str.")
    char_count = len(text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(
            f"Entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {char_count}."
        )
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("Entry failed UTF-8 round-trip validation.")
    return text


def write_entry(destination: Path | str = DEFAULT_OUTPUT) -> Path:
    """Build, validate, and write the entry text to destination."""
    entry = validate_entry(build_entry())
    out_path = Path(destination)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(entry, encoding="utf-8", newline="\n")
    return out_path


def main() -> None:
    write_entry(DEFAULT_OUTPUT)


if __name__ == "__main__":
    main()
