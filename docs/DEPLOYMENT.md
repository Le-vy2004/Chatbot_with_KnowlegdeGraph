# 🚀 DEPLOYMENT & USAGE GUIDE

## Complete Guide to Deploy and Use KGQA System

### Prerequisites
- Python 3.9+
- 4GB RAM
- 2GB free disk space
- Internet connection (for first-time dependencies)

---

## 🔧 Installation & Setup

### Step 1: Create Virtual Environment

**Windows:**
```batch
cd d:\CSTT
python -m venv venv
.\venv\Scripts\activate
```

**Linux/MacOS:**
```bash
cd /path/to/CSTT
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install All Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Estimated Time:** 3-5 minutes
**Download Size:** ~800MB (mainly embedding model)

### Step 3: Configure API Key (Strongly Recommended)

#### Option A: Using .env file (Recommended)

1. Get free Groq API key: https://console.groq.com/keys
2. Create `.env` file in project root:
   ```
   GROQ_API_KEY=gsk_YOUR_ACTUAL_KEY_HERE
   ```
3. Save and close

#### Option B: Hardcode in Code (Not Recommended)
Edit `src/core/config.py`:
```python
GROQ_API_KEY = "gsk_YOUR_ACTUAL_KEY_HERE"
```

#### Option C: No API (Uses Free Template Generation)
- Works completely offline
- Answers less natural but functional
- Skip this step

### Step 4: (Optional) Set Up Local LLM with Ollama

If you want completely local/offline operation:

1. **Install Ollama:**
   - Download: https://ollama.ai
   - Run installer and follow prompts

2. **Download Model:**
   ```bash
   ollama pull llama2
   # or: ollama pull gemma:2b (smaller)
   ```
   Estimated: 4-6GB download first time

3. **Configure in Code:**
   Edit `src/core/config.py`:
   ```python
   USE_OLLAMA_FALLBACK = True
   OLLAMA_MODEL = "llama2"
   OLLAMA_BASE_URL = "http://localhost:11434"
   ```

4. **Start Ollama:**
   ```bash
   ollama serve
   ```
   (Keep in background terminal)

---

## ▶️ Running the Application

### Option 1: Web Dashboard (Recommended) 🌐

```bash
# Make sure you're in activated venv
streamlit run src/apps/app.py
```

**What happens:**
- Browser automatically opens to `http://localhost:8501`
- Interactive Q&A interface loads
- Real-time responses with debug info

**Features:**
- Beautiful modern UI
- Conversation history
- System statistics
- Debug information display
- One-click example questions
- Response caching

**Stop Server:** Press `Ctrl+C` in terminal

### Option 2: Command Line Interface 💻

**Interactive Mode:**
```bash
python -m src.apps.cli_demo
```

Then type questions and press Enter:
```
❓ Your question: Nhà Lý do ai sáng lập?
⏳ Processing...
📌 Question: Nhà Lý do ai sáng lập?

💬 Answer:
Người/Sự kiện này được sáng lập bởi: Lý Thái Tổ.
...
```

**Batch Testing Mode:**
```bash
python -m src.apps.cli_demo batch
```

Runs 6 predefined test questions and shows results.

### Option 3: Programmatic Usage 🐍

In your Python code:

```python
from src.apps.main import initialize_kgqa_system

# Initialize once
chatbot = initialize_kgqa_system()

# Ask questions
questions = [
    "Nhà Lý do ai sáng lập?",
    "Trần Hưng Đạo nổi tiếng với gì?",
]

for q in questions:
    response = chatbot.answer_question(q)
    print(f"Q: {q}")
    print(f"A: {response['answer']}")
    print(f"Confidence: {response['confidence']:.0%}\n")
```

---

## 🧪 Testing

### Run Unit Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test
pytest tests/test_chatbot.py::TestChatbot::test_answer_question -v
```

**Expected Output:**
```
tests/test_chatbot.py::TestKGBuilder::test_kg_initialization PASSED
tests/test_chatbot.py::TestNLPParser::test_tokenization PASSED
tests/test_chatbot.py::TestQueryEngine::test_sparql_generation PASSED
...
======================== 12 passed in 1.23s ========================
```

### Verify Project Structure

```bash
python src/utils/verify_project.py
```

This checks that all files and directories are in place.

---

## 📊 Example Usage Scenarios

### Scenario 1: Quick Single Question

```bash
python -m src.apps.cli_demo
```

```
❓ Your question: Quang Trung nổi tiếng với chiến thắng nào?

💬 Answer:
Người/Sự kiện này nổi tiếng vì: Chiến thắng Ngọc Hồi - Đống Đa.

📊 Metrics:
   • Intent: famousFor
   • Entity: Quang Trung
   • Confidence: 95%
   • Time: 0.234s
```

### Scenario 2: Batch Processing

```python
from src.apps.main import initialize_kgqa_system

chatbot = initialize_kgqa_system()

questions = [
    "Nhà Lý do ai sáng lập?",
    "Trần Hưng Đạo nổi tiếng với gì?",
    "Trận Bạch Đằng xảy ra năm nào?",
]

responses = chatbot.batch_answer(questions)

for r in responses:
    print(f"Q: {r['question']}")
    print(f"A: {r['answer']}")
    print(f"Time: {r['processing_time']}s")
    print("---")
```

### Scenario 3: Web Interface

```bash
streamlit run src/apps/app.py
```

Then in browser:
1. Type: "Hồ Chí Minh nổi tiếng với sự kiện gì?"
2. Click "Gửi"
3. See answer, metrics, and debug info
4. Expand "Chi Tiết Xử Lý" to see NLP + SPARQL steps

---

## 🔍 Understanding Results

### Response Structure

```python
response = {
    "question": "Nhà Lý do ai sáng lập?",
    "answer": "Được sáng lập bởi: Lý Thái Tổ.",
    "kg_results": ["Lý Thái Tổ"],
    "entity": "Nhà Lý",
    "intent": "foundedBy",
    "confidence": 0.95,
    "processing_time": 0.342,
    "debug_info": {
        "nlp_result": {...},
        "sparql_query": "SELECT ?answer WHERE...",
        "entity_uri": "http://example.org/vn_history/Nha_Ly"
    }
}
```

### Interpreting Metrics

| Metric | What It Means | Good Range |
|--------|---------------|-----------|
| **Confidence** | How sure is the intent | 70-100% |
| **Time** | Processing duration | <2 seconds |
| **Entity** | Main topic recognized | Matches query |
| **Intent** | Type of question | Correct relation |

---

## 🐛 Troubleshooting

### Issue 1: Import Errors

**Error:** `ModuleNotFoundError: No module named 'underthesea'`

**Solution:**
```bash
pip install --upgrade -r requirements.txt
```

### Issue 2: API Key Issues

**Error:** `groq.APIConnectionError`

Check in terminal:
```bash
# Linux/Mac
echo $GROQ_API_KEY

# Windows PowerShell
Get-ChildItem Env:GROQ_API_KEY
```

Solution:
- Ensure `.env` file exists with correct key
- Or update `src/core/config.py` directly
- Or use template-based generation (no API needed)

### Issue 3: Port Already in Use

**Error:** `Address already in use: ('localhost', 8501)`

**Solution:**
```bash
streamlit run src/apps/app.py --server.port 8502
```

Or kill existing Streamlit:
```bash
# Linux/Mac
lsof -i :8501 | xargs kill -9

# Windows
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

### Issue 4: Out of Memory

**Error:** `MemoryError` during embeddings

**Solution:**
- Close other applications
- Disable embeddings (but slower):
  ```python
  USE_UNDERTHESEA = False  # In src/core/config.py
  ```

### Issue 5: "Không tìm thấy thông tin"

**Reason:** Entity not in KG
**Solution:** 
- Add to HISTORY_TRIPLES_DATA in `src/core/config.py`
- Or rephrase the question
- Or use "Trần" instead of "Trần Hưng Đạo"

---

## 📈 Performance Optimization

### 1. Enable Caching

Edit `src/core/config.py`:
```python
USE_CACHE = True
CACHE_TTL = 3600  # 1 hour
```

First response: ~1-2s
Cached response: ~50ms (40x faster!)

### 2. Use Local LLM

- Setup Ollama (see above)
- Faster inference
- No API calls
- Privacy-preserving

### 3. Batch Process Questions

```python
questions = ["Q1", "Q2", "Q3"]
responses = chatbot.batch_answer(questions)
# Faster than individual calls
```

### 4. Monitor Logs

```bash
tail -f logs/kgqa.log  # Live updates
```

---

## 📚 Additional Resources

### Configuration Reference

Edit `src/core/config.py` to customize:

```python
# LLM Backend
GROQ_API_KEY = "gsk_..."          # Groq API
USE_OLLAMA_FALLBACK = False       # Local LLM
LLM_TEMPERATURE = 0.7              # Creativity level

# NLP Settings
USE_UNDERTHESEA = True             # Vietnamese NLP
MIN_CONFIDENCE = 0.4               # Intent threshold

# Caching
USE_CACHE = True
CACHE_TTL = 3600                   # Seconds

# Logging
LOG_LEVEL = "INFO"                 # DEBUG/INFO/WARNING
```

### Knowledge Graph Data

Add Vietnamese history facts in `src/core/config.py`:

```python
HISTORY_TRIPLES_DATA = {
    "dynasties": [
        {"id": "Nha_Ly", "name": "Nhà Lý", ...},
    ],
    "heroes": [
        {"id": "Tran_Hung_Dao", "name": "Trần Hưng Đạo", ...},
    ],
}
```

### Supported Questions

**Pattern: "[Entity]? [Question]?"**

- "Nhà Lý do ai sáng lập?" (foundedBy)
- "Trần Hưng Đạo nổi tiếng với gì?" (famousFor)
- "Trận Bạch Đằng xảy ra năm nào?" (year)
- "Nhà Lý có kinh đô gì?" (capital)
- "Trận [Battle] do ai chỉ huy?" (ledBy)

---

## 🎯 Next Steps

### Learning

1. Read `docs/README.md` - Full documentation
2. Read `docs/PROJECT_SUMMARY.md` - What was built
3. Read `docs/ARCHITECTURE.md` - Design details
4. Review `src/core/config.py` - All settings

### Customization

1. Add more entities to KG
2. Add more intents
3. Modify LLM prompts
4. Integrate with DBpedia/Wikidata

### Deployment

1. Set up on server (Linux recommended)
2. Use Docker for portability
3. Set up CI/CD pipeline
4. Add authentication/API keys

---

## 💡 Tips & Tricks

### Tip 1: Debug Slow Responses
```bash
LOG_LEVEL = "DEBUG"  # See detailed steps
# Then check logs/kgqa.log
```

### Tip 2: Clear Cache
```python
chatbot.clear_cache()
```

### Tip 3: Off-line Mode
```python
USE_OLLAMA_FALLBACK = True
GROQ_API_KEY = "DISABLED"
```

### Tip 4: Improve Vietnamese
```python
USE_UNDERTHESEA = True  # Best for Vietnamese
```

### Tip 5: See KG Content
```python
from src.core.kg_builder import KGBuilder
kg = KGBuilder()
print(f"Total triples: {kg.get_triples_count()}")
```

---

## 🎓 Learning Path

**Beginner:**
1. Run `streamlit run src/apps/app.py`
2. Ask sample questions
3. View debug info
4. Explore UI

**Intermediate:**
1. Run `python -m src.apps.cli_demo`
2. Look at responses structure
3. Read `src/core/config.py`
4. Add custom entities

**Advanced:**
1. Review module code in `src/core/`
2. Add new intents
3. Integrate external data
4. Deploy to production

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] `python -c "import rdflib; print('✅ rdflib OK')"` 
- [ ] `python -c "import underthesea; print('✅ underthesea OK')"` 
- [ ] `python -c "import streamlit; print('✅ Streamlit OK')"` 
- [ ] `python -m src.apps.cli_demo batch` runs without errors
- [ ] `streamlit run src/apps/app.py` opens browser successfully
- [ ] Asking a question returns an answer
- [ ] Logs appear in `logs/kgqa.log`
- [ ] KG file exists in `data/vn_history_kg.ttl`

---

## 📞 Getting Help

1. **For errors:** Check `logs/kgqa.log`
2. **For configuration:** See `src/core/config.py` comments
3. **For usage:** See `docs/README.md` examples
4. **For architecture:** See `docs/ARCHITECTURE.md`
5. **For quick start:** See `docs/QUICK_START.md`

---

**Ready to deploy! 🚀**

Start with: `streamlit run src/apps/app.py`

Enjoy your Vietnamese History Q&A System! 🇻🇳
