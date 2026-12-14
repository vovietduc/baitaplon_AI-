"""Energy-constrained A* entry point reserved for the Search workstream.

Required state: (node_id, remaining_energy).
Required actions: MOVE and CHARGE.
Objective: drive time + charging time.
See docs/algorithms.md. Do not merge states by node alone.
"""
