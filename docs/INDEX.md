# 📚 KGQA Documentation Index

Welcome to the Vietnamese History Knowledge Graph Question Answering (KGQA) System documentation!

## 🚀 Quick Navigation

### For New Users
👉 Start here: **[QUICK_START.md](QUICK_START.md)**
- 5-minute installation guide
- Running the application
- Basic usage examples
- Quick troubleshooting

### For Overview
📖 **[README.md](README.md)**
- Project features and capabilities
- Technology stack
- Architecture overview
- Example Q&A

### For Detailed Setup & Usage
🛠️ **[DEPLOYMENT.md](DEPLOYMENT.md)**
- Complete installation guide
- Configuration options
- Running all interfaces (Web, CLI, API)
- Performance optimization
- Comprehensive troubleshooting

### For System Design
🏗️ **[ARCHITECTURE.md](ARCHITECTURE.md)**
- Complete module breakdown
- Data flow diagrams
- Design patterns
- Technical specifications

### For Project Summary
📋 **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)**
- What was accomplished
- Improvements over original
- Feature implementations
- Code statistics

---

## 📖 Documentation Structure

```
Root Level Documentation:
├── QUICK_START.md          ⚡ START HERE (5 minutes)
├── DEPLOYMENT.md           🛠️ Complete setup & usage
├── ARCHITECTURE.md         🏗️ System design details
├── PROJECT_SUMMARY.md      📋 Project overview
└── README.md              📚 Full documentation

This File:
└── INDEX.md               📍 This navigation guide
```

---

## 🎯 Choose Your Path

### "I want to get started immediately" ⚡
1. Read **[QUICK_START.md](QUICK_START.md)** (5 min)
2. Run: `streamlit run src/apps/app.py`
3. Ask questions in browser!

### "I want to understand how it works" 🧠
1. Read **[README.md](README.md)** (15 min)
2. Read **[ARCHITECTURE.md](ARCHITECTURE.md)** (20 min)
3. Review code in `src/core/`

### "I need complete setup instructions" 🛠️
1. Read **[DEPLOYMENT.md](DEPLOYMENT.md)** (30 min)
2. Follow step-by-step guide
3. Verify with `python src/utils/verify_project.py`

### "I want to see what was built" 📊
1. Read **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** (15 min)
2. Review `src/core/` modules
3. Check `tests/test_chatbot.py`

---

## 🔍 Find Information By Topic

### Installation & Setup
- **Initial Setup** → [QUICK_START.md - Step 1-4](QUICK_START.md#step-1-install-python)
- **API Configuration** → [DEPLOYMENT.md - Step 3](DEPLOYMENT.md#step-3-configure-api-key)
- **Ollama Setup** → [DEPLOYMENT.md - Step 4](DEPLOYMENT.md#step-4-optional-set-up-local-llm-with-ollama)

### Running the Application
- **Web Dashboard** → [DEPLOYMENT.md - Option 1](DEPLOYMENT.md#option-1-web-dashboard-recommended-)
- **Command Line** → [DEPLOYMENT.md - Option 2](DEPLOYMENT.md#option-2-command-line-interface-)
- **Programmatic** → [DEPLOYMENT.md - Option 3](DEPLOYMENT.md#option-3-programmatic-usage-)

### Architecture & Design
- **Module Overview** → [ARCHITECTURE.md - Module Details](ARCHITECTURE.md#module-details)
- **Data Flow** → [ARCHITECTURE.md - Data Flow](ARCHITECTURE.md#-data-flow)
- **Dependency Graph** → [ARCHITECTURE.md - Dependencies](ARCHITECTURE.md#-dependencies)

### Usage & Examples
- **Example Questions** → [README.md - Example Q&A](README.md#-example-qa)
- **Usage Scenarios** → [DEPLOYMENT.md - Example Scenarios](DEPLOYMENT.md#-example-usage-scenarios)
- **Batch Processing** → [DEPLOYMENT.md - Scenario 2](DEPLOYMENT.md#scenario-2-batch-processing)

### Troubleshooting
- **Quick Fixes** → [QUICK_START.md - Troubleshooting](QUICK_START.md#-troubleshooting-quick-fixes)
- **Detailed Solutions** → [DEPLOYMENT.md - Troubleshooting](DEPLOYMENT.md#-troubleshooting)
- **Configuration** → [DEPLOYMENT.md - Configuration Reference](DEPLOYMENT.md#configuration-reference)

### Project Information
- **Accomplishments** → [PROJECT_SUMMARY.md - Accomplishments](PROJECT_SUMMARY.md#-what-was-accomplished)
- **Improvements** → [PROJECT_SUMMARY.md - Key Improvements](PROJECT_SUMMARY.md#-key-improvements-over-original)
- **Technology Stack** → [PROJECT_SUMMARY.md - Stack](PROJECT_SUMMARY.md#-technology-stack)

---

## 🎓 Recommended Reading Order

### For Quick Start (15 minutes)
1. This file (2 min)
2. [QUICK_START.md](QUICK_START.md) (5 min)
3. Run app: `streamlit run src/apps/app.py` (8 min)

### For Complete Understanding (1 hour)
1. [README.md](README.md) - Features & Overview (15 min)
2. [ARCHITECTURE.md](ARCHITECTURE.md) - System Design (20 min)  
3. [DEPLOYMENT.md](DEPLOYMENT.md) - Setup & Configuration (15 min)
4. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - What Was Built (10 min)

### For Developers (2 hours)
1. [ARCHITECTURE.md](ARCHITECTURE.md) - System design (30 min)
2. [README.md](README.md) - Features (20 min)
3. Review `src/core/` module code (60 min)
4. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Implementation details (10 min)

---

## 📂 Project Directory Guide

```
d:\CSTT/
├── docs/                        ← YOU ARE HERE
│   ├── INDEX.md                Main navigation (this file)
│   ├── README.md               Full documentation
│   ├── QUICK_START.md          5-minute setup
│   ├── DEPLOYMENT.md           Complete usage guide
│   ├── ARCHITECTURE.md         System design
│   └── PROJECT_SUMMARY.md      Project overview
│
├── src/                         ← Source code
│   ├── core/                   8 core modules
│   │   ├── config.py
│   │   ├── kg_builder.py
│   │   ├── nlp_parser.py
│   │   ├── query_engine.py
│   │   ├── retrieval.py
│   │   ├── answer_generator.py
│   │   ├── chatbot.py
│   │   └── logger_setup.py
│   │
│   ├── apps/                   Entry points
│   │   ├── app.py             Streamlit Web UI
│   │   ├── cli_demo.py        CLI Interface
│   │   └── main.py            Programmatic API
│   │
│   └── utils/                  Utilities
│       └── verify_project.py   Verification script
│
├── data/                        ← Runtime data
│   ├── vn_history_kg.ttl       RDF knowledge graph
│   └── conversation_history.json
│
├── models/                      ← ML models
│   └── embeddings.pkl          (auto-generated)
│
├── logs/                        ← Application logs
│   └── kgqa.log
│
├── tests/                       ← Unit tests
│   └── test_chatbot.py
│
├── requirements.txt             ← Dependencies
├── .env.example                ← Environment template
└── pytest.ini                  ← Test configuration
```

---

## ✅ Quick Checklist

### Installation
- [ ] Python 3.9+ installed
- [ ] Virtual environment created
- [ ] `pip install -r requirements.txt` successful
- [ ] `.env` file configured (optional)

### Verification
- [ ] `python src/utils/verify_project.py` passes
- [ ] `python -m src.apps.cli_demo batch` runs
- [ ] `streamlit run src/apps/app.py` opens browser

### Learning
- [ ] Read QUICK_START.md
- [ ] Ask test questions in web UI
- [ ] Review debug information
- [ ] Check logs/kgqa.log

---

## 🆘 Need Help?

### If you're stuck on:
- **Installation** → See [DEPLOYMENT.md - Installation Section](DEPLOYMENT.md#-installation--setup)
- **Errors** → See [DEPLOYMENT.md - Troubleshooting](DEPLOYMENT.md#-troubleshooting)
- **Usage** → See [DEPLOYMENT.md - Running the Application](DEPLOYMENT.md#️-running-the-application)
- **Configuration** → See [DEPLOYMENT.md - Configuration Reference](DEPLOYMENT.md#configuration-reference)
- **Architecture** → See [ARCHITECTURE.md](ARCHITECTURE.md)

### Error Messages
| Error | Solution |
|-------|----------|
| `ModuleNotFoundError` | See [DEPLOYMENT.md - Issue 1](DEPLOYMENT.md#issue-1-import-errors) |
| `APIConnectionError` | See [DEPLOYMENT.md - Issue 2](DEPLOYMENT.md#issue-2-api-key-issues) |
| Port already in use | See [DEPLOYMENT.md - Issue 3](DEPLOYMENT.md#issue-3-port-already-in-use) |
| Memory error | See [DEPLOYMENT.md - Issue 4](DEPLOYMENT.md#issue-4-out-of-memory) |
| No results found | See [DEPLOYMENT.md - Issue 5](DEPLOYMENT.md#issue-5-không-tìm-thấy-thông-tin) |

---

## 🚀 Getting Started Right Now

### In 5 minutes:
```bash
# 1. Install
pip install -r requirements.txt

# 2. Set API key (optional)
echo "GROQ_API_KEY=your_key" > .env

# 3. Run web app
streamlit run src/apps/app.py

# 4. Ask questions in browser!
```

### In terminal:
```bash
# Or interactive Q&A
python -m src.apps.cli_demo

# Or test batch mode
python -m src.apps.cli_demo batch
```

---

## 📞 Quick Links

- **GitHub Issues** → Report bugs
- **Documentation** → You're reading it!
- **Logs** → `logs/kgqa.log` for debugging
- **Code** → `src/core/` for implementation details

---

## 📝 Document Versions

All documentation is current as of the latest release and covers:
- ✅ Python 3.9+
- ✅ New src/ folder structure
- ✅ Compatible dependencies (numpy 1.26.3, scikit-learn 1.3.2)
- ✅ All entry points (Web, CLI, API)

---

**Start with [QUICK_START.md](QUICK_START.md) and enjoy experimenting! 🎉**
