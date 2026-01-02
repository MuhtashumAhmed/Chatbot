import openai
from scraper import scrape_website
from vector_store import store_chunks, search_chunks
from config import CHUNK_SIZE, TOP_K, OPENAI_API_KEY


class QASystem:
    def __init__(self):
        self.client = openai.OpenAI(api_key=OPENAI_API_KEY)

    def chunk_text(self, text):
        return [text[i:i+CHUNK_SIZE] for i in range(0, len(text), CHUNK_SIZE)]

    def answer_question(self, url, question):
        text = scrape_website(url)
        if not text:
            return "No data found from website."

        chunks = self.chunk_text(text)

        store_chunks(chunks)

        relevant_chunks = search_chunks(question, TOP_K)
        context = "\n".join(relevant_chunks)

        prompt = f"""
You are an academic assistant.
Answer ONLY using the context below.

Context:
{context}

Question:
{question}

Answer:
"""

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )

        return response.choices[0].message.content.strip()
