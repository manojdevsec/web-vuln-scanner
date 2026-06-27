from datetime import datetime
from sqlalchemy import text


class FindingRepository:

    def __init__(self, engine):
        self.engine = engine

    def save_finding(
        self,
        title,
        severity,
        description,
        target_url
    ):

        with self.engine.begin() as conn:

            conn.execute(
                text(
                    """
                    INSERT INTO findings(
                        title,
                        severity,
                        description,
                        target_url,
                        created_at
                    )
                    VALUES(
                        :title,
                        :severity,
                        :description,
                        :target_url,
                        :created_at
                    )
                    """
                ),
                {
                    "title": title,
                    "severity": severity,
                    "description": description,
                    "target_url": target_url,
                    "created_at": datetime.utcnow().isoformat()
                }
            )

    def get_all_findings(self):

        with self.engine.begin() as conn:

            rows = conn.execute(
                text(
                    """
                    SELECT *
                    FROM findings
                    ORDER BY id DESC
                    """
                )
            )

            return [
                dict(row._mapping)
                for row in rows
            ]