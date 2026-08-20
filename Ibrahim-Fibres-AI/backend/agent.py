import re
from app.agents.classifier import QuestionClassifier, QuestionType
from app.tools.oracle_tool import OracleTool
from app.tools.website_tool import WebsiteTool
from app.tools.rag_tool import RAGTool


class AgentOrchestrator:

    def __init__(self):
        print("Initializing Agent Orchestrator...")
        self.classifier = QuestionClassifier()
        self.oracle_tool = OracleTool()
        self.website_tool = WebsiteTool()
        self.rag_tool = RAGTool()
        print("Agent Orchestrator ready.")

    def extract_product_codes(self, message: str):
        return re.findall(r"\b(?:FBR|YRN|TXT)-\d{3}\b", message.upper())

    def process_request(self, message: str):
        classification = self.classifier.classify(message)

        print(f"Question: {message}")
        print(f"Classification: {classification.value}")

        # DATABASE
        if classification == QuestionType.DATABASE:
            product_codes = self.extract_product_codes(message)
            evidence = []
            if product_codes:
                for code in product_codes:
                    res = self.oracle_tool.get_product(code)
                    evidence.append(res)
                
                first_product = evidence[0]
                if first_product.get("success"):
                    answer = (
                        f"The current stock of {first_product['product_code']} "
                        f"({first_product['product_name']}) is "
                        f"{first_product['stock_quantity']:,} {first_product['unit_of_measure']}."
                    )
                else:
                    answer = f"Product code {product_codes[0]} not found in database."
            else:
                evidence = [{"success": False, "error": "No product code found in question."}]
                answer = "Please provide a valid product code (e.g., FBR-001)."

            return {
                "question": message,
                "classification": classification.value,
                "evidence": evidence,
                "answer": answer
            }

        # KNOWLEDGE / RAG
        elif classification == QuestionType.KNOWLEDGE:
            results = self.rag_tool.search(message)
            if results:
                best_match = results[0]
                answer = best_match["chunk_text"]
            else:
                answer = "I could not find relevant information in the verified knowledge base."

            return {
                "question": message,
                "classification": classification.value,
                "evidence": results,
                "answer": answer
            }

        # WEBSITE
        elif classification == QuestionType.WEBSITE:
            evidence = self.website_tool.fetch_page()
            if isinstance(evidence, dict) and evidence.get("success"):
                answer = evidence.get("content", "Website information retrieved successfully.")
            else:
                # Fallback to RAG knowledge base on website SSL failure
                rag_results = self.rag_tool.search(message)
                if rag_results:
                    answer = rag_results[0]["chunk_text"]
                    evidence = {"website": evidence, "rag_fallback": rag_results}
                else:
                    answer = "The official website is https://igcpk.com/, but live content is currently unavailable."

            return {
                "question": message,
                "classification": classification.value,
                "evidence": evidence,
                "answer": answer
            }

        # COMPLEX
        elif classification == QuestionType.COMPLEX:
            product_codes = self.extract_product_codes(message)
            if not product_codes:
                product_codes = ["FBR-001", "YRN-001"]

            oracle_results = [self.oracle_tool.get_product(code) for code in product_codes]
            rag_results = self.rag_tool.search(message)
            evidence = {"oracle": oracle_results, "rag": rag_results}

            answer = (
                f"Retrieved database records for {', '.join(product_codes)} "
                f"along with relevant knowledge base context."
            )

            return {
                "question": message,
                "classification": classification.value,
                "evidence": evidence,
                "answer": answer
            }

        # FALLBACK
        else:
            results = self.rag_tool.search(message)
            answer = results[0]["chunk_text"] if results else "No information available."
            return {
                "question": message,
                "classification": classification.value,
                "evidence": results,
                "answer": answer
            }