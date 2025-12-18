from dataclasses import dataclass
from typing import Literal

SourceType = Literal["html", "api"]

@dataclass(frozen=True)
class Source:
    name: str
    type: SourceType
    url: str
    table_name: str

SOURCES = [
    # HTML source (legal practice site)
    Source(
        name="quotes_page1",
        type="html",
        url="https://quotes.toscrape.com/page/1/",
        table_name="quotes_page1",
    ),
    # API source (public JSON)
    Source(
        name="sample_posts",
        type="api",
        url="https://jsonplaceholder.typicode.com/posts",
        table_name="sample_posts",
    ),

]
