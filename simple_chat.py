import logging
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from config import OLLAMA_MODEL, TEMPERATURE, RETRIEVAL_K, EMBEDDING_MODEL, VECTOR_DB_DIR, print_config

# Setup logging
logging.basicConfig(level=logging.WARNING)  # Less verbose

def format_docs(docs):
    """Format documents for context."""
    return "\n\n".join(doc.page_content for doc in docs)

print("\n🤖 YHH IT Solutions RAG Chatbot")
print("="*60)
print_config()
print("\nLoading... (this may take a moment)\n")

# Initialize embeddings
embeddings = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL)

# Load vector store
vectordb = Chroma(
    persist_directory=VECTOR_DB_DIR,
    embedding_function=embeddings
)

# Create retriever
retriever = vectordb.as_retriever(search_kwargs={"k": RETRIEVAL_K})

# Initialize Ollama LLM
llm = OllamaLLM(model=OLLAMA_MODEL, temperature=TEMPERATURE)

# Create prompt template
template = """You are answering questions about YHH IT Solutions.

Context: {context}

Question: {question}

CRITICAL INSTRUCTIONS:
- Read job titles VERY CAREFULLY
- Only include people whose EXACT job title matches what was asked
- List the person's name AND their job title
- If unsure, say "I'm not certain"

Answer:"""

prompt = PromptTemplate.from_template(template)

# Create RAG chain
rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print("✅ Ready! Type your questions below.")
print("   Type 'exit' or 'quit' to stop.\n")
print("="*60 + "\n")

# Interactive chat loop
while True:
    try:
        question = input("You: ").strip()
        
        if question.lower() in ['exit', 'quit', 'q', '']:
            if question.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye!")
            break
        
        print("\n🤔 Thinking...\n")
        
        # Get answer
        answer = rag_chain.invoke(question)
        
        # Get sources
        sources = retriever.invoke(question)
        
        print(f"💡 {answer}\n")
        
        # Show sources
        seen = set()
        print("📚 Sources:", end=" ")
        for doc in sources:
            url = doc.metadata.get('source', '')
            if url and url not in seen:
                print(url.replace('https://yhhits.com', ''), end=" ")
                seen.add(url)
        print("\n" + "-"*60 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        break
    except Exception as e:
        print(f"❌ Error: {e}\n")
