import hashlib


def hash_url(url):
    return hashlib.sha256(url.encode()).hexdigest()


def init_db(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            url_hash TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            url TEXT NOT NULL,
            source TEXT NOT NULL,
            text TEXT NOT NULL,
            published TEXT NOT NULL
        )
    """)


def save_articles(conn, articles):
    new_count = 0
    for article in articles:
        cursor = conn.execute(
            """
            INSERT INTO articles (url_hash, title, url, source, text, published)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(url_hash) DO NOTHING
            """,
            (
                hash_url(article.url),
                article.title,
                article.url,
                article.source,
                article.text,
                article.published.isoformat(),
            ),
        )
        new_count += cursor.rowcount

    conn.commit()
    return new_count
