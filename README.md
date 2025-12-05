# YHH IT Solutions RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers questions about YHH IT Solutions using web-scraped data, vector embeddings, and local LLM inference via Ollama.

## 🌟 Features

- **Web Scraping**: Automated scraping of YHH IT Solutions website
- **Vector Database**: ChromaDB for semantic search
- **Local LLM**: Ollama integration (Gemma 2B, Phi-3 Mini, Llama 3.2, etc.)
- **RAG Pipeline**: Retrieves relevant context before generating answers
- **Interactive Chat**: Command-line chatbot interface

## 📋 Prerequisites

- **Python**: 3.10 or higher
- **Ollama**: Installed and running ([Download here](https://ollama.com/download))
- **RAM**: 8GB minimum (16GB recommended for larger models)
- **Storage**: ~5GB for dependencies and models

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd Gifty_point
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# Linux/Mac
python3 -m venv myenv
source myenv/bin/activate
```

### 3. Install Dependencies

> **⚠️ CRITICAL: Always activate the virtual environment first!**
> 
> **DON'T use:** `py` or `python` directly  
> **DO use:** `myenv\Scripts\python.exe` or activate the environment first

```bash
# Windows - Activate virtual environment
myenv\Scripts\activate

# Then install
pip install -r requirements.txt
```

If you see `ModuleNotFoundError`, you forgot to activate the virtual environment!

### 4. Install Ollama Model

Download a model (choose one based on your hardware):

```bash
# Lightweight (1.7GB) - Fast but less accurate
ollama pull gemma:2b

# Recommended (2.3GB) - Good balance
ollama pull phi3:mini

# Best quality (2GB) - Requires Ollama 0.5+
ollama pull llama3.2:3b
```

### 5. Run the Chatbot

```bash
# Simple interactive chat
python simple_chat.py

# Full chatbot with examples
python rag_chatbot.py
```

## 🔧 Changing the LLM Model

### Method 1: Edit `config.env` (Recommended - Easiest!)

Simply open `config.env` and change the model name:

```env
# Change this line:
OLLAMA_MODEL=gemma:2b

# To any of these:
OLLAMA_MODEL=phi3:mini       # Better accuracy
OLLAMA_MODEL=llama3.2:3b     # Best quality  
OLLAMA_MODEL=tinyllama       # Fastest (not recommended)
```

**That's it!** No code changes needed. The chatbot will automatically use your chosen model.

### Method 2: Edit Python Files Directly

**For `simple_chat.py`:**

The script now reads from `config.env`, but you can still hardcode if needed:

```python
# Line 34 (not recommended, use config.env instead)
llm = OllamaLLM(model="phi3:mini", temperature=0.3)
```

### Available Configuration Options

Edit `config.env` to customize:

```env
# Model selection
OLLAMA_MODEL=gemma:2b

# Temperature (0.0-1.0): Lower = more focused, Higher = more creative
TEMPERATURE=0.3

# Number of relevant chunks to retrieve (1-10)
RETRIEVAL_K=3

# Embedding model (advanced users only)
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Vector database directory
VECTOR_DB_DIR=vector_db
```

## 📁 Project Structure

```
Gifty_point/
├── scrape.py                  # Web scraper
├── scraped_data_full.json     # Scraped website data
├── create_vector_db.py        # Vector database creator
├── simple_chat.py             # Simple chatbot interface
├── rag_chatbot.py             # Full chatbot with examples
├── query_rag.py               # Test retrieval without LLM
├── vector_db/                 # ChromaDB storage
├── myenv/                     # Virtual environment
└── requirements.txt           # Python dependencies
```

## 🛠️ Available Scripts

### Scraping

```bash
python scrape.py
```
Scrapes YHH IT Solutions website and saves to `scraped_data_full.json`.

### Create/Update Vector Database

```bash
python create_vector_db.py
```
Creates ChromaDB vector database from scraped data.

### Query Without LLM

```bash
python query_rag.py
```
Tests vector search without LLM generation (useful for debugging).

### Interactive Chat

```bash
python simple_chat.py
```
Minimal chatbot - goes straight to interactive mode.

```bash
python rag_chatbot.py
```
Full chatbot - runs 3 example questions first, then interactive mode.

## 🎯 Model Comparison

| Model | Size | RAM Usage | Speed | Accuracy | Ollama Version |
|-------|------|-----------|-------|----------|----------------|
| **gemma:2b** | 1.7GB | ~4GB | Fast | ⭐⭐⭐ | 0.1.30+ |
| **phi3:mini** | 2.3GB | ~5GB | Medium | ⭐⭐⭐⭐ | 0.4.0+ |
| **llama3.2:3b** | 2GB | ~5GB | Medium | ⭐⭐⭐⭐⭐ | 0.5.0+ |
| tinyllama | 637MB | ~2GB | Very Fast | ⭐⭐ | 0.1.30+ |

**Recommendation**: Use `phi3:mini` or `llama3.2:3b` for best results.

## 🔄 Updating the Data

If YHH IT Solutions website changes:

1. **Re-scrape the website:**
   ```bash
   python scrape.py
   ```

2. **Delete old vector database:**
   ```bash
   # Windows
   rmdir /s /q vector_db
   
   # Linux/Mac
   rm -rf vector_db
   ```

3. **Recreate vector database:**
   ```bash
   python create_vector_db.py
   ```

4. **Test the chatbot:**
   ```bash
   python simple_chat.py
   ```

## ❓ Troubleshooting

### "ModuleNotFoundError: No module named 'langchain_community'"

**Solution**: Activate virtual environment first:
```bash
# Windows
myenv\Scripts\activate

# Linux/Mac
source myenv/bin/activate
```

Then run the script again.

### "unknown model architecture: 'phi3'"

**Solution**: Your Ollama version is too old. Update Ollama:
- Download latest from: https://ollama.com/download
- Or use `gemma:2b` which works with older versions

### Chatbot gives wrong answers

**Solutions**:
1. Use a better model (`phi3:mini` or `llama3.2:3b`)
2. Update Ollama to latest version
3. Increase `k` value in retriever (line 30 in `simple_chat.py`):
   ```python
   retriever = vectordb.as_retriever(search_kwargs={"k": 5})  # Default is 3
   ```

### Slow response times

**Solutions**:
1. Use a smaller model (`gemma:2b` or `tinyllama`)
2. Reduce temperature (makes responses faster but less creative)
3. Use GPU if available (requires CUDA setup)

## 🔐 Environment Variables

Create a `.env` file for configuration:

```env
# Model selection
OLLAMA_MODEL=phi3:mini

# Ollama server (if not default)
OLLAMA_HOST=http://localhost:11434

# Vector database settings
CHROMA_PERSIST_DIR=vector_db
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

## 📝 Example Questions

- "What services does YHH IT Solutions provide?"
- "Who is the manager of the company?"
- "Who are the UI/UX designers?"
- "What are the core values of YHHITS?"
- "What projects has YHH built?"
- "What technologies does YHH use?"

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational purposes.

## 🙏 Acknowledgments

- **YHH IT Solutions** - Data source
- **LangChain** - RAG framework
- **ChromaDB** - Vector database
- **Ollama** - Local LLM inference
- **SentenceTransformers** - Embeddings

## 📞 Support

For issues or questions:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review existing GitHub issues
3. Create a new issue with details

---

**Built with ❤️ for learning RAG and local LLM deployment**
