from app.agents.classifier import QuestionClassifier


classifier = QuestionClassifier()


questions = [
    "Hello",
    "What is the stock of FBR-001?",
    "What products are available?",
    "What does Ibrahim Fibres manufacture?",
    "Tell me about the official company website.",
    "Compare FBR-001 and YRN-001 and recommend the better product.",
]


for question in questions:

    result = classifier.classify(question)

    print(
        f"{question}\n"
        f"  → {result.value}\n"
    )