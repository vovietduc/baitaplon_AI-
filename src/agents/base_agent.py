"""Base interface for environment agents."""
from abc import ABC, abstractmethod

class BaseAgent(ABC):
    @abstractmethod
    def act(self, percept: dict) -> dict:
        """Return the next action for the supplied percept."""
        raise NotImplementedError
