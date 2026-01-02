# app.py
from qa_engine import QASystem
from utils import detect_website

qa = QASystem()

print("Type your question (exit to quit):")
while True:
    q = input("Question: ")
    if q.lower() in ["exit", "quit"]:
        break

    site = detect_website(q)
    ans = qa.answer_question(site, q)

    print("\nAnswer:\n", ans)
    print("-" * 80)
