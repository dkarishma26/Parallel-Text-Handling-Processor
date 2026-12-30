import re
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

positive_words = [
    "good",
    "great",
    "excellent",
    "happy",
    "amazing",
    "love",
    "best",
    "wonderful",
    "positive",
    "success"
]


negative_words = [
    "bad",
    "terrible",
    "poor",
    "sad",
    "hate",
    "worst",
    "awful",
    "negative",
    "failure",
    "disappointed"
]


def analyze_sentiment(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    positive_count = 0
    negative_count = 0

    for word in words:
        word = lemmatizer.lemmatize(word, pos="v")
        for positive_word in positive_words:
            positive_word = lemmatizer.lemmatize(
                positive_word, pos="v"
            )

            if word == positive_word:
                positive_count = positive_count + 1
                break

        for negative_word in negative_words:
            negative_word = lemmatizer.lemmatize(
                negative_word, pos="v"
            )

            if word == negative_word:
                negative_count = negative_count + 1
                break
            
    score = positive_count - negative_count

    if score > 0:
        sentiment = "Positive"

    elif score < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "score": score,
        "positive_words": positive_count,
        "negative_words": negative_count
    }
