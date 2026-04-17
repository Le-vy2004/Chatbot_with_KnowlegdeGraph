"""
Configuration module for KGQA System
Centralized settings for KG, LLM, embeddings, and logging
"""

import os
from pathlib import Path

# ============ PROJECT PATHS ============
PROJECT_ROOT = Path(__file__).parent.parent.parent  # Navigate from src/core to project root
DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
LOG_DIR = PROJECT_ROOT / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
MODEL_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

KG_FILE = DATA_DIR / "vn_history_kg.ttl"
CACHE_FILE = DATA_DIR / "cache.pkl"
EMBEDDINGS_FILE = MODEL_DIR / "embeddings.pkl"

# ============ KNOWLEDGE GRAPH ============
KG_NAMESPACE = "http://example.org/vn_history/"
KG_FORMAT = "turtle"  # RDF format

# Hardcoded Vietnamese History Triples
HISTORY_TRIPLES_DATA = {
    "dynasties": [
        {"id": "Nha_Ly", "name": "Nhà Lý", "founded_by": "Ly_Thai_To", "year": "1009", "capital": "Thăng Long"},
        {"id": "Nha_Nguyen", "name": "Nhà Nguyễn", "founded_by": "Nguyen_Phuc_Anh", "year": "1802", "capital": "Huế"},
    ],
    "heroes": [
        {"id": "Ly_Thai_To", "name": "Lý Thái Tổ", "famous_for": "Thành lập Nhà Lý", "era": "1009-1054"},
        {"id": "Tran_Hung_Dao", "name": "Trần Hưng Đạo", "famous_for": "Chiến thắng Nguyên Mông", "battle": "Bach_Dang"},
        {"id": "Quang_Trung", "name": "Quang Trung", "famous_for": "Chiến thắng Ngọc Hồi - Đống Đa", "year": "1789"},
        {"id": "Ho_Chi_Minh", "name": "Hồ Chí Minh", "famous_for": "Tuyên ngôn Độc lập", "year": "1945"},
        {"id": "Ngo_Quyen", "name": "Ngô Quyền", "famous_for": "Trận Bạch Đằng", "year": "938"},
    ],
    "battles": [
        {"id": "Bach_Dang", "name": "Trận Bạch Đằng", "year": "938", "led_by": "Ngo_Quyen"},
    ]
}

# ============ NLP & EMBEDDINGS ============
EMB_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"  # Hỗ trợ tiếng Việt
USE_UNDERTHESEA = True  # Tốt nhất cho tiếng Việt
MIN_CONFIDENCE = 0.4  # Threshold cho intent detection

# Intent & Relation Keywords (Tiếng Việt + English)
INTENT_KEYWORDS = {
    "foundedBy": ["người sáng lập", "vua đầu tiên", "ai sáng lập", "founded by", "thành lập bởi"],
    "year": ["năm nào", "năm", "ra đời", "xảy ra năm", "ngày tháng", "when"],
    "famousFor": ["nổi tiếng với", "thành tích", "famous for", "chiến thắng"],
    "battle": ["trận", "chiến thắng", "battle", "cuộc chiến"],
    "ledBy": ["do ai chỉ huy", "do ai lãnh đạo", "led by", "chỉ huy bởi"],
    "capital": ["kinh đô", "thủ đô", "capital"],
}

# ============ LLM ============
# Groq API (free tier)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "YOUR_GROQ_API_KEY")
GROQ_MODEL = "llama-3.1-8b-instant"  # Fast + free on Groq
LLM_TEMPERATURE = 0.7
LLM_MAX_TOKENS = 400

# Fallback: Local LLM (Ollama) settings
USE_OLLAMA_FALLBACK = False
OLLAMA_MODEL = "llama2"  # or "gemma:2b", "phi:latest"
OLLAMA_BASE_URL = "http://localhost:11434"

# ============ LOGGING ============
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = LOG_DIR / "kgqa.log"

# ============ CACHING ============
USE_CACHE = True
CACHE_TTL = 3600  # seconds

# ============ EVALUATION ============
EVAL_METRICS = ["accuracy", "f1", "response_time"]
TEST_QUESTIONS_FILE = DATA_DIR / "test_questions.json"

# ============ STREAMLIT CONFIG ============
STREAMLIT_THEME = "dark"
STREAMLIT_PAGE_TITLE = "🤖 KGQA - Lịch Sử Việt Nam"
STREAMLIT_LAYOUT = "wide"
