from src.logic.knowledge_base import KnowledgeBase
from src.logic.inference_engine import ForwardChainingEngine

def test_forward_chaining_adds_conclusion():
    kb=KnowledgeBase(); kb.tell("battery_low")
    engine=ForwardChainingEngine([(lambda facts:facts.ask("battery_low"),("request_charge",True))])
    inferred=engine.run(kb)
    assert ("request_charge",True) in inferred
