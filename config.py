import json
import os
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
CONFIG_PATH = ROOT_DIR / "config.local.json"

DEFAULT_NEO4J = {
    "url": "http://localhost:7474",
    "username": "neo4j",
    "password": "neo4j",
}


def load_local_config():
    if not CONFIG_PATH.exists():
        return {}
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def get_neo4j_config():
    local_config = load_local_config().get("neo4j", {})
    return {
        "url": os.getenv("NEO4J_URL") or local_config.get("url") or DEFAULT_NEO4J["url"],
        "username": os.getenv("NEO4J_USERNAME") or local_config.get("username") or DEFAULT_NEO4J["username"],
        "password": os.getenv("NEO4J_PASSWORD") or local_config.get("password") or DEFAULT_NEO4J["password"],
    }
