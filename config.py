from dotenv import load_dotenv
import os

load_dotenv()

def validate_environments():
    for k in ("OPENAI_API_KEY", "PGVECTOR_URL", "PGVECTOR_COLLECTION"):
        if not os.getenv(k):
            raise RuntimeError(f"environment variable {k} not set")