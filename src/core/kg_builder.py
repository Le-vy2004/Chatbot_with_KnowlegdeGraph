"""
KG Builder Module
Constructs and manages Vietnamese History Knowledge Graph using RDFlib
Supports persistence to TTL format and dynamic triple addition
"""

from typing import List, Tuple, Optional
from rdflib import Graph, Literal, RDF, Namespace, URIRef
from rdflib.namespace import RDFS, FOAF
import logging
from .config import KG_FILE, KG_NAMESPACE, KG_FORMAT, HISTORY_TRIPLES_DATA
from .logger_setup import setup_logger

logger = setup_logger(__name__)

class KGBuilder:
    """Manages RDFlib Knowledge Graph for Vietnamese History"""

    def __init__(self, load_from_file: bool = True):
        """
        Initialize KG Builder
        
        Args:
            load_from_file: If True, load from persisted file if exists
        """
        self.graph = Graph()
        self.EX = Namespace(KG_NAMESPACE)
        self.graph.bind("ex", self.EX)
        self.graph.bind("rdfs", RDFS)
        self.graph.bind("foaf", FOAF)
        
        logger.info("Knowledge Graph initialized")
        
        if load_from_file and KG_FILE.exists():
            try:
                self.load_from_file(KG_FILE)
                logger.info(f"✅ KG loaded from {KG_FILE}")
            except Exception as e:
                logger.warning(f"Could not load KG from file: {e}. Building from scratch.")
                self._build_from_data()
        else:
            self._build_from_data()

    def _build_from_data(self):
        """Build KG from hardcoded HISTORY_TRIPLES_DATA"""
        logger.info("🔄 Building KG from hardcoded data...")
        
        # Add dynasties
        for dyn in HISTORY_TRIPLES_DATA["dynasties"]:
            entity = self.EX[dyn["id"]]
            self.add_triple(entity, RDF.type, self.EX.Dynasty)
            self.add_triple(entity, self.EX.name, Literal(dyn["name"]))
            self.add_triple(entity, self.EX.year, Literal(dyn["year"]))
            if "capital" in dyn:
                self.add_triple(entity, self.EX.capital, Literal(dyn["capital"]))
            if "founded_by" in dyn:
                founder = self.EX[dyn["founded_by"]]
                self.add_triple(entity, self.EX.foundedBy, founder)

        # Add heroes
        for hero in HISTORY_TRIPLES_DATA["heroes"]:
            entity = self.EX[hero["id"]]
            self.add_triple(entity, RDF.type, self.EX.Hero)
            self.add_triple(entity, self.EX.name, Literal(hero["name"]))
            if "famous_for" in hero:
                self.add_triple(entity, self.EX.famousFor, Literal(hero["famous_for"]))
            if "battle" in hero:
                battle = self.EX[hero["battle"]]
                self.add_triple(entity, self.EX.battle, battle)
            if "era" in hero:
                self.add_triple(entity, self.EX.era, Literal(hero["era"]))

        # Add battles
        for battle in HISTORY_TRIPLES_DATA["battles"]:
            entity = self.EX[battle["id"]]
            self.add_triple(entity, RDF.type, self.EX.Battle)
            self.add_triple(entity, self.EX.name, Literal(battle["name"]))
            self.add_triple(entity, self.EX.year, Literal(battle["year"]))
            if "led_by" in battle:
                led_by = self.EX[battle["led_by"]]
                self.add_triple(entity, self.EX.ledBy, led_by)

        logger.info(f"✅ KG built successfully with {len(self.graph)} triples")

    def add_triple(self, subject: URIRef, predicate: URIRef, obj: Literal):
        """Add a single triple to the graph"""
        self.graph.add((subject, predicate, obj))

    def add_triples_batch(self, triples: List[Tuple]):
        """Add multiple triples at once"""
        for subject, predicate, obj in triples:
            self.graph.add((subject, predicate, obj))
        logger.info(f"Added {len(triples)} triples to KG")

    def save_to_file(self, filepath: Optional[str] = None):
        """Persist KG to TTL file"""
        filepath = filepath or KG_FILE
        try:
            self.graph.serialize(destination=filepath, format=KG_FORMAT)
            logger.info(f"✅ KG persisted to {filepath}")
        except Exception as e:
            logger.error(f"Error saving KG: {e}")
            raise

    def load_from_file(self, filepath: Optional[str] = None):
        """Load KG from TTL file"""
        filepath = filepath or KG_FILE
        try:
            self.graph.parse(filepath, format=KG_FORMAT)
            logger.info(f"✅ KG loaded from {filepath} with {len(self.graph)} triples")
        except Exception as e:
            logger.error(f"Error loading KG: {e}")
            raise

    def get_triples_count(self) -> int:
        """Get total number of triples in graph"""
        return len(self.graph)

    def get_entity_by_name(self, name: str) -> Optional[URIRef]:
        """Find entity URI by name literal"""
        query = f"""
        SELECT ?entity WHERE {{
            ?entity <{self.EX.name}> ?name .
            FILTER(CONTAINS(LCASE(STR(?name)), LCASE("{name}")))
        }}
        LIMIT 1
        """
        try:
            results = self.graph.query(query)
            for row in results:
                return row[0]
        except Exception as e:
            logger.warning(f"Error querying entity by name: {e}")
        return None

    def get_graph(self) -> Graph:
        """Return the RDFlib Graph object for direct queries"""
        return self.graph

    def __repr__(self) -> str:
        return f"KGBuilder(triples={len(self.graph)})"
