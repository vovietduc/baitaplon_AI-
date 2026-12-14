"""Small forward-chaining engine scaffold."""
from collections.abc import Callable
from src.logic.knowledge_base import KnowledgeBase

Rule = tuple[Callable[[KnowledgeBase], bool], tuple[str, object]]

class ForwardChainingEngine:
    def __init__(self, rules: list[Rule]):
        self.rules=rules

    def run(self, kb: KnowledgeBase) -> list[tuple[str, object]]:
        inferred=[]; changed=True
        while changed:
            changed=False
            for condition, conclusion in self.rules:
                if condition(kb) and not kb.ask(*conclusion):
                    kb.tell(*conclusion); inferred.append(conclusion); changed=True
        return inferred
