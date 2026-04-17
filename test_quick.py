#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick test of KGQA system"""

import os
os.environ['PYTHONIOENCODING'] = 'utf-8'

from src.core.chatbot import KGQAChatbot
from src.core.kg_builder import KGBuilder
from src.core.nlp_parser import NLPParser
from src.core.query_engine import QueryEngine
from src.core.answer_generator import AnswerGenerator
from src.core.retrieval import HybridRetriever

print("\n" + "="*60)
print("KGQA System Quick Test")
print("="*60)

# Initialize
print("\nInitializing system...")
kg_builder = KGBuilder()
nlp_parser = NLPParser()
query_engine = QueryEngine(kg_builder)
answer_generator = AnswerGenerator()
retriever = HybridRetriever(kg_builder, query_engine)

chatbot = KGQAChatbot(
    kg_builder, nlp_parser, query_engine,
    answer_generator, retriever
)

# Test questions
questions = [
    "Nha Ly do ai sang lap?",
    "Tran Hung Dao noi tieng voi gi?",
    "Tran Bach Dang xay ra nam nao?",
]

print("\nTesting Questions:\n")
for i, q in enumerate(questions, 1):
    print(f"{i}. Q: {q}")
    response = chatbot.answer_question(q)
    print(f"   A: {response['answer']}")
    print(f"   Confidence: {response['confidence']:.1%}")
    print(f"   Time: {response['processing_time']:.3f}s")
    print()

print("="*60)
print("Test Complete!")
print("="*60 + "\n")
