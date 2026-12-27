import os
from pathlib import Path


BASE_URL = os.getenv("BASE_URL", "https://practice.expandtesting.com").rstrip("/")
HEADLESS = os.getenv("HEADLESS", "true").lower() not in {"0", "false", "no"}
ARTIFACT_DIR = Path(os.getenv("ARTIFACT_DIR", "test-results/artifacts"))
