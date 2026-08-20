from agent import AgentOrchestrator


agent = AgentOrchestrator()


questions = [
    "What is the stock of FBR-001?",
    "Tell me about the official company website.",
    "What does Ibrahim Fibres manufacture?",
    "Compare FBR-001 and YRN-001 and recommend the better product."
]


for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    result = agent.process_request(question)

    print("RESULT:")
    print(result)