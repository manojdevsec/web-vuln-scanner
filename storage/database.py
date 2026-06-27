from sqlalchemy import (
    create_engine,
    text
)


class Database:

    def __init__(
        self,
        database_url
    ):

        self.engine = create_engine(
            database_url,
            echo=False
        )

    def initialize(self):

        with self.engine.begin() as conn:

            conn.execute(
                text(
                    """
                    CREATE TABLE IF NOT EXISTS findings(
                        id INTEGER PRIMARY KEY,
                        title TEXT,
                        severity TEXT,
                        description TEXT,
                        target_url TEXT,
                        created_at TEXT
                    )
                    """
                )
            )