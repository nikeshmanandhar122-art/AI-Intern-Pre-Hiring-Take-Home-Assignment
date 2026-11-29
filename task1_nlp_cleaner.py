import json
import re
from collections import Counter


STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my",
    "to", "from", "or", "can", "how", "what",
    "after", "a", "an", "in", "of", "for",
    "it", "are", "was", "be", "with", "all"}

def clean_tickets(tickets):
    cleaned_tickets = []
    seen_ids = set()

    for ticket in tickets:

        ticket_id = ticket.get("ticket_id")
        query = ticket.get("query")

        if ticket_id in seen_ids:
            continue

        seen_ids.add(ticket_id)

        if not query or not query.strip():
            continue

        query = re.sub(r"<[^>]+>", "", query)
        query = query.strip()

        cleaned_tickets.append({
            "ticket_id": ticket_id,
            "category": ticket.get("category"),
            "query": query,
            "status": ticket.get("status")
        })
    return cleaned_tickets

def preprocess_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", "", text)

    words = text.split()

    filtered_words = [
        word for word in words
        if word not in STOP_WORDS
    ]
    return  filtered_words

def analyze_tickets(cleaned_tickets):

    category_counts = Counter()
    all_keywords = []

    for ticket in cleaned_tickets:
        category_counts[ticket["category"]] += 1

        tokens = preprocess_text(ticket["query"])

        all_keywords.extend(tokens)

    keyword_counts = Counter(all_keywords)

    top_keywords = keyword_counts.most_common(5)

    print("\nCategory Counts:")
    for category, count in category_counts.items():
        print(f"{category}: {count}")

    print("\nTop 5 Frequent Keywords:")
    for word, count in top_keywords:
        print(f"{word}: {count}")

def main():
    with open("data/support_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

        cleaned_tickets = clean_tickets(tickets)

        for ticket in cleaned_tickets:
            ticket["tokens"] = preprocess_text(ticket["query"])

        analyze_tickets(cleaned_tickets)

        with open("data/cleaned_tickets.json", "w", encoding="utf-8") as file:
            json.dump(cleaned_tickets, file, indent=4)

    print("\nCleaned data saved to data/cleaned_tickets.json")
    print(f"Total valid tickets: {len(cleaned_tickets)}")


if __name__ == "__main__":
    main()

