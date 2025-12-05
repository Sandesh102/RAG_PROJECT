import json
import os
import logging
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def create_vector_db():
    try:
        #  Load Data
        logging.info("Loading scraped data...")
        if not os.path.exists('scraped_data_full.json'):
            logging.error("scraped_data_full.json not found!")
            return

        with open('scraped_data_full.json', 'r', encoding='utf-8') as f:
            data = json.load(f)

        documents = []
        for item in data:
            # Create a document for each page
            # We include title and url in metadata
            doc = Document(
                page_content=item['content'],
                metadata={
                    "source": item['url'],
                    "title": item['title']
                }
            )
            documents.append(doc)
        
        logging.info(f"Loaded {len(documents)} documents.")

        # 2. Split Text
        logging.info("Splitting text into chunks...")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
        chunks = text_splitter.split_documents(documents)
        logging.info(f"Created {len(chunks)} chunks.")

        # 3. Initialize Embeddings
        logging.info("Initializing embeddings (all-MiniLM-L6-v2)...")
        # Using a local model so no API key is needed
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

        # 4. Create/Update Vector Store
        logging.info("Creating Chroma vector store...")
        persist_directory = "vector_db"
        
        # Create and persist the vector store
        vectordb = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=persist_directory
        )
        
        logging.info(f"✅ Vector database created successfully in '{persist_directory}'")

    except Exception as e:
        logging.error(f"Error creating vector database: {e}")

if __name__ == "__main__":
    create_vector_db()
