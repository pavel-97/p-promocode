import inspect
import logging
import os
import sys
import time
from functools import wraps
from pathlib import Path
from logging.handlers import RotatingFileHandler
from typing import Any, Awaitable, Callable, TypeVar

from src.config import settings

from .formatters import ColorFormatter, FileFormatter

WHITE_COLOR = "\033[0m"
BLACK_COLOR = "\033[30m"
RED_COLOR = "\033[31m"
GREEN_COLOR = "\033[32m"
YELLOW_COLOR = "\033[33m"
BLUE_COLOR = "\033[34m"

BASE_DIR = Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


fmt = "%(asctime)s [%(levelname)s] %(message)s"
datefmt = "%Y-%m-%d %H:%M:%S"


logger = logging.getLogger(__name__)
logger.setLevel(settings.LOG_LEVEL)

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(ColorFormatter(fmt, datefmt))
logger.addHandler(console_handler)

file_handler = RotatingFileHandler(
    BASE_DIR / 'logs' / 'app_log.log',
    maxBytes=5 * 1024 * 1024,
    backupCount=3
)
file_handler.setFormatter(FileFormatter(fmt, datefmt))
logger.addHandler(file_handler)


def log_message(level: int, msg: str) -> str:
    levels = {
        logging.DEBUG: logger.debug,
        logging.INFO: logger.info,
        logging.WARNING: logger.warning,
        logging.ERROR: logger.error,
        logging.CRITICAL: logger.critical,
    }
    return levels.get(level, logging.WARNING)(msg)  # type: ignore


T = TypeVar("T", bound=Awaitable[Any])


def get_filename(func: Callable) -> str:
    """Return filename which run func"""
    calling_module = inspect.getmodule(func)
    filename = (
        calling_module.__file__[4:]
        if calling_module else "unknow"
        )  # type: ignore
    return filename


def get_msg_info(
    func: Callable, level: int, filename: str, lineno: int, duration=0
) -> str:
    """Return message for logging with level INFO"""
    template_msg = f"{GREEN_COLOR}{filename}:{lineno} ::"
    timer_msg_start = (
        f"{BLUE_COLOR}Timer {RED_COLOR}0.00 {BLUE_COLOR}s"
        if level == logging.INFO
        else ""
    )
    timer_msg_finish = (
        f"{BLUE_COLOR}Execution time "
        f"{RED_COLOR}{duration:.2f} {BLUE_COLOR}seconds"
    )
    inf_msg = (
        f"{func.__name__}() "
        f"{timer_msg_finish if duration else timer_msg_start}"
    )
    return (
        f"{template_msg} "
        f"{'Completed' if duration else 'Started'} "
        f"{WHITE_COLOR}-> {inf_msg}"
    )


def get_msg_debug(func: Callable, filename: str, lineno: int) -> str:
    """Return message for logging with level DEBUG"""
    return f"{YELLOW_COLOR}{filename}: {lineno} :: Started {func.__name__}()"


def log_decorator(level: int = logging.INFO) -> Callable:
    def decotator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> T:
            start_time = time.time()
            filename = get_filename(func)
            _, lineno = inspect.getsourcelines(func)
            if level == logging.INFO:
                msg = get_msg_info(func, level, filename, lineno)
                log_message(level, msg)
                res = await func(*args, **kwargs)
                duration = time.time() - start_time
                msg = get_msg_info(func, level, filename, lineno, duration)
                log_message(level, msg)
            else:
                msg = get_msg_debug(func, filename, lineno)
                log_message(level, msg)
                res = await func(*args, **kwargs)
            return res

        return wrapper

    return decotator
