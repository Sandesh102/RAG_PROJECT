import os
from dotenv import load_dotenv

# Load configuration
load_dotenv('config.env')

# Ollama settings
OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', 'gemma:2b')
TEMPERATURE = float(os.getenv('TEMPERATURE', '0.3'))
RETRIEVAL_K = int(os.getenv('RETRIEVAL_K', '3'))

# Embedding settings
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')
VECTOR_DB_DIR = os.getenv('VECTOR_DB_DIR', 'vector_db')

# Print current configuration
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
