from sqlalchemy import text


class FindingRepository:

    def __init__(self, db):

        self.db = db

    def create(
        self,
        title,
        severity,
        description,
        target_url,
        created_at
    ):

        query = text(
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
        )

        with self.db.engine.begin() as conn:

            conn.execute(
                query,
                {
                    "title": title,
                    "severity": severity,
                    "description": description,
                    "target_url": target_url,
                    "created_at": str(created_at)
                }
            )