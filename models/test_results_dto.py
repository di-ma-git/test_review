from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List, Dict


@dataclass
class TestResults:
    comment: str
    total: int
    passed: int
    failed: int
    broken: int
    skipped: int
    duration: float
    start_time: Optional[str] = None
    failed_test_names: List[str] = None
    broken_test_names: List[str] = None
    environment: Dict[str, str] = None
    report_url: Optional[str] = None

    def __post_init__(self):
        if self.failed_test_names is None:
            self.failed_test_names = []
        if self.broken_test_names is None:
            self.broken_test_names = []
        if self.environment is None:
            self.environment = {"environment": "DEV"}

    @property
    def success_rate(self) -> float:
        if self.total == 0:
            return 0.0
        return (self.passed / self.total) * 100

    @property
    def failure_rate(self) -> float:
        if self.total == 0:
            return 0.0
        return (self.failed / self.total) * 100

    @property
    def broken_rate(self) -> float:
        if self.total == 0:
            return 0.0
        return (self.broken / self.total) * 100

    @property
    def duration_formatted(self) -> str:
        if self.duration < 60:
            return f"{self.duration:.1f}s"
        minutes = int(self.duration // 60)
        seconds = int(self.duration % 60)
        return f"{minutes}m {seconds}s"

    @property
    def start_time_formatted(self) -> str:
        try:
            timestamp = int(self.start_time)
            if timestamp > 1000000000000:
                timestamp = timestamp / 1000
            return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        except (ValueError, TypeError):
            return self.start_time or "Unknown time"

    @property
    def environment_str(self) -> str:
        if self.environment and "environment" in self.environment:
            return self.environment["environment"]
        return "DEV"
