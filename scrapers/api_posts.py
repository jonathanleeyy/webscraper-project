import requests
import pandas as pd

from config.sources import Source
from scrapers.registry import register

@register("sample_posts")
def fetch_posts(src: Source) -> pd.DataFrame:
    response = requests.get(src.url, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Example: JSONPlaceholder posts
    # Expecting list of dicts with userId, id, title, body
    rows = []
    for item in data:
        rows.append({
            "userId": item.get("userId"),
            "id": item.get("id"),
            "title": item.get("title"),
            "body": item.get("body"),
        })

    return pd.DataFrame(rows)
