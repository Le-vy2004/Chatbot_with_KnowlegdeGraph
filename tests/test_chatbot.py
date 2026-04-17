"""
Unit Tests for KGQA System
Run with: pytest tests/ -v
"""

import pytest
from pathlib import Path
import sys

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from kg_builder import KGBuilder
from nlp_parser import NLPParser
from query_engine import QueryEngine
from answer_generator import AnswerGenerator
from retrieval import HybridRetriever
from chatbot import KGQAChatbot


class TestKGBuilder:
    """Tests for KGBuilder"""

    def test_kg_initialization(self):
        """Test KG initialization"""
        kg = KGBuilder(load_from_file=False)
        assert kg is not None
        assert kg.get_triples_count() > 0

    def test_get_entity_by_name(self):
        """Test entity lookup by name"""
        kg = KGBuilder(load_from_file=False)
        entity = kg.get_entity_by_name("Lý")
        assert entity is not None


class TestNLPParser:
    """Tests for NLPParser"""

    def test_tokenization(self):
        """Test Vietnamese tokenization"""
        parser = NLPParser()
        tokens = parser.tokenize("Nhà Lý do ai sáng lập")
        assert len(tokens) > 0

    def test_intent_detection(self):
        """Test intent detection"""
        parser = NLPParser()
        result = parser.detect_intent("Nhà Lý do ai sáng lập?")
        assert result["intent"] is not None
        assert result["confidence"] > 0

    def test_entity_extraction(self):
        """Test entity mention extraction"""
        parser = NLPParser()
        entities = parser.extract_entity_mentions("Trần Hưng Đạo là ai?")
        assert len(entities) > 0


class TestQueryEngine:
    """Tests for QueryEngine"""

    def test_sparql_generation(self):
        """Test SPARQL query generation"""
        kg = KGBuilder(load_from_file=False)
        engine = QueryEngine(kg)

        # Build a query
        query = engine.build_sparql_query("year", kg.EX.Nha_Ly)
        assert query is not None
        assert "SELECT" in query

    def test_entity_finding(self):
        """Test entity URI finding"""
        kg = KGBuilder(load_from_file=False)
        engine = QueryEngine(kg)

        uri = engine.find_entity_uri("Lý")
        assert uri is not None


class TestAnswerGenerator:
    """Tests for AnswerGenerator"""

    def test_template_generation(self):
        """Test template-based answer generation"""
        gen = AnswerGenerator()
        answer = gen.generate_with_template(
            "Nhà Lý ra đời năm nào?",
            ["1009"]
        )
        assert len(answer) > 0
        assert "1009" in answer


class TestChatbot:
    """Tests for main Chatbot"""

    @pytest.fixture
    def chatbot_instance(self):
        """Create chatbot instance for tests"""
        kg = KGBuilder(load_from_file=False)
        nlp = NLPParser()
        query = QueryEngine(kg)
        gen = AnswerGenerator()
        retr = HybridRetriever(kg, query)
        return KGQAChatbot(kg, nlp, query, gen, retr)

    def test_answer_question(self, chatbot_instance):
        """Test full question answering pipeline"""
        response = chatbot_instance.answer_question("Nhà Lý do ai sáng lập?")

        assert response is not None
        assert "question" in response
        assert "answer" in response
        assert len(response["answer"]) > 0

    def test_batch_answer(self, chatbot_instance):
        """Test batch question answering"""
        questions = [
            "Nhà Lý do ai sáng lập?",
            "Trần Hưng Đạo nổi tiếng với gì?"
        ]

        responses = chatbot_instance.batch_answer(questions)
        assert len(responses) == 2
        assert all("answer" in r for r in responses)

    def test_cache_functionality(self, chatbot_instance):
        """Test response caching"""
        question = "Nhà Lý do ai sáng lập?"

        # First call
        response1 = chatbot_instance.answer_question(question)

        # Second call (should be from cache)
        response2 = chatbot_instance.answer_question(question)

        assert response1["answer"] == response2["answer"]

    def test_stats(self, chatbot_instance):
        """Test statistics retrieval"""
        stats = chatbot_instance.get_stats()

        assert "cache_size" in stats
        assert "kg_triples" in stats
        assert stats["kg_triples"] > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
