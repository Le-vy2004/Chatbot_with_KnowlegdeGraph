"""
Main entry point - Initialize and run KGQA system programmatically
Usage: python -m src.apps.main
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core import (
    KGBuilder, NLPParser, QueryEngine, AnswerGenerator, HybridRetriever, KGQAChatbot, setup_logger
)

logger = setup_logger(__name__)


def initialize_kgqa_system():
    """Initialize the complete KGQA system"""
    logger.info("🚀 Initializing KGQA System...")
    
    kg_builder = KGBuilder(load_from_file=True)
    logger.info(f"✅ KG loaded: {kg_builder.get_triples_count()} triples")
    
    nlp_parser = NLPParser()
    logger.info("✅ NLP Parser initialized")
    
    query_engine = QueryEngine(kg_builder)
    logger.info("✅ Query Engine initialized")
    
    answer_generator = AnswerGenerator()
    logger.info("✅ Answer Generator initialized")
    
    retriever = HybridRetriever(kg_builder, query_engine)
    logger.info("✅ Retriever initialized")
    
    chatbot = KGQAChatbot(
        kg_builder=kg_builder,
        nlp_parser=nlp_parser,
        query_engine=query_engine,
        answer_generator=answer_generator,
        retriever=retriever
    )
    
    logger.info("✅ KGQA System fully initialized!")
    return chatbot


def main():
    """Simple demo when run as main module"""
    chatbot = initialize_kgqa_system()
    
    questions = [
        "Nhà Lý do ai sáng lập?",
        "Trần Hưng Đạo nổi tiếng với gì?",
        "Trận Bạch Đằng xảy ra năm nào?",
    ]
    
    print("\n" + "="*80)
    print("KGQA - Vietnamese History Q&A Demo")
    print("="*80 + "\n")
    
    for q in questions:
        response = chatbot.answer_question(q)
        print(f"Q: {q}")
        print(f"A: {response['answer']}\n")


if __name__ == "__main__":
    main()
