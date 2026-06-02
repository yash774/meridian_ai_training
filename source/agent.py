import os
from openai import OpenAI
from dotenv import load_dotenv

from source.rag_pipeline import RAGPipeline

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class FinancialAgent:

    def __init__(self):
        self.rag = RAGPipeline()

    def run(self, question: str):

        # STEP 1: Retrieve relevant policy context
        context = self.rag.retrieve(question)

        if not context or len(context.strip()) == 0:
            context = "NO RELEVANT POLICY CONTEXT FOUND"

        # STEP 2: Build strong grounded prompt
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a strict financial policy assistant.\n"
                    "You answer only using provided policy context.\n\n"
                    "RULES:\n"
                    "- Use ONLY given policies\n"
                    "- Do NOT assume or hallucinate\n"
                    "- If answer is not present, reply exactly: "
                    "'Not found in provided policies.'\n"
                    "- Be concise, accurate, and professional\n"
                )
            },
            {
                "role": "user",
                "content": f"""
POLICY CONTEXT:
{context}

QUESTION:
{question}

TASK:
Find the most relevant policy clause and answer based strictly on it.
"""
            }
        ]

        # STEP 3: Call LLM
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0
        )

        return response.choices[0].message.content