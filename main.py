from config import validate_environments
from src.ingest import ingest_document
from src.chat import chat

validate_environments()

def main():
    try:
        ingest_document("document.pdf")
    except Exception as e:
        raise Exception(f"failed to ingest document: {e}")
    
    print("Hello I'm an AI terminal")

    try:
        while True:
            question = input("Write your question: ")
            result = chat(user_question=question)
            print(f"Chat Response:\n {result}")
    except KeyboardInterrupt:
        print("\\Finishing...")
        return

if __name__ == "__main__":
    main()
