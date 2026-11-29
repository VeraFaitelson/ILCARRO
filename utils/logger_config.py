"""Logging configuration for test runs"""
import logging
from pathlib import Path


def configure_logger():
    """Configures file (DEBUG) and console (INFO) logging and suppresses Selenium noise"""
    log_path = Path(__file__).resolve().parent.parent / "test.log"
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    # File handler: full details starting from DEBUG
    file_handler = logging.FileHandler(log_path, mode="w", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    # Console handler: high-level INFO steps for terminal and CI/CD output
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

    # Suppress verbose technical logs from Selenium and urllib3
    logging.getLogger("selenium").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
