from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from knowledge_loader import load_knowledge


class RAGTool:

    def __init__(self):
        print("Loading embedding model...")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        print("Loading knowledge...")
        self.chunks = load_knowledge()

        self.texts = [
            chunk["chunk_text"]
            for chunk in self.chunks
        ]

        print(f"Loaded {len(self.chunks)} knowledge chunks")

        self.embeddings = self.model.encode(
            self.texts,
            normalize_embeddings=True
        )

    def search(self, question, top_k=2):

        query_embedding = self.model.encode(
            [question],
            normalize_embeddings=True
        )

        similarities = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        ranked_indices = similarities.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            chunk = self.chunks[index].copy()

            chunk["similarity"] = round(
                float(similarities[index]), 4
            )

            results.append(chunk)

        return results


if __name__ == "__main__":

    rag = RAGTool()

    questions = [
        "What does Ibrahim Fibres manufacture?",
        "Tell me about the official company information.",
        "How does the manufacturing system work?"
    ]

    for question in questions:

        print("\n" + "=" * 70)
        print(f"QUESTION: {question}")
        print("=" * 70)

        results = rag.search(question)

        for result in results:

            print(f"\nTitle: {result['document_title']}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Verified: {result['verified_flag']}")
            print(f"Similarity: {result['similarity']}")
            print(f"Evidence: {result['chunk_text']}")