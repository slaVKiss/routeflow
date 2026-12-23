from dataclasses import dataclass

@dataclass
class JobState:
    job_id: str
    status: str = "NEW"

    def can_retry(self) -> bool:
        return self.status in ("FAILED", "PARTIAL")

    def mark(self, status: str) -> None:
        self.status = status
