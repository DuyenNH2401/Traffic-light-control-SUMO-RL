"""
@author: Duyen Nguyen
"""

import sumo_rl
from pathlib import Path


def create_single_env(net_file, route_file, num_seconds=3600, use_gui=False):
    """Create SUMO environment."""
    env = sumo_rl.SumoEnvironment(
        net_file=str(net_file),
        route_file=str(route_file),
        num_seconds=num_seconds,
        use_gui=use_gui,
        single_agent=True,
    )
    return env


if __name__ == "__main__":
    project_root = Path(__file__).parent.parent
    net_file = project_root / "data" / "networks" / "RL2.net.xml"
    route_file = project_root / "data" / "routes" / "RL2.rou.xml"
