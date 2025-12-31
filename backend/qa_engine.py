# qa_engine.py
import openai
from scraper import scrape_website
from config import CHUNK_SIZE, TOP_K, OPENAI_API_KEY

class QASystem:
    def __init__(self):
        self.client = openai.OpenAI(api_key=OPENAI_API_KEY)

    def chunk_text(self, text: str):
        chunks = []
        for i in range(0, len(text), CHUNK_SIZE):
            chunks.append(text[i:i+CHUNK_SIZE])
        return chunks

    def answer_question(self, url: str, question: str) -> str:
        text = scrape_website(url)
        if not text:
            return "No data found from website."

        chunks = self.chunk_text(text)
        context = " ".join(chunks[:TOP_K])

        prompt = f"""
        You are a helpful assistant. Answer the following question based on the context below:

        Context:
        {context}

        Question: {question}

        Answer:
        """

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )

        return response.choices[0].message.content.strip()
