# config.py
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

ALLOWED_DOMAINS = ["uok.edu.pk"]
CHUNK_SIZE = 1200
TOP_K = 12
CHROMA_DIR = "chroma_db"

