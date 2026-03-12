"""Parser helpers for key=value config lines."""


def parse_line(line: str) -> tuple[str, str]:
    """Parse a line like KEY=VALUE."""
    parts = line.split("=")
    if len(parts) < 2:
        raise ValueError("Invalid config line")
    key = parts[0].strip()
    value = parts[1].strip()
    return key, value
