from app.agents.answer_generator import AnswerGenerator


generator = AnswerGenerator()

question = "What is the stock of FBR-001?"

evidence = {
    "product_code": "FBR-001",
    "product_name": "Polyester Staple Fiber",
    "unit_price": 620,
    "unit_of_measure": "KG",
    "stock_quantity": 18000,
    "status": "ACTIVE"
}

answer = generator.generate(question, evidence)

print("\nANSWER:")
print(answer)