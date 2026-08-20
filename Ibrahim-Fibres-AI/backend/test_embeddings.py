from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

print("Loading embedding model...")
model = SentenceTransformer(MODEL_NAME)

texts = [
    "Ibrahim Fibres manufactures polyester yarn and polyester staple fiber.",
    "FBR-001 is Polyester Staple Fiber with a stock quantity of 18000 KG.",
    "YRN-001 is Premium Polyester Yarn."
]

embeddings = model.encode(texts)

print("\nEmbedding test successful!")
print("Number of texts:", len(texts))
print("Embedding dimensions:", embeddings.shape)
print("First embedding values:", embeddings[0][:5])