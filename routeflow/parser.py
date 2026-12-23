from .records import Record

class ParseError(ValueError):
    pass

def parse_line(line: str, default_source: str = "default") -> Record:
    raw = line.strip()
    if not raw:
        raise ParseError("Empty line")
    parts = [p.strip() for p in raw.split(",")]
    if len(parts) < 3:
        raise ParseError(f"Invalid CSV format: {raw}")
    external_id, source, amount_raw = parts[0], parts[1] or default_source, parts[2]
    if not external_id:
        raise ParseError("Missing external_id")
    try:
        amount = int(amount_raw)
    except ValueError as exc:
        raise ParseError(f"Invalid amount: {amount_raw}") from exc
    return Record(source=source, external_id=external_id, amount=amount)
