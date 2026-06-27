from dataclasses import dataclass

from datetime import datetime


@dataclass
class ScanSession:

    target: str

    started_at: datetime

    status: str