# app.py
from qa_engine import QASystem
from utils import detect_website

qa_system = QASystem()

print("Type your question (exit to quit):")
while True:
    question = input("Question: ")
    if question.lower() in ["exit", "quit"]:
        break

    website = detect_website(question)
    answer = qa_system.answer_question(website, question)
    print("\nAnswer:\n", answer)
    print("-" * 80)
