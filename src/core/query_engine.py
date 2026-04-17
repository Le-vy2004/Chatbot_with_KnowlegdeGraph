"""
Query Engine Module
Converts NLP understanding to SPARQL queries and executes them on KG
"""

import logging
from typing import List, Dict, Optional, Tuple
from rdflib import URIRef, Namespace
from .config import KG_NAMESPACE
from .logger_setup import setup_logger

logger = setup_logger(__name__)


class QueryEngine:
    """Generates and executes SPARQL queries on Knowledge Graph"""

    def __init__(self, kg_builder):
        self.kg = kg_builder.get_graph()
        self.EX = Namespace(KG_NAMESPACE)
        logger.info("Query Engine initialized")

    def build_sparql_query(self, intent: str, entity_uri: Optional[URIRef] = None) -> Optional[str]:
        if not intent or not entity_uri:
            logger.warning(f"Cannot build query: intent={intent}, entity={entity_uri}")
            return None

        sparql_templates = {
            "foundedBy": f"""
                PREFIX ex: <{KG_NAMESPACE}>
                SELECT ?answer ?answerName WHERE {{
                    <{entity_uri}> ex:foundedBy ?answer .
                    OPTIONAL {{ ?answer ex:name ?answerName }}
                }}
            """,
            "year": f"""
                PREFIX ex: <{KG_NAMESPACE}>
                SELECT ?answer WHERE {{
                    <{entity_uri}> ex:year ?answer .
                }}
            """,
            "famousFor": f"""
                PREFIX ex: <{KG_NAMESPACE}>
                SELECT ?answer WHERE {{
                    <{entity_uri}> ex:famousFor ?answer .
                }}
            """,
            "battle": f"""
                PREFIX ex: <{KG_NAMESPACE}>
                SELECT ?answer ?answerName WHERE {{
                    <{entity_uri}> ex:battle ?answer .
                    OPTIONAL {{ ?answer ex:name ?answerName }}
                }}
            """,
            "ledBy": f"""
                PREFIX ex: <{KG_NAMESPACE}>
                SELECT ?answer ?answerName WHERE {{
                    <{entity_uri}> ex:ledBy ?answer .
                    OPTIONAL {{ ?answer ex:name ?answerName }}
                }}
            """,
            "capital": f"""
                PREFIX ex: <{KG_NAMESPACE}>
                SELECT ?answer WHERE {{
                    <{entity_uri}> ex:capital ?answer .
                }}
            """,
        }

        query = sparql_templates.get(intent)
        if query:
            logger.debug(f"Built SPARQL for intent '{intent}'")
        return query

    def execute_query(self, sparql_query: str) -> List[str]:
        if not sparql_query:
            logger.warning("Empty SPARQL query")
            return ["Không tìm thấy thông tin."]

        try:
            results = self.kg.query(sparql_query)
            extracted = []

            for row in results:
                if len(row) > 1 and row[1]:
                    value = str(row[1])
                else:
                    value = str(row[0])
                
                value = value.replace(KG_NAMESPACE, "")
                value = value.replace("http://example.org/vn_history/", "")
                
                if value and value.strip():
                    extracted.append(value)

            logger.debug(f"Query returned {len(extracted)} results: {extracted}")
            return extracted if extracted else ["Không tìm thấy thông tin."]

        except Exception as e:
            logger.error(f"SPARQL execution error: {e}")
            return ["Lỗi xử lý truy vấn."]

    def find_entity_uri(self, entity_name: str) -> Optional[URIRef]:
        query = f"""
        PREFIX ex: <{KG_NAMESPACE}>
        SELECT ?entity WHERE {{
            ?entity ex:name ?name .
            FILTER(CONTAINS(LCASE(STR(?name)), LCASE("{entity_name}")))
        }}
        LIMIT 1
        """

        try:
            results = self.kg.query(query)
            for row in results:
                logger.debug(f"Found entity URI for '{entity_name}': {row[0]}")
                return row[0]
        except Exception as e:
            logger.warning(f"Error finding entity '{entity_name}': {e}")

        return None

    def find_all_entities_of_type(self, entity_type: str) -> List[Tuple[URIRef, str]]:
        query = f"""
        PREFIX ex: <{KG_NAMESPACE}>
        SELECT ?entity ?name WHERE {{
            ?entity a ex:{entity_type} .
            ?entity ex:name ?name .
        }}
        """

        try:
            results = self.kg.query(query)
            entities = [(row[0], str(row[1])) for row in results]
            logger.debug(f"Found {len(entities)} entities of type {entity_type}")
            return entities
        except Exception as e:
            logger.warning(f"Error finding entities of type {entity_type}: {e}")
            return []

    def multi_hop_query(self, start_entity_uri: URIRef, relations: List[str], max_hops: int = 2) -> List[Dict]:
        results = []
        try:
            if relations:
                query = self.build_sparql_query(relations[0], start_entity_uri)
                hop_results = self.execute_query(query)
                results.append({
                    "hop": 1,
                    "relation": relations[0],
                    "results": hop_results
                })
            logger.info(f"Multi-hop query completed with {len(results)} hops")
        except Exception as e:
            logger.error(f"Multi-hop query error: {e}")

        return results

    def __repr__(self) -> str:
        return f"QueryEngine()"
