"""
NLP Parser Module
Vietnamese NLP processing with underthesea
Intent detection, entity recognition, relation extraction
"""

import logging
from typing import Dict, List, Optional, Tuple
from .config import INTENT_KEYWORDS, USE_UNDERTHESEA, MIN_CONFIDENCE
from .logger_setup import setup_logger

logger = setup_logger(__name__)

# Try to use underthesea for Vietnamese processing
try:
    if USE_UNDERTHESEA:
        from underthesea import word_tokenize, pos_tag, ner
        logger.info("✅ Using underthesea for Vietnamese NLP")
        HAS_UNDERTHESEA = True
    else:
        HAS_UNDERTHESEA = False
except ImportError:
    logger.warning("underthesea not installed. Using basic string operations.")
    HAS_UNDERTHESEA = False

# For semantic similarity - sentence embeddings
try:
    from sentence_transformers import SentenceTransformer, util
    EMB_MODEL = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    HAS_EMBEDDINGS = True
    logger.info("✅ Embeddings model loaded")
except ImportError:
    logger.warning("sentence-transformers not available. Intent detection will use keyword matching only.")
    HAS_EMBEDDINGS = False


class NLPParser:
    """Vietnamese NLP Parser with intent & entity recognition"""

    def __init__(self):
        """Initialize NLP parser"""
        self.intent_keywords = INTENT_KEYWORDS
        self.min_confidence = MIN_CONFIDENCE
        logger.info("NLP Parser initialized")

    def tokenize(self, text: str) -> List[str]:
        """Tokenize Vietnamese text"""
        text = text.lower().strip()
        if HAS_UNDERTHESEA:
            tokens = word_tokenize(text)
            logger.debug(f"Tokens (underthesea): {tokens}")
            return tokens
        else:
            tokens = text.split()
            return tokens

    def pos_tag(self, tokens: List[str]) -> List[Tuple[str, str]]:
        """POS tagging for Vietnamese"""
        if not HAS_UNDERTHESEA:
            logger.debug("POS tagging not available (underthesea required)")
            return [(token, "NN") for token in tokens]
        
        text = " ".join(tokens)
        tagged = pos_tag(text)
        logger.debug(f"POS tags: {tagged}")
        return tagged

    def ner(self, text: str) -> List[Tuple[str, str]]:
        """Named Entity Recognition for Vietnamese"""
        if not HAS_UNDERTHESEA:
            logger.debug("NER not available (underthesea required)")
            return []
        
        entities = ner(text)
        logger.debug(f"Entities: {entities}")
        return entities

    def detect_intent(self, question: str) -> Dict[str, any]:
        """Detect intent from question using keyword + semantic similarity"""
        question_lower = question.lower()
        best_intent = None
        best_confidence = 0
        matched_keywords = []

        # Keyword-based matching
        for intent, keywords in self.intent_keywords.items():
            for keyword in keywords:
                if keyword in question_lower:
                    best_intent = intent
                    best_confidence = 0.8
                    matched_keywords.append(keyword)
                    break

        # Semantic similarity (if available)
        if not best_intent and HAS_EMBEDDINGS:
            try:
                question_emb = EMB_MODEL.encode([question], convert_to_tensor=True)
                
                for intent, keywords in self.intent_keywords.items():
                    keyword_embs = EMB_MODEL.encode(keywords, convert_to_tensor=True)
                    similarities = util.pytorch_cos_sim(question_emb, keyword_embs)
                    max_sim = similarities.max().item()
                    
                    if max_sim > best_confidence and max_sim >= self.min_confidence:
                        best_confidence = max_sim
                        best_intent = intent
                        matched_keywords = [keywords[similarities.argmax().item()]]
                        
                logger.debug(f"Semantic intent detection: {best_intent} ({best_confidence:.2f})")
            except Exception as e:
                logger.warning(f"Error in semantic intent detection: {e}")

        return {
            "intent": best_intent,
            "confidence": best_confidence,
            "keywords_matched": matched_keywords
        }

    def extract_entity_mentions(self, text: str) -> List[str]:
        """Extract entity mentions from text"""
        entity_keywords = {
            "Nhà Lý": ["lý", "nhà lý"],
            "Trần Hưng Đạo": ["trần hưng đạo", "trần hưng"],
            "Trận Bạch Đằng": ["bạch đằng"],
            "Quang Trung": ["quang trung"],
            "Hồ Chí Minh": ["hồ chí minh", "bác hồ"],
            "Nhà Nguyễn": ["nguyễn", "nhà nguyễn"],
            "Ngô Quyền": ["ngô quyền"],
            "Lý Thái Tổ": ["lý thái tổ"],
        }

        text_lower = text.lower()
        mentions = []

        for entity, keywords in entity_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    mentions.append(entity)
                    break

        logger.debug(f"Entity mentions: {mentions}")
        return mentions

    def understand_question(self, question: str) -> Dict:
        """Full NLP pipeline"""
        tokens = self.tokenize(question)
        intent_result = self.detect_intent(question)
        entities = self.extract_entity_mentions(question)

        result = {
            "question": question,
            "tokens": tokens,
            "intent": intent_result["intent"],
            "intent_confidence": intent_result["confidence"],
            "entities": entities,
            "keyword_matches": intent_result["keywords_matched"]
        }

        logger.debug(f"Question understanding result: {result}")
        return result

    def __repr__(self) -> str:
        return f"NLPParser(underthesea={HAS_UNDERTHESEA}, embeddings={HAS_EMBEDDINGS})"
