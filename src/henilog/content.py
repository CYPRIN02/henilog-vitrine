import json
from pathlib import Path


CONTENT_FILE = Path(__file__).parent / "data" / "site_content.json"


def load_site_content() -> dict:
    with CONTENT_FILE.open(encoding="utf-8") as content_file:
        return json.load(content_file)
