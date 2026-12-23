from collections.abc import Iterable
from .records import Record

def summarize(records: Iterable[Record]) -> dict[str, int]:
    items = list(records)
    return {
        "count": len(items),
        "total": sum(r.amount for r in items),
    }
