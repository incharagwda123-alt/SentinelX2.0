import random
from typing import List, Dict

# This list will be updated by the health checker
agents = [
    {"id": "agent1", "url": "http://localhost:8001", "connections": 0, "healthy": True},
    {"id": "agent2", "url": "http://localhost:8002", "connections": 0, "healthy": True},
    {"id": "agent3", "url": "http://localhost:8003", "connections": 0, "healthy": True},
]

current_index = 0

def get_healthy() -> List[Dict]:
    """Return only healthy agents."""
    return [a for a in agents if a["healthy"]]

def round_robin() -> Dict:
    """Take turns across all healthy agents."""
    global current_index
    healthy = get_healthy()
    if not healthy:
        raise Exception("No healthy agents available")
    agent = healthy[current_index % len(healthy)]
    current_index += 1
    return agent

def least_connections() -> Dict:
    """Pick agent with fewest active connections."""
    healthy = get_healthy()
    if not healthy:
        raise Exception("No healthy agents available")
    return min(healthy, key=lambda a: a["connections"])

def random_routing() -> Dict:
    """Pick a random healthy agent."""
    healthy = get_healthy()
    if not healthy:
        raise Exception("No healthy agents available")
    return random.choice(healthy)

def get_agent(strategy: str = "round_robin") -> Dict:
    """Main function — pick agent based on chosen strategy."""
    if strategy == "least_connections":
        return least_connections()
    elif strategy == "random":
        return random_routing()
    else:
        return round_robin()