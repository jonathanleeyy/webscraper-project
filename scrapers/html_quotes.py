import requests
from bs4 import BeautifulSoup
import pandas as pd

from config.sources import Source
from scrapers.registry import register

@register("quotes_page1")
def scrape_quotes_source(src: Source) -> pd.DataFrame:
    response = requests.get(src.url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")
    rows = []

    for div in soup.select("div.quote"):
        text = div.select_one("span.text").get_text(strip=True)
        author = div.select_one("small.author").get_text(strip=True)
        tags = [t.get_text(strip=True) for t in div.select("a.tag")]
        rows.append({"quote": text, "author": author, "tags": ", ".join(tags)})

    return pd.DataFrame(rows)

