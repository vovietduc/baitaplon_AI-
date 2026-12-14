"""Minimal fact store for rule-based inference."""
class KnowledgeBase:
    def __init__(self):
        self.facts: set[tuple[str, object]] = set()

    def tell(self, predicate: str, value: object = True) -> None:
        self.facts.add((predicate,value))

    def ask(self, predicate: str, value: object = True) -> bool:
        return (predicate,value) in self.facts
