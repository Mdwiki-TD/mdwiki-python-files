"""
Logging configuration with colored output.
"""

from __future__ import annotations

import logging
import sys

import colorlog


def setup_logging(
    level: str | int = "WARNING",
    name: str = __name__,
    log_file: str | None = None,
    error_log_file: str | None = None,
    use_colorlog: bool | None = None,
) -> None:
    """
    Configure logging for the entire project namespace only.
    """
    project_logger = logging.getLogger(name)

    if project_logger.handlers:
        return

    if use_colorlog is None:
        use_colorlog = sys.stderr.isatty()

    numeric_level = getattr(logging, level.upper(), logging.INFO) if isinstance(level, str) else level
    project_logger.setLevel(numeric_level)
    project_logger.propagate = False

    fmt = "%(asctime)s - %(name)s - %(log_color)s%(levelname)-s %(reset)s- [%(lineno)d] - %(message)s"
    if use_colorlog:
        console_formatter = colorlog.ColoredFormatter(
            # Standard format: Time - Name - Level - [File:Line] - Message
            fmt=fmt,
            datefmt="%H:%M:%S",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "red,bg_white",
            },
        )
    else:
        console_formatter = logging.Formatter(
            # Standard format: Time - Name - Level - [File:Line] - Message
            fmt="%(asctime)s - %(name)s - %(levelname)-s - [%(lineno)d] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(console_formatter)

    console_handler.setLevel(numeric_level)

    project_logger.addHandler(console_handler)

    project_logger.debug("Setting up logging for '%s' with level '%s'", name, level)


__all__ = [
    "setup_logging",
]
