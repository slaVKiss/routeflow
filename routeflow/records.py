from dataclasses import dataclass

@dataclass(frozen=True)
class Record:
    source: str
    external_id: str
    amount: int

    @property
    def key(self) -> tuple[str, str]:
        return (self.source, self.external_id)
