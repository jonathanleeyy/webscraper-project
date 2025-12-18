from typing import Callable, Dict
import pandas as pd
from config.sources import Source

# A scraper takes a Source and returns a DataFrame
ScraperFn = Callable[[Source], pd.DataFrame]

SCRAPERS: Dict[str, ScraperFn] = {}

def register(source_name: str):
    """
    Decorator to register a scraper function for a given source name.
    """
    def decorator(fn: ScraperFn) -> ScraperFn:
        SCRAPERS[source_name] = fn
        return fn
    return decorator
