# Insertion and Semantic Search

Semantic search project for PDF documents using LangChain, OpenAI, and PGVector.

## Requirements

- Python 3.14+
- Docker and Docker Compose
- OpenAI account (for API key)

## Installation

1. Clone the repository and navigate to the project folder

2. Copy the environment variables example file:
```bash
cp .env.example .env
```

3. Configure the environment variables in the `.env` file:
```env
OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_api_key (optional)
PGVECTOR_URL=postgresql+psycopg://postgres:postgres@localhost:5432/rag
PGVECTOR_COLLECTION=collection_name
OPENAI_MODEL=gpt-4o-mini
```

4. Start the PostgreSQL database with PGVector:
```bash
docker-compose up -d
```

5. Install Python dependencies using `uv`:
```bash
uv sync
```

## How to Use

### 1. Prepare the document

Place the PDF file you want to process in the project root with the name `document.pdf` (or change the name in the [main.py](main.py#L9) file).

### 2. Run the project

Execute the main script:
```bash
uv run main.py
```

The script will:
1. Validate environment variables
2. Ingest the PDF document into the vector database
3. Start an interactive chat in the terminal

### 3. Ask questions

After initialization, you will see the message:
```
Hello I'm an AI terminal
Write your question:
```

Type your questions about the document content and the system will semantically search for relevant information and generate answers using AI.

To exit, press `Ctrl+C`.

## Project Structure

- [main.py](main.py) - Main script that orchestrates the flow
- [ingest.py](ingest.py) - PDF document ingestion logic
- [chat.py](chat.py) - Chat system with semantic search
- [search.py](search.py) - Vector search functions
- [config.py](config.py) - Environment variables validation
- [docker-compose.yml](docker-compose.yml) - PostgreSQL with PGVector configuration

## Technologies

- **LangChain**: Framework for developing applications with LLMs
- **OpenAI**: Language models for embeddings and chat
- **PGVector**: PostgreSQL extension for vector search
- **PyPDF**: PDF file reading
