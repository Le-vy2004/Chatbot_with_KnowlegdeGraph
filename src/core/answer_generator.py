"""
Answer Generator Module
Generates natural language answers from KG results using LLM
"""

import logging
from typing import List, Dict, Optional
from .config import (
    GROQ_API_KEY, GROQ_MODEL, LLM_TEMPERATURE, LLM_MAX_TOKENS,
    USE_OLLAMA_FALLBACK, OLLAMA_MODEL, OLLAMA_BASE_URL
)
from .logger_setup import setup_logger

logger = setup_logger(__name__)

try:
    from groq import Groq
    HAS_GROQ = True
    logger.info("✅ Groq client available")
except ImportError:
    logger.warning("groq library not installed")
    HAS_GROQ = False

try:
    import ollama
    HAS_OLLAMA = True
    logger.info("✅ Ollama available")
except ImportError:
    logger.warning("ollama library not installed")
    HAS_OLLAMA = False


class AnswerGenerator:
    """Generates natural language answers from KG results"""

    def __init__(self):
        self.groq_client = None
        self.use_groq = HAS_GROQ and GROQ_API_KEY != "YOUR_GROQ_API_KEY"
        self.use_ollama = USE_OLLAMA_FALLBACK and HAS_OLLAMA
        
        if self.use_groq:
            try:
                self.groq_client = Groq(api_key=GROQ_API_KEY)
                logger.info("✅ Groq client initialized")
            except Exception as e:
                logger.warning(f"Groq initialization failed: {e}. Falling back to template generation.")
                self.use_groq = False

        logger.info(f"Answer Generator initialized (Groq: {self.use_groq}, Ollama: {self.use_ollama})")

    def generate_with_groq(self, question: str, kg_results: List[str]) -> str:
        facts = "\n".join(kg_results)

        prompt = f"""Bạn là chuyên gia về Lịch sử Việt Nam.
Dựa trên thông tin từ Knowledge Graph sau:
{facts}

Hãy trả lời câu hỏi sau một cách tự nhiên, ngắn gọn, dễ hiểu và 100% bằng tiếng Việt:
{question}"""

        try:
            response = self.groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=LLM_TEMPERATURE,
                max_tokens=LLM_MAX_TOKENS
            )
            answer = response.choices[0].message.content
            logger.info("Answer generated with Groq")
            return answer
        except Exception as e:
            logger.error(f"Groq generation error: {e}")
            return self.generate_with_template(question, kg_results)

    def generate_with_ollama(self, question: str, kg_results: List[str]) -> str:
        facts = "\n".join(kg_results)

        prompt = f"""Bạn là chuyên gia về Lịch sử Việt Nam.
Dựa trên thông tin từ Knowledge Graph sau:
{facts}

Hãy trả lời câu hỏi sau một cách tự nhiên, ngắn gọn, dễ hiểu:
{question}"""

        try:
            response = ollama.generate(
                model=OLLAMA_MODEL,
                prompt=prompt,
                stream=False,
            )
            answer = response.get("response", "").strip()
            logger.info(f"Answer generated with Ollama ({OLLAMA_MODEL})")
            return answer
        except Exception as e:
            logger.error(f"Ollama generation error: {e}")
            return self.generate_with_template(question, kg_results)

    def generate_with_template(self, question: str, kg_results: List[str]) -> str:
        if not kg_results or kg_results == ["Không tìm thấy thông tin."]:
            return "Xin lỗi, tôi chưa có thông tin về câu hỏi này trong Knowledge Graph. Vui lòng thử câu hỏi khác về Lịch sử Việt Nam."

        facts = ", ".join(kg_results)

        question_lower = question.lower()

        if "năm nào" in question_lower or "năm" in question_lower:
            return f"Theo Knowledge Graph, sự kiện này xảy ra vào năm: {facts}."

        elif "nổi tiếng" in question_lower or "thành tích" in question_lower:
            return f"Người/Sự kiện này nổi tiếng vì: {facts}."

        elif "sáng lập" in question_lower:
            return f"Được sáng lập bởi: {facts}."

        elif "chỉ huy" in question_lower:
            return f"Được chỉ huy bởi: {facts}."

        elif "kinh đô" in question_lower or "thủ đô" in question_lower:
            return f"Kinh đô/Thủ đô là: {facts}."

        else:
            return f"Thông tin liên quan: {facts}."

    def generate_answer(self, question: str, kg_results: List[str]) -> str:
        if self.use_groq and self.groq_client:
            return self.generate_with_groq(question, kg_results)
        elif self.use_ollama:
            return self.generate_with_ollama(question, kg_results)
        else:
            logger.info("Using template-based answer generation")
            return self.generate_with_template(question, kg_results)

    def batch_generate(self, questions: List[Dict]) -> List[Dict]:
        results = []
        for item in questions:
            answer = self.generate_answer(item["question"], item["kg_results"])
            results.append({
                "question": item["question"],
                "kg_results": item["kg_results"],
                "answer": answer
            })
        logger.info(f"Generated answers for {len(results)} questions")
        return results

    def __repr__(self) -> str:
        return f"AnswerGenerator(groq={self.use_groq}, ollama={self.use_ollama})"
