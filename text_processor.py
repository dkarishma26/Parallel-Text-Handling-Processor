import threading
import re
from sentiment import analyze_sentiment


def split_text(text):
    chunk_size = 500
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)
    return chunks


def check_patterns(chunk):
    patterns = {
        "emails": r'\b[\w.-]+@[\w.-]+\.\w+\b',
        "urls": r'https?://\S+',
        "phone_numbers": r'\b\d{10}\b'
    }
    results = {}
    for name, pattern in patterns.items():
        matches = re.findall(pattern, chunk)
        results[name] = matches
    return results


def process_chunk(chunk, results, index):
    patterns = check_patterns(chunk)
    sentiment = analyze_sentiment(chunk)
    results[index] = {
        "chunk_number": index + 1,
        "text": chunk,
        "patterns": patterns,
        "sentiment": sentiment
    }


def process_text(text):
    chunks = split_text(text)
    results = [None] * len(chunks)
    threads = []
    for i in range(len(chunks)):
        thread = threading.Thread(
            target=process_chunk,
            args=(chunks[i], results, i)
        )
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()
    return results
