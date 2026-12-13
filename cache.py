import json
import os

def load_cache():
    if os.path.exists("cache.json"):
        with open("cache.json") as f:
            return json.load(f)
    return {}

def save_cache(data):
    """Сохраняет данные в кэш."""
    with open("cache.json", "w") as f:
        json.dump(data, f)
