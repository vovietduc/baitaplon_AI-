"""Initial rule identifiers and documentation."""
RULES = {
    "R1": "Reject MOVE when energy is below required energy plus reserve.",
    "R2": "If destination is not reachable with current energy, request charging-aware planning.",
    "R3": "Never select an unavailable charging station.",
    "R4": "If a road is closed, exclude its edge and replan.",
}
