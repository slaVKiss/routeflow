from dataclasses import dataclass
from .parser import ParseError, parse_line
from .records import Record

@dataclass(frozen=True)
class ImportResult:
    status: str
    imported: int
    errors: tuple[str, ...]

class Importer:
    def __init__(self) -> None:
        self._by_key: dict[tuple[str, str], Record] = {}

    def import_lines(self, lines: list[str], default_source: str = "default") -> ImportResult:
        errors: list[str] = []
        imported_now = 0
        valid_seen = 0
        total_lines = 0

        for idx, line in enumerate(lines, start=1):
            if not line.strip():
                continue
            total_lines += 1
            try:
                rec = parse_line(line, default_source=default_source)
            except ParseError as exc:
                errors.append(f"line {idx}: {exc}")
                continue

            valid_seen += 1
            existing = self._by_key.get(rec.key)
            if existing is not None:
                if existing.amount != rec.amount:
                    errors.append(
                        f"line {idx}: conflict for key {rec.key}: {existing.amount} vs {rec.amount}"
                    )
                continue

            self._by_key[rec.key] = rec
            imported_now += 1

        if total_lines == 0 or valid_seen == 0:
            status = "FAILED"
        elif errors:
            status = "PARTIAL"
        else:
            status = "SUCCESS"

        return ImportResult(status=status, imported=imported_now, errors=tuple(errors))

    def records(self) -> list[Record]:
        return list(self._by_key.values())
