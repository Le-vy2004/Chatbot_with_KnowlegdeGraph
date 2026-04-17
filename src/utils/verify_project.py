"""
KGQA Project Verification Script
Checks all files and components are in place
Run with: python verify_project.py
"""

import os
from pathlib import Path
import json

def verify_project():
    """Verify all project files exist and are structured correctly"""
    
    project_root = Path(".")
    
    print("=" * 80)
    print("🔍 KGQA PROJECT VERIFICATION")
    print("=" * 80)
    
    required_structure = {
        "src/core": [
            "__init__.py", "config.py", "logger_setup.py", "kg_builder.py",
            "nlp_parser.py", "query_engine.py", "retrieval.py",
            "answer_generator.py", "chatbot.py"
        ],
        "src/apps": [
            "__init__.py", "app.py", "cli_demo.py", "main.py"
        ],
        "src/utils": [
            "__init__.py"
        ],
        ".": [
            "requirements.txt", "README.md", "QUICK_START.md", "PROJECT_SUMMARY.md",
            "ARCHITECTURE.md", "DEPLOYMENT.md", ".env.example", "pytest.ini"
        ]
    }
    
    required_dirs = ["data", "models", "logs", "tests", "docs"]
    
    print("\n📁 Checking Directories...")
    dir_ok = True
    for dir_name in required_dirs:
        dir_path = project_root / dir_name
        status = "✅" if dir_path.exists() else "❌"
        print(f"  {status} {dir_name}/")
        if not dir_path.exists():
            dir_ok = False
            dir_path.mkdir(parents=True, exist_ok=True)
    
    print("\n📄 Checking Module Structure...")
    total_files = 0
    files_found = 0
    
    for directory, files in required_structure.items():
        print(f"\n  {directory}/:")
        for file_name in files:
            total_files += 1
            if directory == ".":
                file_path = project_root / file_name
            else:
                file_path = project_root / directory / file_name
            
            if file_path.exists():
                try:
                    size_kb = file_path.stat().st_size / 1024
                    status = "✅"
                    print(f"    {status} {file_name} ({size_kb:.1f} KB)")
                    files_found += 1
                except:
                    print(f"    {status} {file_name}")
                    files_found += 1
            else:
                status = "❌"
                print(f"    {status} {file_name} (MISSING)")
    
    print("\n" + "=" * 80)
    print("📊 VERIFICATION SUMMARY")
    print("=" * 80)
    print(f"  Files Present:   {files_found}/{total_files}")
    print(f"  Directories OK:  {'✅ YES' if dir_ok else '❌ NO'}")
    
    print("\n📦 Dependencies Check...")
    try:
        with open("requirements.txt", "r") as f:
            packages = [line.strip() for line in f if line.strip() and not line.startswith("#")]
            print(f"  ✅ requirements.txt found ({len(packages)} packages)")
    except FileNotFoundError:
        print("  ❌ requirements.txt not found")
    
    print("\n" + "=" * 80)
    if files_found == total_files and dir_ok:
        print("✅ PROJECT VERIFICATION PASSED - All files present!")
        print("\n🚀 Next Steps:")
        print("  1. pip install -r requirements.txt")
        print("  2. python -m streamlit run src/apps/app.py")
        print("  3. Or: python -m src.apps.cli_demo")
    else:
        print("⚠️  VERIFICATION WARNING - Some files missing")
        print("  Check above for ❌ marks and missing files")
    
    print("\n" + "=" * 80)


def print_file_tree():
    """Print visual file structure"""
    print("\n🗂️  PROJECT FILE STRUCTURE")
    print("=" * 80)
    
    structure = """
d:\\CSTT/
├── src/                                          # Source code
│   ├── __init__.py
│   ├── core/                                      # Core KGQA modules
│   │   ├── __init__.py
│   │   ├── config.py                              # Configuration
│   │   ├── logger_setup.py                        # Logging
│   │   ├── kg_builder.py                          # KG Management
│   │   ├── nlp_parser.py                          # Vietnamese NLP
│   │   ├── query_engine.py                        # SPARQL Engine
│   │   ├── retrieval.py                           # Hybrid Search
│   │   ├── answer_generator.py                    # Answer Generation
│   │   └── chatbot.py                             # Orchestrator
│   │
│   ├── apps/                                      # Applications
│   │   ├── __init__.py
│   │   ├── app.py                                 # Streamlit Web UI
│   │   ├── cli_demo.py                            # CLI Interface
│   │   └── main.py                                # Programmatic Entry
│   │
│   └── utils/                                     # Utilities
│       └── __init__.py
│
├── docs/                                          # Documentation
│   ├── README.md                                  # Full documentation
│   ├── QUICK_START.md                             # Quick start guide
│   ├── PROJECT_SUMMARY.md                         # Project overview
│   ├── ARCHITECTURE.md                            # Architecture details
│   └── DEPLOYMENT.md                              # Deployment guide
│
├── data/                                          # Data & Cache
│   ├── vn_history_kg.ttl (auto-generated)         # RDF store
│   ├── test_questions.json
│   └── conversation_history.json (auto-generated)
│
├── models/                                        # ML Models
│   └── embeddings.pkl (auto-generated)
│
├── logs/                                          # Application Logs
│   └── kgqa.log (auto-generated)
│
├── tests/                                         # Unit Tests
│   ├── __init__.py
│   └── test_chatbot.py
│
├── Configuration Files
│   ├── requirements.txt                           # Python dependencies
│   ├── .env.example                               # Environment template
│   ├── pytest.ini                                 # Pytest config
│   └── __init__.py                                # Package init
│
└── CongNgheTriThuc.ipynb                          # Original Jupyter notebook
"""
    print(structure)


if __name__ == "__main__":
    verify_project()
    print_file_tree()
    print("\n✨ Verification complete!")
