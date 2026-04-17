"""
Chatbot Module
Orchestrates the entire KGQA pipeline
"""

import logging
from typing import Dict, List, Optional
from functools import lru_cache
from time import time
from .config import USE_CACHE, CACHE_TTL
from .logger_setup import setup_logger

logger = setup_logger(__name__)


class KGQAChatbot:
    """Main KGQA Chatbot orchestrator"""

    def __init__(self, kg_builder, nlp_parser, query_engine, answer_generator, retriever):
        self.kg_builder = kg_builder
        self.nlp_parser = nlp_parser
        self.query_engine = query_engine
        self.answer_generator = answer_generator
        self.retriever = retriever
        
        self.cache = {}
        self.cache_ttl = CACHE_TTL
        
        logger.info("✅ KGQA Chatbot initialized")

    def _get_cached_response(self, question: str) -> Optional[Dict]:
        if not USE_CACHE or question not in self.cache:
            return None

        cached, timestamp = self.cache[question]
        if time() - timestamp < self.cache_ttl:
            logger.info(f"Cache hit: {question}")
            return cached
        else:
            del self.cache[question]
            return None

    def _cache_response(self, question: str, response: Dict):
        if USE_CACHE:
            self.cache[question] = (response, time())
            logger.debug(f"Response cached: {question}")

    def answer_question(self, question: str) -> Dict:
        """Answer a question using the full KGQA pipeline"""
        start_time = time()

        cached_response = self._get_cached_response(question)
        if cached_response:
            return cached_response

        try:
            logger.info(f"🤖 Processing question: {question}")

            # STEP 1: NLP Understanding
            nlp_result = self.nlp_parser.understand_question(question)
            intent = nlp_result.get("intent")
            intent_confidence = nlp_result.get("intent_confidence", 0)
            entities_mentioned = nlp_result.get("entities", [])

            logger.debug(f"NLP: intent={intent}, entities={entities_mentioned}")

            # STEP 2: Entity Resolution
            entity_uri = None
            selected_entity = None

            if entities_mentioned:
                for entity_name in entities_mentioned:
                    entity_uri = self.query_engine.find_entity_uri(entity_name)
                    if entity_uri:
                        selected_entity = entity_name
                        break

            if not entity_uri:
                logger.debug("Entity not found via mentions, trying hybrid search...")
                search_results = self.retriever.hybrid_search(question, top_k=1)
                if search_results:
                    entity_uri = search_results[0]["entity_uri"]
                    selected_entity = search_results[0]["entity_name"]
                    logger.debug(f"Hybrid search found: {selected_entity}")

            if not entity_uri:
                dynasties = self.query_engine.find_all_entities_of_type("Dynasty")
                if dynasties:
                    entity_uri = dynasties[0][0]
                    selected_entity = dynasties[0][1]
                    logger.debug(f"Fallback entity: {selected_entity}")

            logger.debug(f"Selected entity: {selected_entity} ({entity_uri})")

            # STEP 3: Query Building & Execution
            kg_results = []
            sparql_query = None

            if intent and entity_uri:
                sparql_query = self.query_engine.build_sparql_query(intent, entity_uri)
                kg_results = self.query_engine.execute_query(sparql_query)
                logger.debug(f"KG results: {kg_results}")

            # STEP 4: Answer Generation
            answer = self.answer_generator.generate_answer(question, kg_results)
            logger.info(f"✅ Answer generated: {answer[:100]}...")

            # STEP 5: Package Response
            processing_time = time() - start_time

            response = {
                "question": question,
                "answer": answer,
                "kg_results": kg_results,
                "entity": selected_entity,
                "intent": intent,
                "confidence": intent_confidence,
                "processing_time": round(processing_time, 3),
                "debug_info": {
                    "nlp_result": nlp_result,
                    "sparql_query": sparql_query,
                    "entity_uri": str(entity_uri) if entity_uri else None,
                }
            }

            self._cache_response(question, response)
            return response

        except Exception as e:
            logger.error(f"Error answering question: {e}", exc_info=True)
            return {
                "question": question,
                "answer": f"Lỗi xử lý: {str(e)}",
                "kg_results": [],
                "entity": None,
                "intent": None,
                "confidence": 0,
                "processing_time": round(time() - start_time, 3),
                "debug_info": {"error": str(e)}
            }

    def batch_answer(self, questions: List[str]) -> List[Dict]:
        """Answer multiple questions"""
        logger.info(f"Processing batch of {len(questions)} questions...")
        responses = []

        for question in questions:
            response = self.answer_question(question)
            responses.append(response)

        logger.info(f"✅ Batch processing complete")
        return responses

    def clear_cache(self):
        """Clear response cache"""
        self.cache.clear()
        logger.info("Response cache cleared")

    def get_stats(self) -> Dict:
        """Get chatbot statistics"""
        return {
            "cache_size": len(self.cache),
            "kg_triples": self.kg_builder.get_triples_count(),
        }

    def __repr__(self) -> str:
        return f"KGQAChatbot(cache={USE_CACHE}, ttl={CACHE_TTL}s)"
