import logging
import re

WHITE_COLOR = "\033[0m"
BLACK_COLOR = "\033[30m"
RED_COLOR = "\033[31m"
GREEN_COLOR = "\033[32m"
YELLOW_COLOR = "\033[33m"
BLUE_COLOR = "\033[34m"


class ColorFormatter(logging.Formatter):
    def __init__(
        self, fmt: str | None = None, datefmt: str | None = None
    ) -> None:
        super().__init__(fmt, datefmt)

    def format(self, record: logging.LogRecord) -> str:
        level_colors = {
            logging.DEBUG: YELLOW_COLOR,
            logging.INFO: GREEN_COLOR,
            logging.WARNING: BLUE_COLOR,
            logging.ERROR: RED_COLOR,
            logging.CRITICAL: RED_COLOR,
        }
        level_color = level_colors.get(record.levelno, WHITE_COLOR)
        record.levelname = f"{level_color}{record.levelname}{WHITE_COLOR}"
        if record.levelno in (logging.DEBUG, logging.WARNING):
            record.msg = f"{YELLOW_COLOR}{record.msg}"
        if record.levelno in (logging.ERROR, logging.CRITICAL):
            record.msg = f"{RED_COLOR}{record.msg}"
        return super().format(record)


class FileFormatter(logging.Formatter):
    def __init__(
        self, fmt: str | None = None, datefmt: str | None = None
    ) -> None:
        super().__init__(fmt, datefmt)

    def format(self, record: logging.LogRecord) -> str:
        pattern = r"\033\[\d{1,2}m"
        message = super().format(record)
        message = re.sub(pattern, "", message)
        return message
