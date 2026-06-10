from app.core.logging import get_logger

logger = get_logger(__name__)


def main() -> None:
    logger.info("Worker placeholder started. Configure Celery/RQ in production.")


if __name__ == "__main__":
    main()
