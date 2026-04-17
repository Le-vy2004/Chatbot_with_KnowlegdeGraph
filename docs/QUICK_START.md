# ⚡ QUICK START GUIDE - KGQA System

Get the KGQA system up and running in **5 minutes**!

## Step 1: Install Python (if not already)

**Windows:**
- Download from: https://www.python.org/downloads/
- Ensure Python 3.9+ is installed
- Check version: `python --version`

**Linux/macOS:**
```bash
# macOS with Homebrew
brew install python3

# Ubuntu/Debian
sudo apt-get install python3 python3-pip python3-venv
```

## Step 2: Set Up Project

```bash
# Navigate to project folder
cd d:\CSTT

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
.\venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** First installation takes ~3-5 minutes (downloads embedding model ~500MB)

## Step 4: Configure API (Optional but Recommended)

Get Free Groq API Key:
1. Visit: https://console.groq.com/keys
2. Sign up (free)
3. Copy API key
4. Create `.env` file in project root:
   ```
   GROQ_API_KEY=your_api_key_here
   ```

## Step 5: Run the App ✨

**Option A: Web Dashboard (Recommended)**
```bash
streamlit run src/apps/app.py
```
Opens automatically in browser: `http://localhost:8501`

**Option B: Command Line**
```bash
python -m src.apps.cli_demo
```

**Option C: Interactive Demo**
```bash
python -m src.apps.cli_demo interactive
```

## ✅ You're Ready!

Try asking:
- "Nhà Lý do ai sáng lập?"
- "Trần Hưng Đạo nổi tiếng với gì?"
- "Trận Bạch Đằng xảy ra năm nào?"

---

## 🐛 Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: No module named 'X'` | Run: `pip install -r requirements.txt` |
| Groq API error | Check `.env` file has correct `GROQ_API_KEY` |
| "Tìm không thấy thông tin" | Try different phrasing of question |
| Port 8501 already in use | Run: `streamlit run src/apps/app.py --server.port 8502` |
| Import errors with src.core | Ensure you're running from project root directory |

---

## 📚 Next Steps

- **Explore Code**: Check `src/core/` modules for understanding architecture
- **Modify KG**: Add entities in `src/core/config.py` → `HISTORY_TRIPLES_DATA`
- **View Logs**: Check `logs/kgqa.log` for debugging  
- **Run Tests**: `pytest tests/ -v --cov=src`
- **Read Full Docs**: See `docs/README.md` for comprehensive documentation

---

## 🧪 Verify Installation

Run the verification script to check project structure:

```bash
python src/utils/verify_project.py
```

This will check:
- ✅ All required directories exist
- ✅ All Python modules are in place
- ✅ Dependencies are listed
- ✅ Project structure is correct

---

## 📦 Project Structure

```
src/
├── core/                 # 8 core modules
│   ├── config.py        # Configuration
│   ├── kg_builder.py    # Knowledge graph
│   ├── nlp_parser.py    # Vietnamese NLP
│   ├── query_engine.py  # SPARQL queries
│   ├── retrieval.py     # Hybrid search
│   ├── answer_generator.py # LLM generation
│   ├── chatbot.py       # Orchestrator
│   └── logger_setup.py  # Logging
├── apps/                # Applications
│   ├── app.py          # Streamlit Web UI
│   ├── cli_demo.py     # CLI Interface
│   └── main.py         # Programmatic Entry
└── utils/              # Utilities
    └── verify_project.py

data/       # KG files, cache, history
models/     # Embeddings cache
logs/       # Application logs
tests/      # Unit tests
docs/       # Documentation
```

---

**Need Help?**
- Check `docs/README.md` for detailed documentation
- Review `docs/ARCHITECTURE.md` for system design
- View logs at `logs/kgqa.log` for error details
- Check Streamlit UI debug section

**Happy Questioning! 🚀**
