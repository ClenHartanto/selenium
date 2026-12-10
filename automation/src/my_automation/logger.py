"""Configure application logging from config/logging.yaml."""
import logging.config
from pathlib import Path

import yaml

def setup_logging():
    path = Path(__file__).resolve().parents[2] / "config" / "logging.yaml"
    with path.open(encoding="utf-8") as source:
        logging.config.dictConfig(yaml.safe_load(source))
