# Project Files Overview

## 📂 Essential Files (12 total)

### Configuration & Setup
1. **`config.env`** - User configuration (change model here!)
2. **`config.py`** - Configuration loader (don't edit)
3. **`requirements.txt`** - Python dependencies
4. **`.gitignore`** - Git exclusions

### Documentation
5. **`README.md`** - Complete documentation and setup guide

### Data & Scraping
6. **`scrape.py`** - Web scraper for YHH IT Solutions
7. **`scraped_data_full.json`** - Scraped website data
8. **`create_vector_db.py`** - Creates ChromaDB vector database

### Chatbot Scripts
9. **`simple_chat.py`** - ⭐ **Main chatbot** (use this!)
10. **`rag_chatbot.py`** - Full chatbot with example questions
11. **`query_rag.py`** - Test retrieval without LLM (debugging)

### Utilities
12. **`run_chatbot.bat`** - Windows launcher (double-click to run)

### Directories
- **`myenv/`** - Virtual environment (don't commit to Git)
- **`vector_db/`** - ChromaDB storage (auto-generated)

## 🚀 Quick Start

1. **Setup**: `pip install -r requirements.txt`
2. **Configure**: Edit `config.env` to choose model
3. **Run**: `python simple_chat.py` or double-click `run_chatbot.bat`

## 🔧 Which File to Use?

| Task | File |
|------|------|
| **Chat with bot** | `simple_chat.py` or `run_chatbot.bat` |
| **Change model** | Edit `config.env` |
| **Re-scrape website** | `python scrape.py` |
| **Update vector DB** | `python create_vector_db.py` |
| **Test retrieval** | `python query_rag.py` |
| **See examples** | `python rag_chatbot.py` |

## 🗑️ Deleted Files

These were removed as unnecessary:
- `check_data.py` - Old testing script
- `test_accuracy.py` - Testing script
- `SETUP.md` - Redundant with README
- `config.env.example` - Redundant with config.env

---

**Total: 12 files + 2 directories = Clean and organized!** ✅
