"""Write the chosen bug-report one-liner where the checker looks."""

from pathlib import Path

# Keep the sentence exactly as written; the file ends right after it.
LOCKOUT_LINE = (
    "Bank app locked me out after I entered my own password wrong "
    "six times, each time with more confidence"
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LOCKOUT_LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()
