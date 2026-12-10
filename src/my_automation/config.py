"""Load environment variables and shared YAML settings."""
from pathlib import Path
import os

from dotenv import load_dotenv
import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")
with (PROJECT_ROOT / "config" / "settings.yaml").open(encoding="utf-8") as source:
    SETTINGS = yaml.safe_load(source) or {}

def get_env(name, default=None):
    return os.environ.get(name, default)
