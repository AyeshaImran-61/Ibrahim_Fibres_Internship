import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class AnswerGenerator:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set.")

        self.client = genai.Client(api_key=api_key)

    def generate(self, question: str, evidence):

        prompt = f"""
You are the AI assistant for Ibrahim Fibres.

Answer the user's question using ONLY the supplied evidence.

Rules:
- Do not invent facts.
- Prefer verified evidence.
- For current numerical/product data, use Oracle evidence.
- If evidence is insufficient, clearly say so.
- Give a concise professional answer.
- Do not mention internal tools, classifiers, embeddings, or agent architecture.

USER QUESTION:
{question}

EVIDENCE:
{json.dumps(evidence, indent=2, default=str)}

FINAL ANSWER:
"""

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text