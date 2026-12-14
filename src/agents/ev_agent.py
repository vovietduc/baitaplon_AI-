"""Initial EV agent shell; planner integration is pending."""
from src.agents.base_agent import BaseAgent

class EVNavigationAgent(BaseAgent):
    def __init__(self, planner=None):
        self.planner=planner
        self.history=[]

    def act(self, percept: dict) -> dict:
        if self.planner is None:
            decision={"action":"PLAN_REQUIRED","reason":"No route planner configured"}
        else:
            decision=self.planner.plan(percept)
        self.history.append({"percept":percept,"decision":decision})
        return decision
