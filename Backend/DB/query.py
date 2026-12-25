import asyncpg


async def insert_database(name: str, conn: asyncpg.Connection):
    return await conn.fetchval(
        "INSERT INTO datasets (name) VALUES ($1) RETURNING id;",
        name,
    )


async def save_reviews(dataset_id: int, reviews: list[dict], conn: asyncpg.Connection):
    query = """
        INSERT INTO reviews (dataset_id, text, review_date, label, confidence)
        VALUES ($1, $2, $3, $4, $5)
    """
    rows = [
        (dataset_id, r["text"], r.get("date"), r["label"], r["confidence"])
        for r in reviews
    ]
    await conn.executemany(query, rows)


async def update_status(
    dataset_id: int,
    status: str,
    conn: asyncpg.Connection,
    error_message: str | None = None,
):
    await conn.execute(
        "UPDATE datasets SET status = $1, error_message = $2 WHERE id = $3",
        status,
        error_message,
        dataset_id,
    )


async def get_stats(dataset_id: int, conn: asyncpg.Connection):
    rows = await conn.fetch(
        """
        SELECT COALESCE(corrected_label, label) AS sentiment, COUNT(*) AS total
        FROM reviews
        WHERE dataset_id = $1
        GROUP BY COALESCE(corrected_label, label);
        """,
        dataset_id,
    )
    return rows