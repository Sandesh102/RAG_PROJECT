OLLAMA_MODEL = "gemma:2b"
TEMPERATURE = 0.3
RETRIEVAL_K = 3
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
VECTOR_DB_DIR = "vector_db"

def print_config():
    print("="*60)
    print("CURRENT CONFIGURATION")
    print("="*60)
    print(f"Ollama Model: {OLLAMA_MODEL}")
    print(f"Temperature: {TEMPERATURE}")
    print(f"Retrieval K: {RETRIEVAL_K}")
    print(f"Embedding Model: {EMBEDDING_MODEL}")
    print(f"Vector DB Directory: {VECTOR_DB_DIR}")
    print("="*60)
