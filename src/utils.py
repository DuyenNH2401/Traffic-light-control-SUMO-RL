"""
@author: Duyen Nguyen
"""

import os
from pathlib import Path
import xml.etree.ElementTree as ET


def get_project_root():
    """Get project root directory."""
    return Path(__file__).parent.parent


def discover_traffic_lights(net_file):
    """
    Automatically discover traffic light IDs from SUMO network file.
    
    Args:
        net_file: Path to .net.xml file
        
    Returns:
        List of traffic light IDs
    """
    tree = ET.parse(net_file)
    root = tree.getroot()
    
    tl_ids = set()
    
    # From tlLogic elements
    for tl_logic in root.findall('.//tlLogic'):
        tl_id = tl_logic.get('id')
        if tl_id:
            tl_ids.add(tl_id)
    
    # From junctions with type="traffic_light"
    for junction in root.findall('.//junction'):
        if junction.get('type') == 'traffic_light':
            junc_id = junction.get('id')
            if junc_id:
                tl_ids.add(junc_id)
    
    return sorted(list(tl_ids))


def print_network_info(net_file):
    """Print traffic lights found in network."""
    tl_ids = discover_traffic_lights(net_file)
    
    print("=" * 40)
    print(f"Network: {net_file}")
    print(f"Traffic lights: {len(tl_ids)}")
    print("-" * 40)
    for tl_id in tl_ids:
        print(f"  - {tl_id}")
    print("=" * 40)


if __name__ == "__main__":
    # Test
    project_root = get_project_root()
    net_file = project_root / "data" / "networks" / "RL2.net.xml"
    
    if net_file.exists():
        print_network_info(str(net_file))
