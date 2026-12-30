import sqlite3

def create_table():
    conn = sqlite3.connect("text_processor.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS processed_text (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chunk_number INTEGER,
            text TEXT,
            sentiment TEXT,
            score INTEGER
        )
    """)
    conn.commit()
    conn.close()


def save_results(results):
    conn = sqlite3.connect("text_processor.db")
    cursor = conn.cursor()
    for result in results:
        cursor.execute("""
            INSERT INTO processed_text
            (chunk_number, text, sentiment, score)
            VALUES (?, ?, ?, ?)
        """, (
            result["chunk_number"],
            result["text"],
            result["sentiment"]["sentiment"],
            result["sentiment"]["score"]
        ))
    conn.commit()
    conn.close()


def get_results():
    conn = sqlite3.connect("text_processor.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM processed_text ORDER BY id")
    results = cursor.fetchall()
    conn.close()
    return results


def update_record(record_id, text, sentiment, score):
    conn = sqlite3.connect("text_processor.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE processed_text
        SET text = ?, sentiment = ?, score = ?
        WHERE id = ?
    """, (text, sentiment, score, record_id))
    conn.commit()
    updated = cursor.rowcount
    conn.close()
    return updated


def delete_record(record_id):
    conn = sqlite3.connect("text_processor.db")
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM processed_text
        WHERE id = ?
    """, (record_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    return deleted