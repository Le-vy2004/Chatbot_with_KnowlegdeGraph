"""
CLI Demo - Command line interface for KGQA
Run with: python -m src.apps.cli_demo
"""

import sys
from pathlib import Path
from typing import List

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core import (
    KGBuilder, NLPParser, QueryEngine, AnswerGenerator, HybridRetriever,
    KGQAChatbot, setup_logger
)

logger = setup_logger(__name__)


def print_separator(title: str = ""):
    """Print formatted separator"""
    print("\n" + "=" * 80)
    if title:
        print(f"  {title}")
        print("=" * 80)


def format_response(response: dict):
    """Format and print response nicely"""
    print(f"\n📌 Question: {response['question']}")
    print(f"\n💬 Answer:\n{response['answer']}")
    print(f"\n📊 Metrics:")
    print(f"   • Intent: {response['intent']}")
    print(f"   • Entity: {response['entity']}")
    print(f"   • Confidence: {response['confidence']:.2%}")
    print(f"   • Time: {response['processing_time']}s")


def main():
    print_separator("🤖 KGQA: Vietnamese History Question Answering System")
    
    print("\n🔄 Initializing components...")
    
    try:
        print("  • Building Knowledge Graph...")
        kg_builder = KGBuilder(load_from_file=True)
        
        print("  • Initializing NLP Parser...")
        nlp_parser = NLPParser()
        
        print("  • Setting up Query Engine...")
        query_engine = QueryEngine(kg_builder)
        
        print("  • Initializing Answer Generator...")
        answer_generator = AnswerGenerator()
        
        print("  • Setting up Hybrid Retriever...")
        retriever = HybridRetriever(kg_builder, query_engine)
        
        print("  • Initializing Chatbot...")
        chatbot = KGQAChatbot(
            kg_builder=kg_builder,
            nlp_parser=nlp_parser,
            query_engine=query_engine,
            answer_generator=answer_generator,
            retriever=retriever
        )
        
        print("\n✅ All components initialized successfully!\n")
        
        stats = chatbot.get_stats()
        print(f"📊 System Stats:")
        print(f"   • Knowledge Base: {stats['kg_triples']} triples")
        print(f"   • Cache: {stats['cache_size']} responses")
        
        print_separator("Interactive Mode")
        print("\n💡 Example questions:")
        print("   • Nhà Lý do ai sáng lập?")
        print("   • Trần Hưng Đạo nổi tiếng với gì?")
        print("   • Trận Bạch Đằng xảy ra năm nào?")
        print("   • Type 'exit' to quit\n")
        
        while True:
            question = input("❓ Your question: ").strip()
            
            if question.lower() == 'exit':
                print("\n👋 Goodbye!")
                break
            
            if not question:
                print("⚠️  Please enter a question")
                continue
            
            print("\n⏳ Processing...")
            response = chatbot.answer_question(question)
            format_response(response)
            
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        print(f"\n❌ Error: {e}")


def batch_test():
    """Run batch test on predefined questions"""
    print_separator("🧪 Batch Test Mode")
    
    kg_builder = KGBuilder(load_from_file=True)
    nlp_parser = NLPParser()
    query_engine = QueryEngine(kg_builder)
    answer_generator = AnswerGenerator()
    retriever = HybridRetriever(kg_builder, query_engine)
    chatbot = KGQAChatbot(kg_builder, nlp_parser, query_engine, answer_generator, retriever)
    
    test_questions = [
        "Nhà Lý do ai sáng lập?",
        "Trần Hưng Đạo nổi tiếng với chiến thắng nào?",
        "Trận Bạch Đằng xảy ra năm nào?",
        "Quang Trung nổi tiếng với gì?",
        "Nhà Nguyễn được thành lập năm nào?",
        "Hồ Chí Minh nổi tiếng với sự kiện gì?",
    ]
    
    print(f"\n🧪 Running {len(test_questions)} test questions...\n")
    
    results = chatbot.batch_answer(test_questions)
    
    for i, response in enumerate(results, 1):
        print_separator(f"Test {i}/{len(test_questions)}")
        print(f"Q: {response['question']}")
        print(f"A: {response['answer'][:100]}...")
        print(f"Confidence: {response['confidence']:.2%}")
        print(f"Time: {response['processing_time']}s")
    
    print_separator("Test Summary")
    total_time = sum(r['processing_time'] for r in results)
    avg_confidence = sum(r['confidence'] for r in results) / len(results)
    print(f"\n📈 Batch Results:")
    print(f"   • Total Time: {total_time:.2f}s")
    print(f"   • Average Time/Q: {total_time/len(results):.2f}s")
    print(f"   • Average Confidence: {avg_confidence:.2%}")
    print(f"   • Total Questions: {len(results)}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "batch":
        batch_test()
    else:
        main()
