"""
Hybrid Retrieval Module
Combines KG-based retrieval with semantic similarity search
"""

import logging
from typing import List, Dict, Tuple, Optional
from .config import EMB_MODEL
from .logger_setup import setup_logger

logger = setup_logger(__name__)

try:
    from sentence_transformers import SentenceTransformer, util
    import numpy as np
    HAS_EMBEDDINGS = True
    logger.info("✅ sentence-transformers available for semantic search")
except ImportError:
    logger.warning("sentence-transformers not installed. Semantic retrieval disabled.")
    HAS_EMBEDDINGS = False


class HybridRetriever:
    """Combines KG queries with semantic similarity for better retrieval"""

    def __init__(self, kg_builder, query_engine):
        self.kg_builder = kg_builder
        self.query_engine = query_engine
        self.embeddings_model = None
        self.entity_embeddings = {}
        
        if HAS_EMBEDDINGS:
            try:
                self.embeddings_model = SentenceTransformer(EMB_MODEL)
                logger.info("✅ Embeddings model loaded for semantic search")
                self._build_entity_embeddings()
            except Exception as e:
                logger.warning(f"Could not load embeddings model: {e}")
                self.embeddings_model = None

        logger.info("Hybrid Retriever initialized")

    def _build_entity_embeddings(self):
        if not self.embeddings_model:
            logger.warning("Cannot build embeddings: model not available")
            return

        try:
            query = """
            PREFIX ex: <http://example.org/vn_history/>
            SELECT ?entity ?name WHERE {
                ?entity ex:name ?name .
            }
            """

            kg = self.kg_builder.get_graph()
            results = kg.query(query)

            entity_names = []
            entity_uris = []

            for row in results:
                entity_uri = str(row[0])
                entity_name = str(row[1])
                entity_names.append(entity_name)
                entity_uris.append(entity_uri)

            if entity_names:
                embeddings = self.embeddings_model.encode(entity_names, convert_to_tensor=True)
                self.entity_embeddings = {
                    "names": entity_names,
                    "uris": entity_uris,
                    "embeddings": embeddings
                }
                logger.info(f"Built embeddings for {len(entity_names)} entities")
        except Exception as e:
            logger.warning(f"Error building entity embeddings: {e}")

    def semantic_search(self, query: str, top_k: int = 3) -> List[Tuple[str, float, str]]:
        if not self.embeddings_model or not self.entity_embeddings:
            logger.debug("Semantic search not available")
            return []

        try:
            query_emb = self.embeddings_model.encode([query], convert_to_tensor=True)
            entity_embs = self.entity_embeddings["embeddings"]
            
            similarities = util.pytorch_cos_sim(query_emb, entity_embs)[0]
            top_results = similarities.topk(min(top_k, len(similarities)))

            results = []
            for idx, score in zip(top_results.indices, top_results.values):
                entity_name = self.entity_embeddings["names"][idx]
                entity_uri = self.entity_embeddings["uris"][idx]
                results.append((entity_name, float(score), entity_uri))

            logger.debug(f"Semantic search: {results}")
            return results
        except Exception as e:
            logger.error(f"Semantic search error: {e}")
            return []

    def keyword_search(self, query: str) -> List[Tuple[str, str]]:
        keywords = query.lower().split()
        results = {}

        kg = self.kg_builder.get_graph()

        for keyword in keywords:
            if len(keyword) < 3:
                continue

            sparql = f"""
            PREFIX ex: <http://example.org/vn_history/>
            SELECT ?entity ?name WHERE {{
                ?entity ex:name ?name .
                FILTER(CONTAINS(LCASE(STR(?name)), "{keyword}"))
            }}
            """

            try:
                query_results = kg.query(sparql)
                for row in query_results:
                    entity_uri = str(row[0])
                    entity_name = str(row[1])
                    results[entity_uri] = entity_name
            except Exception as e:
                logger.warning(f"Keyword search error for '{keyword}': {e}")

        result_list = [(name, uri) for uri, name in results.items()]
        logger.debug(f"Keyword search results: {result_list}")
        return result_list

    def hybrid_search(self, query: str, top_k: int = 5) -> List[Dict]:
        results_dict = {}

        semantic_results = self.semantic_search(query, top_k)
        for entity_name, sim_score, entity_uri in semantic_results:
            key = entity_uri
            if key not in results_dict:
                results_dict[key] = {
                    "entity_uri": entity_uri,
                    "entity_name": entity_name,
                    "semantic_score": sim_score,
                    "keyword_score": 0.0,
                    "combined_score": sim_score
                }

        keyword_results = self.keyword_search(query)
        for entity_name, entity_uri in keyword_results:
            key = entity_uri
            if key in results_dict:
                results_dict[key]["keyword_score"] = 0.8
                results_dict[key]["combined_score"] = (
                    results_dict[key]["semantic_score"] * 0.6 + 0.8 * 0.4
                )
            else:
                results_dict[key] = {
                    "entity_uri": entity_uri,
                    "entity_name": entity_name,
                    "semantic_score": 0.0,
                    "keyword_score": 0.8,
                    "combined_score": 0.8
                }

        sorted_results = sorted(
            results_dict.values(),
            key=lambda x: x["combined_score"],
            reverse=True
        )

        logger.info(f"Hybrid search returned {len(sorted_results)} results")
        return sorted_results[:top_k]

    def __repr__(self) -> str:
        return f"HybridRetriever(embeddings={HAS_EMBEDDINGS})"
