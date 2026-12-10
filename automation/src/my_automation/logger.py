"""Configure application logging from config/logging.yaml."""
import logging.config
from pathlib import Path

import yaml

def setup_logging(log_file=None):
    project_root = Path(__file__).resolve().parents[2]
    path = project_root / "config" / "logging.yaml"
    with path.open(encoding="utf-8") as source:
        config = yaml.safe_load(source)

    if log_file is not None:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        config["handlers"]["file"] = {
            "class": "logging.FileHandler",
            "filename": str(log_path),
            "encoding": "utf-8",
            "formatter": "standard",
        }
        config["root"]["handlers"].append("file")

    logging.config.dictConfig(config)
