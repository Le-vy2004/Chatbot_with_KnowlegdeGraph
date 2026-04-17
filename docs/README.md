# 🤖 KGQA - Knowledge Graph Question Answering for Vietnamese History

A professional, modular **Knowledge Graph Question Answering (KGQA)** system that answers questions about Vietnamese history using semantic web technologies, semantic search, and LLMs.

## 🎯 Features

✨ **Core Capabilities:**
- **Knowledge Graph**: RDF-based KG with Vietnamese history facts (dynasties, heroes, battles)
- **Vietnamese NLP**: Deep NLP with `underthesea` library for proper Vietnamese processing
- **Semantic Search**: Hybrid retrieval combining keyword + semantic similarity (embeddings)
- **Intelligent Intent Detection**: Recognize question intents (foundedBy, year, famousFor, etc.)
- **SPARQL Queries**: Dynamic SPARQL generation for flexible KG querying
- **LLM Integration**: Groq LLM with template-based fallback
- **Persistent KG**: Auto-save/load KG from TTL files
- **Web UI**: Interactive Streamlit dashboard
- **Response Caching**: LRU caching for performance
- **Full Logging**: Comprehensive logging for debugging
- **Error Handling**: Robust exception handling throughout

## 🏗️ Architecture

**Modular Design with Clear Separation of Concerns:**

```
config.py                 # Configuration & Constants
├── logger_setup.py       # Logging utility
├── kg_builder.py         # RDFlib KG Management
├── nlp_parser.py         # Vietnamese NLP Processing
├── query_engine.py       # SPARQL Query Generation & Execution
├── retrieval.py          # Hybrid Semantic + Keyword Search
├── answer_generator.py   # LLM-based Answer Generation
├── chatbot.py            # Main KGQA Orchestrator
└── app.py               # Streamlit Web Application
```

### Data Flow

```
User Question
    ↓
NLP Parser (underthesea)
    └─ Intent Detection
    └─ Entity Extraction
    ↓
Hybrid Retriever
    ├─ Semantic Search (embeddings)
    └─ Keyword Search
    ↓
Query Engine
    └─ SPARQL Generation & Execution
    ↓
Answer Generator
    ├─ Groq LLM (primary)
    ├─ Ollama Fallback (local)
    └─ Template Generation (always works)
    ↓
Cached Response
```

## 📋 Requirements

- **Python**: 3.9+
- **OS**: Windows / Linux / macOS
- **RAM**: 4GB+ recommended
- **Disk**: 2GB for dependencies

## 🚀 Quick Start

See [QUICK_START.md](QUICK_START.md) for installation and usage instructions.

## 📁 Project Structure

```
src/
├── core/                 # Core KGQA modules
│   ├── config.py
│   ├── logger_setup.py
│   ├── kg_builder.py
│   ├── nlp_parser.py
│   ├── query_engine.py
│   ├── retrieval.py
│   ├── answer_generator.py
│   └── chatbot.py
├── apps/                 # Applications
│   ├── app.py           # Streamlit Web UI
│   ├── cli_demo.py      # CLI Interface
│   └── main.py          # Programmatic Entry
└── utils/               # Utilities
    └── verify_project.py

docs/                     # Documentation
    ├── README.md
    ├── QUICK_START.md
    ├── ARCHITECTURE.md
    ├── DEPLOYMENT.md
    └── PROJECT_SUMMARY.md

data/                     # Data & Cache
models/                   # ML Models
logs/                     # Application Logs
tests/                    # Unit Tests
```

## 📖 Documentation

- **[QUICK_START.md](QUICK_START.md)** - Installation & basic usage
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design & module details
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Production deployment guide
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - High-level overview

## 📚 Key Technologies

| Technology | Purpose |
|-----------|---------|
| **RDFlib** | Knowledge Graph (RDF management) |
| **underthesea** | Vietnamese NLP (tokenization, POS, NER) |
| **sentence-transformers** | Semantic embeddings for similarity |
| **Groq API** | Free LLM inference |
| **Streamlit** | Web UI framework |
| **SPARQL** | Graph query language |

## 🎮 Usage Overview

### Web UI (Recommended)
```bash
streamlit run src/apps/app.py
```

### Command Line
```bash
python -m src.apps.cli_demo
```

### Programmatic
```python
from src.apps.main import initialize_kgqa_system
chatbot = initialize_kgqa_system()
response = chatbot.answer_question("Nhà Lý do ai sáng lập?")
```

## 🧪 Testing

```bash
pytest tests/ -v --cov=src
```

## 📊 Example Q&A

| Question | Answer |
|----------|--------|
| "Nhà Lý do ai sáng lập?" | "Nhà Lý được sáng lập bởi Lý Thái Tổ..." |
| "Trần Hưng Đạo nổi tiếng với gì?" | "Trần Hưng Đạo nổi tiếng vì Chiến thắng Nguyên Mông..." |
| "Trận Bạch Đằng xảy ra năm nào?" | "Trận Bạch Đằng xảy ra vào năm 938..." |

## 🔧 Configuration

Edit `src/core/config.py` to customize:

```python
# LLM Settings
GROQ_API_KEY = "your_api_key"
GROQ_MODEL = "llama-3.1-8b-instant"
LLM_TEMPERATURE = 0.7

# NLP
USE_UNDERTHESEA = True
MIN_CONFIDENCE = 0.4

# Caching
USE_CACHE = True
CACHE_TTL = 3600  # seconds
```

## 🚁 Performance Tips

1. **Enable Caching**: Enabled by default
2. **Use Embeddings**: First run ~30s (downloads model), then <100ms per query
3. **Local LLM**: Use Ollama for offline operation
4. **Batch Processing**: Use `batch_answer()` for multiple questions

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Module not found | Run `pip install -r requirements.txt` |
| Groq API error | Set `GROQ_API_KEY` in `.env` file |
| Slow first run | Embeddings model downloads ~500MB (cached after) |
| No Ollama connection | Install Ollama or disable in config |

## 📝 License

MIT License - Free to use and modify

## 👨‍💻 Support

For issues and questions:
1. Check documentation files
2. Review logs in `logs/kgqa.log`
3. Check Streamlit UI debug section

---

**Happy Questioning! 🚀**
