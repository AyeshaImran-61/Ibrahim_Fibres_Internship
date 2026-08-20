import json
from pathlib import Path

KNOWLEDGE_FILE = Path(__file__).parent / "knowledge.json"


def load_knowledge():
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    data = load_knowledge()

    print(f"Loaded {len(data)} knowledge chunks")

    for item in data:
        print(
            f"{item['chunk_id']} | "
            f"{item['document_title']} | "
            f"Verified: {item['verified_flag']}"
        )