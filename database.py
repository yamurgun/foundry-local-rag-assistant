import json
import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).parent / "storage" / "knowledge.db"


def create_database():
    DATABASE_PATH.parent.mkdir(exist_ok=True)

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS document_chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source TEXT NOT NULL,
                title TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                content TEXT NOT NULL,
                embedding TEXT NOT NULL
            )
            """
        )

        connection.commit()


def replace_chunks(chunks, embeddings):
    if len(chunks) != len(embeddings):
        raise ValueError(
            "Bilgi parçalarıyla embedding sayısı eşleşmiyor."
        )

    create_database()

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("DELETE FROM document_chunks")

        for chunk, embedding in zip(chunks, embeddings):
            connection.execute(
                """
                INSERT INTO document_chunks (
                    source,
                    title,
                    chunk_index,
                    content,
                    embedding
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    chunk["source"],
                    chunk["title"],
                    chunk["chunk_index"],
                    chunk["content"],
                    json.dumps(embedding),
                ),
            )

        connection.commit()


def load_chunks():
    create_database()

    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute(
            """
            SELECT
                id,
                source,
                title,
                chunk_index,
                content,
                embedding
            FROM document_chunks
            ORDER BY id
            """
        ).fetchall()

    return [
        {
            "id": row["id"],
            "source": row["source"],
            "title": row["title"],
            "chunk_index": row["chunk_index"],
            "content": row["content"],
            "embedding": json.loads(row["embedding"]),
        }
        for row in rows
    ]


def main():
    create_database()
    print(f"SQLite veritabanı hazır: {DATABASE_PATH}")


if __name__ == "__main__":
    main()