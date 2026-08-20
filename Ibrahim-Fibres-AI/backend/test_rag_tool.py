from app.tools.rag_tool import RAGTool


rag = RAGTool()


questions = [
    "What does Ibrahim Fibres manufacture?",
    "Tell me about the official company information.",
    "What products are available?",
    "How does the manufacturing system work?",
]


for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = rag.search(
        question,
        top_k=2
    )

    for result in results:

        print("\nTitle:", result["document_title"])
        print("Chunk ID:", result["chunk_id"])
        print("Verified:", result["verified_flag"])
        print("Status:", result["status"])
        print("Similarity:", round(result["similarity"], 4))
        print("Evidence:", result["chunk_text"])