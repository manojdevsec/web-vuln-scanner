from app.config import get_settings

from app.logger import build_logger

from app.dependency_container import Container

from storage.database import Database

def bootstrap():

    config = get_settings()

    logger = build_logger()

    database = Database(
        config.database_url
    )

    database.initialize()

    logger.info(
        "Database initialized"
    )

    return Container(
        config,
        logger,
        database
    )