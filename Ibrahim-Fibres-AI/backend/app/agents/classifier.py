from enum import Enum


class QuestionType(Enum):
    DATABASE = "DATABASE"
    WEBSITE = "WEBSITE"
    KNOWLEDGE = "KNOWLEDGE"
    COMPLEX = "COMPLEX"
    GENERAL = "GENERAL"


class QuestionClassifier:

    def classify(self, question: str) -> QuestionType:
        q = question.lower().strip()

        # -------------------------------------------------
        # COMPLEX questions
        # -------------------------------------------------
        complex_keywords = [
            "compare",
            "comparison",
            "recommend",
            "which is better",
            "best product",
            "difference between",
        ]

        if any(keyword in q for keyword in complex_keywords):
            return QuestionType.COMPLEX

        # -------------------------------------------------
        # DATABASE questions
        # Current numerical / transactional information
        # -------------------------------------------------
        database_keywords = [
            "stock",
            "inventory",
            "price",
            "cost",
            "quantity",
            "available quantity",
            "how many",
            "product code",
            "fbr-",
            "yrn-",
            "order",
            "customer",
        ]

        if any(keyword in q for keyword in database_keywords):
            return QuestionType.DATABASE

        # -------------------------------------------------
        # WEBSITE questions
        # Explicit request for live/official website
        # -------------------------------------------------
        website_keywords = [
            "official website",
            "website url",
            "website link",
            "official site",
            "company website",
            "visit the website",
        ]

        if any(keyword in q for keyword in website_keywords):
            return QuestionType.WEBSITE

        # -------------------------------------------------
        # KNOWLEDGE / RAG questions
        # Company information stored in knowledge base
        # -------------------------------------------------
        knowledge_keywords = [
            "what does ibrahim fibres manufacture",
            "what does ibrahim fibres make",
            "tell me about ibrahim fibres",
            "about ibrahim fibres",
            "company information",
            "company overview",
            "manufacturing",
            "manufacture",
            "products",
            "product information",
            "production",
            "production system",
            "how does manufacturing work",
            "vision",
            "mission",
            "core values",
            "polyester",
            "textile",
            "yarn",
            "fiber",
        ]

        if any(keyword in q for keyword in knowledge_keywords):
            return QuestionType.KNOWLEDGE

        # -------------------------------------------------
        # GENERAL → RAG
        #
        # We deliberately route unknown/general questions
        # to RAG first so verified knowledge can answer them.
        # -------------------------------------------------
        return QuestionType.GENERAL