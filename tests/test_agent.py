from src.agents.ev_agent import EVNavigationAgent

def test_agent_without_planner_returns_explanation():
    result=EVNavigationAgent().act({"location":"A"})
    assert result["action"] == "PLAN_REQUIRED"
