import sqlite3
from contextlib import closing
from email.utils import parsedate_to_datetime
from urllib.parse import quote_plus

import feedparser

from models import Article
from storage import init_db, save_articles


def fetch_google_news(query):
    url = (
        f"https://news.google.com/rss/search?q={quote_plus(query)}"
        "&hl=en-IE&gl=IE&ceid=IE:en"
    )
    feed = feedparser.parse(url)

    if not feed.entries:
        print("Query:", query)
        print("Status:", feed.get("status"))
        print("Bozo:", feed.bozo)
        print("Exception:", feed.get("bozo_exception"))

    return feed.entries


def to_article(entry) -> Article:
    source = entry.source.title
    title = entry.title.removesuffix(f" - {source}")
    return Article(
        title=title,
        url=entry.link,
        source=source,
        text=title,
        published=parsedate_to_datetime(entry.published),
    )


if __name__ == "__main__":
    articles = []
    for query in ["port strike", "factory fire", "export ban", "chip shortage"]:
        entries = fetch_google_news(query)
        print(f"{query}: {len(entries)}")
        for entry in entries:
            articles.append(to_article(entry))

    print(f"Total articles: {len(articles)}")
    with closing(sqlite3.connect("disruption.db")) as conn:
        init_db(conn)
        print("First save, new:", save_articles(conn, articles))
        print("Second save, new:", save_articles(conn, articles))
        total = conn.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
        print("Total rows:", total)
