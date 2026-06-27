from dataclasses import dataclass

from datetime import datetime


@dataclass
class Finding:

    title: str

    severity: str

    description: str

    target_url: str

    created_at: datetime