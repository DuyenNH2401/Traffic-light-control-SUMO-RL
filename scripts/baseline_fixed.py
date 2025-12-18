"""
@author: Duyen Nguyen
"""

import sys
from pathlib import Path
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).parent.parent))

import numpy as np
import pandas as pd
import sumo_rl

NET_FILE = "data/networks/RL2.net.xml"
ROUTE_FILE = "data/routes/RL2.rou.xml"
RESULTS_DIR = "data/results"

NUM_EPISODES = 10
NUM_SECONDS = 3600
USE_GUI = False

def main():
    project_root = Path(__file__).parent.parent
    net_path = project_root / NET_FILE
    route_path = project_root / ROUTE_FILE
    
    results = []
        
    for episode in tqdm(range(1, NUM_EPISODES + 1)):
        env = sumo_rl.SumoEnvironment(
            net_file=str(net_path),
            route_file=str(route_path),
            num_seconds=NUM_SECONDS,
            use_gui=USE_GUI,
            single_agent=True,
        )
        
        obs, info = env.reset()
        episode_reward = 0
        steps = 0
        
        done = False
        while not done:
            action = 0
            obs, reward, terminated, truncated, info = env.step(action)
            episode_reward += reward
            steps += 1
            done = terminated or truncated
        
        env.close()
        
        results.append({
            'episode': episode,
            'reward': episode_reward,
            'steps': steps
        })
        
        print(f"Episode {episode:3d} | Reward: {episode_reward:8.1f} | Steps: {steps}")
    
    df = pd.DataFrame(results)
    print(f"Mean reward: {df['reward'].mean():.1f} ± {df['reward'].std():.1f}")
    
    results_path = project_root / RESULTS_DIR / "baseline_fixed.csv"
    results_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(results_path, index=False)
    print(f"\nResults saved: {results_path}")


if __name__ == "__main__":
    main()
