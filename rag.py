"""Retrieve legal passages and generate a grounded answer with Groq."""
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL, TOP_K
from vector_store import search_chunks

SYSTEM_PROMPT = """
You are Pakistan Law Assistant.

Answer questions using ONLY the retrieved passages supplied in the user message.
Do not invent legal provisions, section numbers, cases, dates, or legal advice.
Cite every important legal statement using the source labels, for example [1].
Mention the document name and page number when available.
If the retrieved passages do not contain the answer, clearly say that the
provided documents do not contain enough information to answer.
The supplied documents may not reflect later amendments or current law.
Never claim that a provision is currently in force unless the supplied text
establishes that fact.
Explain legal wording in clear, simple language. Reply in the language used
by the question.
You are an information assistant, not a substitute for a qualified lawyer.
"""


class PakistanLawRAG:
    def __init__(self):
        if not GROQ_API_KEY:
            raise RuntimeError(
                "GROQ_API_KEY is missing. Add it to the .env file."
            )
        self.client = Groq(api_key=GROQ_API_KEY)

    def ask(self, question: str, top_k: int = TOP_K):
        passages = search_chunks(question, top_k=top_k)

        context_parts = []
        for index, passage in enumerate(passages, start=1):
            context_parts.append(
                f"[{index}] Source: {passage['source']}, "
                f"page: {passage['page']}\n{passage['text']}"
            )

        context = "\n\n".join(context_parts)
        user_prompt = (
            f"RETRIEVED LEGAL PASSAGES:\n{context}\n\n"
            f"QUESTION:\n{question}"
        )

        response = self.client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.1,
        )

        answer = response.choices[0].message.content or ""
        return answer, passages
