import requests
import logging

logging.basicConfig(
    level = logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s"
)

API_URL = "https://jsonplaceholder.typicode.com/posts"

def get_fallback_documents():
    logging.warning("using fallback mock documents.")

    return [
         {
            "doc_id": 101,
            "title": "Introduction to Artificial Intelligence",
            "content": "Artificial Intelligence allows machines to perform tasks that normally require human intelligence.",
            "word_count": 14
        },
        {
            "doc_id": 102,
            "title": "Introduction to Machine Learning",
            "content": "Machine Learning enables computers to learn patterns from data and improve their performance.",
            "word_count": 13
        }
    ]

def fetch_posts():

    try:
        logging.info("Starting API request...")

        response= requests.get(API_URL , timeout=10)

        response.raise_for_status()

        posts = response.json()

        logging.info("API request successfull.")

        documents = []

        for post in posts[:5]:

            document = {
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": post["body"].replace("\n", " ").strip(),
                "word_count": len(post["body"].split())
            }

            documents.append(document)

        return documents
    except requests.exceptions.Timeout:
        logging.error("API request timedout.")

    except requests.exceptions.ConnectionError:

        logging.error("Connection error. Check your internet connection.")

    except requests.exceptions.HTTPError as error:

        logging.error(f"HTTP error occurred: {error}")

    except requests.exceptions.RequestException as error:

        logging.error(f"API request failed: {error}")

    except (ValueError, KeyError, TypeError) as error:

        logging.error(f"Invalid API response: {error}")

    # Return fallback if API fails
    return get_fallback_documents()

def main():
    documents = fetch_posts()

    print("\n Fetched Documents:\n")

    for document in documents:
        print(document)

    print(f"\nTotal documents: {len(documents)}")


if __name__ == "__main__":
    main()
