import csv

def search_text(keyword, results):
    matched_results = []
    for result in results:
        text = result[2]
        if keyword.lower() in text.lower():
            matched_results.append(result)
    return matched_results


def save_to_csv(results):
    with open("reports/search_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "ID",
            "Chunk Number",
            "Text",
            "Sentiment",
            "Score"
        ])
        for result in results:
            writer.writerow(result)
    return "reports/search_results.csv"
